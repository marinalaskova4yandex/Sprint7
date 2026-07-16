#Тест успешного создания курьера (курьера можно создать, чтобы создать курьера, нужно передать в ручку все обязательные поля, запрос возвращает правильный код ответа, успешный запрос возвращает {"ok":true},)
import allure
from urls import Endpoints

@allure.epic("Регистрация курьеров")
@allure.feature("Позитивные сценарии")
class TestCourierCreationSuccess:

    @allure.title("Успешное создание курьера со всеми обязательными полями")
    @allure.description("Проверяем, что при отправке валидных данных курьер создается со статусом 201 и ответом ok: true")
    def test_create_courier_success(self, http_session, courier_data):
        with allure.step("POST запрос на создание курьера со всеми полями"):
            response = http_session.post(Endpoints.COURIER_CREATE, json=courier_data)
            
        with allure.step("Проверка статус-кода 201 и тела ответа"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}