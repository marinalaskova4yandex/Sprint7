#Список заказов(тело ответа возвращается список заказов)
import allure
import json
from urls import Endpoints

@allure.epic("Управление заказами")
@allure.feature("Ручка /api/v1/orders")
class TestGetOrdersList:

    @allure.story("Получение списка заказов")
    @allure.description("Проверяем, что GET-запрос возвращает статус 200, а тело ответа содержит список заказов")
    def test_get_orders_list_success(self, http_session):
        
        # Используем константу ORDERS_CREATE в соответствии с вашим файлом констант
        with allure.step(f"Отправка GET запроса на получение списка заказов: {Endpoints.ORDERS_CREATE}"):
            response = http_session.get(Endpoints.ORDERS_CREATE)
            
            # Логируем ответ бэкенда в Allure-отчет
            allure.attach(
                f"Статус: {response.status_code}\nТело: {response.text}", 
                "Ответ сервера (Response)", 
                allure.attachment_type.TEXT
            )

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Проверка, что в теле ответа возвращается список заказов"):
            response_json = response.json()
            
            # Проверяем, что корневой ключ "orders" присутствует в ответе
            assert "orders" in response_json, "Ключ 'orders' отсутствует в ответе сервера"
            
            # Проверяем, что значение под ключом "orders" является списком (list)
            assert type(response_json["orders"]) is list, "Значение под ключом 'orders' не является списком"