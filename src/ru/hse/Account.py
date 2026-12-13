from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse as Response


class Account:
    def __init__(self, login: str):
        self.login = login
        self.storage: IAccountDataSource | None = None
        self.active_session: int | None = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self) -> int | None:
        return self.active_session

    def init_data_storage(self, accounts_data: IAccountDataSource):
        self.storage = accounts_data

    def withdraw(self, amount: float) -> Response:
        return self._request("withdraw", amount)

    def deposit(self, amount: float) -> Response:
        return self._request("deposit", amount)

    def get_balance(self) -> Response:
        return self._request("balance")

    def _request(self, operation: str, amount: float = 0.0) -> Response:
        storage = self.storage
        session = self.active_session
        if storage is None:
            return Response(Response.CONNECTION_ERROR)
        if session is None:
            return Response(Response.NOT_LOGGED)
        if operation == "balance":
            result = storage.get_balance(self.login, session)
        elif operation == "deposit":
            result = storage.deposit(self.login, session, amount)
        else:
            result = storage.withdraw(self.login, session, amount)
        return self._validate(result, operation)

    @staticmethod
    def _validate(result: Response, operation: str) -> Response:
        errors = {Response.CONNECTION_ERROR, Response.NOT_LOGGED}
        if operation != "deposit":
            errors.add(Response.INCORRECT_SESSION)
        if result.code in errors:
            return Response(result.code)
        if result.code == Response.UNDEFINED_ERROR:
            return result
        allowed = {Response.SUCCEED}
        if operation == "withdraw":
            allowed.add(Response.NO_MONEY)
        if result.code in allowed and isinstance(result.body, float):
            return result
        return Response(Response.INCORRECT_RESPONSE, result)
