import pytest
import requests
import allure
from data.url import url, create_courier_endpoint, login_courier_endpoint

TIMEOUT = 10

@pytest.fixture
def courier_teardown():
    data = {}
    yield data
    login = data.get("login")
    password = data.get("password")
    if login and password:
        with allure.step("Teardown: логин для получения id и удаление курьера"):
            login_resp = requests.post(
                f"{url}{login_courier_endpoint}",
                data={"login": login, "password": password},
                timeout=TIMEOUT,
            )
            if login_resp.status_code == 200:
                courier_id = login_resp.json().get("id")
                if isinstance(courier_id, int):
                    requests.delete(f"{url}{create_courier_endpoint}/{courier_id}", timeout=TIMEOUT)

@pytest.fixture(scope="session")
def http_timeout():
    return 20