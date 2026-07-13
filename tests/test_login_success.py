#Тест авторизации курьера(курьер может авторизоваться, для авторизации нужно передать все обязательные поля, успешный запрос возвращает id)
import allure
from urls import Endpoints

class TestCourierLoginSuccess:

    @allure.title("Успешная авторизация курьера")
    def test_courier_login_success(self, http_session, registered_courier):
        login_data = {
            "login": registered_courier["login"],
            "password": registered_courier["password"]
        }
        response = http_session.post(Endpoints.COURIER_LOGIN, json=login_data)
        
        assert response.status_code == 200
        assert "id" in response.json()