#Тест успешного создания курьера (курьера можно создать, чтобы создать курьера, нужно передать в ручку все обязательные поля, запрос возвращает правильный код ответа, успешный запрос возвращает {"ok":true},)
import allure

@allure.epic("Регистрация курьеров")
@allure.feature("Позитивные сценарии")
class TestCourierCreationSuccess:

    @allure.story("Успешное создание курьера со всеми обязательными полями")
    @allure.description("Проверяем, что при отправке валидных данных курьер создается со статусом 201 и ответом ok: true")
    def test_create_courier_success(self, generate_courier_data, register_and_clean_courier):
        data = generate_courier_data()
        response = register_and_clean_courier(data)
        
        with allure.step("Проверка статус-кода 201 и тела ответа"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}