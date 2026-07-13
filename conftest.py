import pytest
import requests
import random
import string
import allure
import json
from urls import Endpoints

@pytest.fixture
def http_session():
    """Создает изолированную сессию и логирует запросы в Allure"""
    session = requests.Session()
    yield session
    session.close()

@pytest.fixture
def generate_courier_data():
    """Возвращает функцию генерации уникальных данных курьера"""
    with allure.step("Генерация уникальных данных курьера"):
        def _generate():
            suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=5))
            return {
                "login": f"lilu_{suffix}",
                "password": "12345",
                "firstName": "lilu"
            }
        return _generate

@pytest.fixture
def register_and_clean_courier(http_session):
    """Регистрирует курьера и гарантирует его удаление из БД после теста"""
    couriers_to_delete = []

    def _register(data):
        with allure.step(f"POST запрос на создание курьера: {Endpoints.COURIER_CREATE}"):
            response = http_session.post(Endpoints.COURIER_CREATE, json=data)
            allure.attach(json.dumps(data, indent=2), "Тело запроса (Request)", allure.attachment_type.JSON)
            allure.attach(f"Статус: {response.status_code}\nТело: {response.text}", "Ответ сервера (Response)", allure.attachment_type.TEXT)
            if response.status_code == 201:
                couriers_to_delete.append(data)
            return response

    yield _register

    # Очистка базы данных (Teardown)
    for courier in couriers_to_delete:
        with allure.step(f"Очистка: Удаление курьера {courier['login']}"):
            login_res = http_session.post(Endpoints.COURIER_LOGIN, json={"login": courier["login"], "password": courier["password"]})
            if login_res.status_code == 200:
                courier_id = login_res.json().get("id")
                http_session.delete(f"{Endpoints.COURIER_CREATE}/{courier_id}")

# --- ДОБАВЛЕННАЯ ФИКСТУРА ДЛЯ ТЕСТОВ АВТОРИЗАЦИИ ---
@pytest.fixture
def registered_courier_data(generate_courier_data, register_and_clean_courier):
    """Создает курьера перед тестом и возвращает его валидные данные (логин и пароль)"""
    with allure.step("Подготовка: Создание курьера для теста авторизации"):
        data = generate_courier_data()
        register_and_clean_courier(data)
        return data