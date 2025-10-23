import requests
import allure
import pytest
from data.url import url, create_courier_endpoint
from data.courier_data import (
    generation_new_data_courier,
    register_new_courier_and_return_login_password,
)
from data.expected import SUCCESS_OK, ERR_DUPLICATE, ERR_CREATE_NOT_ENOUGH

TIMEOUT = 10


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Создание курьера — код 201 и тело ok=true")
    def test_create_courier_success(self, courier_teardown):

        with allure.step("Генерация данных"):
            payload = generation_new_data_courier()

        with allure.step("Отправляем Post  запрос на создание курьера"):
            response = requests.post(f"{url}{create_courier_endpoint}", data=payload, timeout=TIMEOUT)

        with allure.step("Проверки 201 и ok=true"):
            assert response.status_code == 201, f"Ожидали 201, получили {response.status_code}: {response.text}"
            assert response.json() == SUCCESS_OK, "Неверное тело ответа"

        courier_teardown["login"] = payload["login"]
        courier_teardown["password"] = payload["password"]

    @allure.title("Дублирующий логин — код 409 и корректное сообщение")
    def test_create_courier_duplicate(self, courier_teardown):
        
        with allure.step("Подготовка: создаём курьера прекодом"):
            login_pass = register_new_courier_and_return_login_password()
            assert len(login_pass) == 3, "Не удалось создать первоначального курьера"
            login, password, first_name = login_pass[0], login_pass[1], login_pass[2]
            courier_teardown["login"] = login
            courier_teardown["password"] = password

        with allure.step("POST /api/v1/courier теми же данными"):
            payload = {"login": login, "password": password, "firstName": first_name}
            response = requests.post(f"{url}{create_courier_endpoint}", data=payload, timeout=TIMEOUT)

        with allure.step("Проверки 409 и текста ошибки"):
            assert response.status_code == 409, f"Ожидали 409, получили {response.status_code}: {response.text}"
            assert response.json() == ERR_DUPLICATE, "Неверный текст ошибки при дубликате"

    @allure.title("Отсутствие обязательных полей — код 400")
    @pytest.mark.parametrize(
        "missing_field",
        ["password", "login"],
        ids=["no_password", "no_login"],
    )
    def test_create_courier_missing_required_fields(self, missing_field):
        with allure.step("Генерация базовых данных"):
            d = generation_new_data_courier()

        with allure.step("Формируем данные без поля пароль"):
            if missing_field == "password":
                payload = {"login": d["login"], "firstName": d["firstName"]}
            else: 
                payload = {"password": d["password"], "firstName": d["firstName"]}

        with allure.step("POST /api/v1/courier без обязательного поля"):
            response = requests.post(f"{url}{create_courier_endpoint}", data=payload, timeout=TIMEOUT)

        with allure.step("Проверки 400 и текста ошибки"):
            assert response.status_code == 400, f"Ожидали 400, получили {response.status_code}: {response.text}"
            assert response.json() == ERR_CREATE_NOT_ENOUGH, "Неверный текст ошибки при нехватке данных"
