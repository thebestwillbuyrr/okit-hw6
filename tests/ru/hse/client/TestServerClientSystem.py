import os
import socket
import time
from pathlib import Path
from secrets import token_hex
from shutil import which
from subprocess import PIPE, Popen, TimeoutExpired  # nosec B404

import pytest

from ru.hse.client.Client import Client


def _wait_for_server(process, log):
    deadline = time.monotonic() + 30
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(log.read_text())
        if "Server is running" in log.read_text():
            return
        time.sleep(0.1)
    raise RuntimeError("Server startup timed out")


@pytest.fixture(scope="module")
def server_for_tests(tmp_path_factory):
    external = os.getenv("SERVER_URL")
    if external:
        yield external
        return

    java = which("java")
    if java is None:
        raise RuntimeError("Install Java 17 or newer")
    jar = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
    host = "127.0.0.1"
    with socket.socket() as sock:
        sock.bind((host, 0))
        port = sock.getsockname()[1]

    work_dir = tmp_path_factory.mktemp("accounts")
    log = work_dir / "server.log"
    with log.open("w") as output:
        with Popen(  # nosec B603
            [java, "-jar", str(jar), str(port)],
            cwd=work_dir,
            stdout=output,
            stdin=PIPE,
            text=True,
        ) as process:
            try:
                _wait_for_server(process, log)
                yield f"http://{host}:{port}"
            finally:
                try:
                    process.communicate("stop\n", timeout=5)
                except TimeoutExpired:
                    process.kill()
                    process.wait()


class TestServerClientSystem:
    def test_client_register_success(self, server_for_tests):
        client = Client(server_for_tests, None)
        password = token_hex(12)
        rand_value = token_hex(8)
        login = f"loginRegisterCorrect_{rand_value}"

        account = client.register(login, password)

        assert account is not None
        assert type(account.active_session) is int

        assert client.logout(account)

    def test_client_login_success(self, server_for_tests):
        client = Client(server_for_tests, None)
        password = token_hex(12)
        rand_value = token_hex(8)
        login = f"loginCorrectForRelogin_{rand_value}"
        account = client.register(login, password)
        assert client.logout(account)

        account = client.login(login, password)

        assert account is not None
        assert type(account.active_session) is int

        assert client.logout(account)
