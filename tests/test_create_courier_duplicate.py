#Тест дубликатов(нельзя создать двух одинаковых курьеров, если создать пользователя с логином, который уже есть, возвращается ошибка)
import allure
import json
from urls import Endpoints

@allure.epic("Регистрация курьеров")
@allure.feature("Дубликаты")
class TestCourierCreationDuplicate:

    @allure.title("Запрет создания курьера с уже существующим логином")
    @allure.description("Создаем первого курьера, затем шлем повторный запрос с таким же логином и ждем ошибку 409")
    def test_create_duplicate_courier_error(self, http_session, courier_data):
        # Создаем первого курьера
        response_first = http_session.post(Endpoints.COURIER_CREATE, json=courier_data)
        assert response_first.status_code == 201
        
        # Пытаемся создать точного дубликата
        with allure.step("POST запрос с дублирующимся логином"):
            response_second = http_session.post(Endpoints.COURIER_CREATE, json=courier_data)
            allure.attach(json.dumps(courier_data), "Duplicate Request JSON", allure.attachment_type.JSON)
            allure.attach(response_second.text, "Response JSON", allure.attachment_type.JSON)
            
        with allure.step("Проверка ошибки 409 и сообщения о занятом логине"):
            assert response_second.status_code == 409
            assert response_second.json()["message"] == "Этот логин уже используется. Попробуйте другой."