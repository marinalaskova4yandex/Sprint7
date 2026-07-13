#Авторизация с неверным паролем. Все остальные сценарии ошибок (отсутствие обязательных полей или несуществующий пользователь) не требуют наличия живого курьера в базе, поэтому в их файлах достаточно использовать базовую фикстуру generate_courier_data
import allure
from urls import Endpoints

@allure.epic("Авторизация курьеров")
@allure.feature("Обработка ошибок")
class TestCourierLoginWrongPassword:

    @allure.story("Авторизация с неверным паролем")
    def test_courier_login_wrong_password_error(self, http_session, registered_courier_data):
        login_data = {
            "login": registered_courier_data["login"],
            "password": "wrong_password_123"
        }
        response = http_session.post(Endpoints.COURIER_LOGIN, json=login_data)
        
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"