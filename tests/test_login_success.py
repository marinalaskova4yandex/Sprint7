#Тест авторизации курьера(курьер может авторизоваться, для авторизации нужно передать все обязательные поля, успешный запрос возвращает id)
import allure
import json
from urls import Endpoints

@allure.epic("Авторизация курьеров")
@allure.feature("Позитивные сценарии")
class TestCourierLoginSuccess:

    @allure.story("Успешная авторизация курьера")
    def test_courier_login_success(self, http_session, registered_courier_data):
        login_data = {
            "login": registered_courier_data["login"],
            "password": registered_courier_data["password"]
        }
        response = http_session.post(Endpoints.COURIER_LOGIN, json=login_data)
        
        assert response.status_code == 200
        assert "id" in response.json()
        assert type(response.json()["id"]) is int