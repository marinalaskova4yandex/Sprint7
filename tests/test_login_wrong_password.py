#Авторизация с неверным паролем. Ошибка при отсутствии обязательных полей. Ошибка запроса с повторяющимся логином.
import allure
import json
import pytest
import random
import string
from urls import Endpoints

@allure.epic("Авторизация курьеров")
@allure.feature("Обработка ошибок")
class TestCourierLoginWrongPassword:

    @allure.title("Авторизация с неверным паролем")
    def test_courier_login_wrong_password_error(self, http_session, registered_courier):
        login_data = {
            "login": registered_courier["login"],  # Используем готовое значение из фикстуры без скобок ()
            "password": "wrong_password_123"
        }
        response = http_session.post(Endpoints.COURIER_LOGIN, json=login_data)
        
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"


    @allure.title("Ошибка авторизации при отсутствии обязательного поля: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_courier_login_missing_fields_error(self, http_session, missing_field):
        
        def generate_random_string(length):
            return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))
            
        login_data = {
            "login": generate_random_string(10),
            "password": generate_random_string(10)
        }
        
        # Удаляем одно из обязательных полей поочередно
        login_data.pop(missing_field)
        
        with allure.step(f"Отправка запроса на авторизацию без поля: {missing_field}"):
            response = http_session.post(Endpoints.COURIER_LOGIN, json=login_data)
            allure.attach(json.dumps(login_data), "Тело запроса", allure.attachment_type.JSON)
            allure.attach(response.text, "Ответ сервера", allure.attachment_type.JSON)
            
        with allure.step("Проверка статус-кода 400 и сообщения об ошибке"):
            # Если бэкенд Самоката зависнет и вернет 504 — этот ассерт честно упадет
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для входа"


    @allure.title("Ошибка регистрации курьера с повторяющимся логином")
    @allure.description("Берем логин уже зарегистрированного курьера и пытаемся создать нового с таким же логином. Ожидаем 409 Conflict")
    def test_create_courier_duplicate_login_error(self, http_session, registered_courier):
        
        def generate_random_string(length):
            return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))

        # Собираем данные нового курьера, но логин дублируем из фикстуры существующего курьера
        duplicate_payload = {
            "login": registered_courier["login"],  
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }

        with allure.step("Отправка POST запроса на регистрацию с повторяющимся логином"):
            response = http_session.post(Endpoints.COURIER_CREATE, json=duplicate_payload)
            allure.attach(json.dumps(duplicate_payload), "Тело запроса (Дубликат)", allure.attachment_type.JSON)
            allure.attach(response.text, "Ответ сервера", allure.attachment_type.JSON)

        with allure.step("Проверка статус-кода 409 Сonflict и текста сообщения"):
            assert response.status_code == 409
            assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."