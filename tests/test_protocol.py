from unittest.mock import patch

import pytest

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client


@pytest.mark.parametrize("value", [42, -12.5, "a|b", None])
def test_response_round_trip(value):
    response = OperationResponse(0, value)
    parsed = OperationResponse.from_string(response.to_result_string())
    assert parsed.code == 0
    assert parsed.body == value


def test_invalid_payload():
    response = OperationResponse.from_string("0|2|invalid!")
    assert response.code == OperationResponse.UNDEFINED_ERROR
    assert "invalid!" in str(response)


def test_ping_retries():
    api = ApiClient("https://example.org")
    client = Client(api, api)
    assert client.get_account_manager().server_auth_data is api
    with patch("socket.create_connection", side_effect=OSError) as connect:
        assert not api.ping("example.org", 2)
        assert connect.call_count == 3
