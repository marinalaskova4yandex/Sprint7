#Создание заказа(можно указать один из цветов — BLACK или GREY, можно указать оба цвета, можно совсем не указывать цвет, ело ответа содержит track)
import allure
import json
import pytest
from urls import Endpoints

@allure.epic("Управление заказами")
@allure.feature("Ручка /api/v1/orders")
class TestCreateOrder:

    @allure.title("Создание заказа с различными вариациями цветов самоката")
    @allure.description(
        "Проверяем параметризацию цветов: "
        "только BLACK, только GREY, оба цвета вместе, а также создание заказа без указания цвета. "
        "Ожидаем статус 201 и наличие ключа track."
    )
    # Параметризуем тест списком различных комбинаций для поля color
    @pytest.mark.parametrize("scooter_color", [
        ["BLACK"],          # Один из цветов
        ["GREY"],           # Один из цветов
        ["BLACK", "GREY"],   # Оба цвета
        []                  # Совсем без цвета
    ])
    def test_create_order_with_different_colors(self, http_session, scooter_color):
        # Базовый эталонный шаблон тела заказа (обязательные данные по документации Самоката)
        order_payload = {
            "firstName": "Lilu",
            "lastName": "Scooterone",
            "address": "Центральная ул., д. 42",
            "metroStation": 4,
            "phone": "+7 999 123 45 67",
            "rentTime": 5,
            "deliveryDate": "2026-08-12",
            "comment": "Жду у подъезда",
            "color": scooter_color  # Подставляем текущий цвет из параметризации
        }

        with allure.step(f"Отправка POST запроса на создание заказа с цветом: {scooter_color}"):
            response = http_session.post(Endpoints.ORDERS_CREATE, json=order_payload)
            
            # Прикрепляем логи запроса и ответа к отчету Allure
            allure.attach(json.dumps(order_payload, indent=2, ensure_ascii=False), "Тело запроса (Request)", allure.attachment_type.JSON)
            allure.attach(f"Статус: {response.status_code}\nТело: {response.text}", "Ответ сервера (Response)", allure.attachment_type.TEXT)

        with allure.step("Проверка, что статус ответа 201 Created"):
            assert response.status_code == 201

        with allure.step("Проверка, что тело ответа содержит ключ 'track'"):
            response_json = response.json()
            assert "track" in response_json
            assert type(response_json["track"]) is int