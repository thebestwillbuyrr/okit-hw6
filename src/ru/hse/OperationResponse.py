import base64
import struct
from typing import Any


class OperationResponse:
    # Константы кодов
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    # Предопределенные экземпляры
    _LONG = bytes.fromhex(
        "aced00057372000e6a6176612e6c616e672e4c6f6e67"
        "3b8be490cc8f23df0200014a000576616c75657872"
    )
    _DOUBLE = bytes.fromhex(
        "aced0005737200106a6176612e6c616e672e446f75626c65"
        "80b3c24a296bfb0402000144000576616c75657872"
    )
    _NUMBER = bytes.fromhex(
        "00106a6176612e6c616e672e4e756d626572" "86ac951d0b94e08b0200007870"
    )

    def __init__(self, code: int, body: Any = None):
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        sb = str(self.code)
        if self.body is not None:
            if isinstance(self.body, OperationResponse):
                sb += "|3|" + self.body.to_result_string()
            elif isinstance(self.body, str):
                sb += "|1|" + self.body
            else:
                sb += "|2|" + self._response_to_string(self.body)
        return sb

    @classmethod
    def from_string(cls, string: str) -> "OperationResponse":
        parts = string.split("|", 2)
        try:
            code = int(parts[0])
            if len(parts) == 1 and code >= 0:
                return cls(code)
            _, mode, body = parts
            if mode == "1":
                return cls(code, body)
            if mode == "2":
                return cls(code, cls._response_from_string(body))
            if mode == "3":
                return cls(code, cls.from_string(body))
        except (ValueError, RecursionError):
            return cls(cls.UNDEFINED_ERROR, string)
        return cls(cls.UNDEFINED_ERROR, string)

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        sb = self.code_to_error_message(self.code)
        if self.body is not None:
            sb += f"[{str(self.body)}]"
        return sb

    @classmethod
    def _response_to_string(cls, obj: Any) -> str:
        if type(obj) is int:
            data = cls._LONG + cls._NUMBER + struct.pack(">q", obj)
        elif isinstance(obj, float):
            data = cls._DOUBLE + cls._NUMBER + struct.pack(">d", obj)
        else:
            raise TypeError("Expected Java Long or Double")
        return base64.b64encode(data).decode("ascii")

    @classmethod
    def _response_from_string(cls, string: str) -> int | float:
        data = base64.b64decode(string, validate=True)
        header, value = data[:-8], data[-8:]
        if header == cls._LONG + cls._NUMBER:
            return struct.unpack(">q", value)[0]
        if header == cls._DOUBLE + cls._NUMBER:
            return struct.unpack(">d", value)[0]
        raise ValueError("Unknown Java number format")
