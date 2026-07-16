# Тест обязательных полей (чтобы создать курьера, нужно передать в ручку все обязательные поля, если одного из полей нет, запрос возвращает ошибку)
import allure
import json
from urls import Endpoints

@allure.epic("Регистрация курьеров")
@allure.feature("Валидация полей")
class TestCourierCreationValidation:

    @allure.title("Создание курьера без логина") 
    def test_create_courier_without_login_error(self, http_session, courier_data):
        courier_data.pop("login")
        
        with allure.step("POST запрос на создание без логина"):
            response = http_session.post(Endpoints.COURIER_CREATE, json=courier_data)
            allure.attach(json.dumps(courier_data), "Request JSON", allure.attachment_type.JSON)
            allure.attach(response.text, "Response JSON", allure.attachment_type.JSON)
            
        with allure.step("Проверка ошибки 400 и сообщения о недостатке данных"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Создание курьера без пароля")
    def test_create_courier_without_password_error(self, http_session, courier_data):
        courier_data.pop("password")
        
        with allure.step("POST запрос на создание без пароля"):
            response = http_session.post(Endpoints.COURIER_CREATE, json=courier_data)
            allure.attach(json.dumps(courier_data), "Request JSON", allure.attachment_type.JSON)
            allure.attach(response.text, "Response JSON", allure.attachment_type.JSON)
            
        with allure.step("Проверка ошибки 400 и сообщения о недостатке данных"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Создание курьера без необязательного поля firstName")
    def test_create_courier_without_firstname_success(self, http_session, courier_data):
        courier_data.pop("firstName")
        
        with allure.step("POST запрос на создание без имени"):
            response = http_session.post(Endpoints.COURIER_CREATE, json=courier_data)
            
        with allure.step("Проверка успешного создания курьера без имени"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}