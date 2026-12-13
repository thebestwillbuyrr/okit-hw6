from threading import Lock

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse as Response


class AccountManager:
    def __init__(
        self, serv: IAuthorizationSource, server_accounts_data: IAccountDataSource
    ):
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.active_accounts: dict[str, Account] = {}
        self.exceptions_list: list[OperationException] = []
        self.init(serv, server_accounts_data)

    def init(self, auth_source: IAuthorizationSource, data_source: IAccountDataSource):
        if hasattr(self, "server_auth_data"):
            raise OperationException(Response(Response.ALREADY_INITIATED))
        if auth_source is None or data_source is None:
            raise OperationException(Response(Response.NULL_ARGUMENT))
        self.server_auth_data = auth_source
        self.server_accounts_data = data_source

    @staticmethod
    def get_encoded_password(password: str | None = None) -> str | None:
        return f"encoded_{password}" if password else None

    def register(self, login: str, password: str) -> Account | None:
        return self._authorize(login, password, register=True)

    def login(self, login: str, password: str) -> Account | None:
        return self._authorize(login, password, register=False)

    def _authorize(self, login: str, password: str, register: bool) -> Account | None:
        encoded = self.get_encoded_password(password)
        if not login or not encoded:
            self._record(Response(Response.NULL_ARGUMENT))
            return None
        with self.accounts_lock:
            active = self.active_accounts.get(login)
            if active:
                self._record(self._duplicate(active, register))
                return None
            request = self.call_register if register else self.call_login
            result = request(login, encoded)
            if result.code != Response.SUCCEED:
                self._record(result)
                return None
            self.active_accounts[login] = result.body
            return result.body

    @staticmethod
    def _duplicate(active: Account, register: bool) -> Response:
        if register:
            return Response(Response.ALREADY_INITIATED)
        return Response(Response.ALREADY_LOGGED, active.active_session)

    def call_register(self, login: str, password: str) -> Response:
        result = self.server_auth_data.register(login, password)
        return self._session(login, result, {Response.ALREADY_INITIATED})

    def call_login(self, login: str, password: str) -> Response:
        result = self.server_auth_data.login(login, password)
        errors = {Response.NO_USER_INCORRECT_PASSWORD, Response.ALREADY_LOGGED}
        return self._session(login, result, errors)

    def _session(self, login: str, result: Response, errors: set[int]) -> Response:
        if result.code in errors | {
            Response.CONNECTION_ERROR,
            Response.UNDEFINED_ERROR,
        }:
            return result
        if result.code != Response.SUCCEED or type(result.body) is not int:
            return Response(Response.INCORRECT_RESPONSE, result)
        account = Account(login)
        account.active_session = result.body
        account.init_data_storage(self.server_accounts_data)
        return Response(Response.SUCCEED, account)

    def call_logout(self, account: Account) -> Response:
        session = account.get_active_session()
        if session is None:
            return Response(Response.NOT_LOGGED)
        result = self.server_auth_data.logout(account.get_login(), session)
        if result.code in {
            Response.SUCCEED,
            Response.CONNECTION_ERROR,
            Response.UNDEFINED_ERROR,
            Response.NOT_LOGGED,
            Response.INCORRECT_SESSION,
        }:
            return result
        return Response(Response.INCORRECT_RESPONSE, result)

    def logout(self, account: Account | None) -> bool:
        if not account or not account.get_login():
            self._record(Response(Response.NULL_ARGUMENT))
            return False
        with self.accounts_lock:
            active = self.active_accounts.get(account.login)
            if not active:
                self._record(Response(Response.NOT_LOGGED))
                return False
            result = self.call_logout(active)
            if result.code != Response.SUCCEED:
                self._record(result)
                return False
            del self.active_accounts[account.login]
            return True

    def _record(self, response: Response):
        self.register_exception(OperationException(response))

    def register_exception(self, exception: OperationException):
        with self.exceptions_lock:
            self.exceptions_list.append(exception)

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return self.exceptions_list.copy()
