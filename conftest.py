import pytest
import requests
import allure
import json
import random
import string
from urls import Endpoints
from new_user import register_new_courier_and_return_login_password

@pytest.fixture
def http_session():
    """Создает изолированную сессию и логирует запросы в Allure"""
    session = requests.Session()
    yield session
    session.close()

@pytest.fixture
def courier_data():
    """Фикстура возвращает сырой словарь с уникальными данными (без вызовов функций в тесте)"""
    suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=5))
    return {
        "login": f"lilu_{suffix}",
        "password": "12345",
        "firstName": "lilu"
    }

@pytest.fixture
def registered_courier(http_session):
    """Фикстура вызывает внешний метод регистрации курьера, 
    передает его данные в тест и автоматически удаляет его после теста"""
    with allure.step("Подготовка: Регистрация нового курьера через внешний хелпер"):
        courier_list = register_new_courier_and_return_login_password()
        
        # Исправлено: берём элементы строго по их индексам из возвращаемого списка
        courier_dict = {
            "login": courier_list[0],
            "password": courier_list[1],
            "firstName": courier_list[2]
        }
    
    yield courier_dict

    # Очистка базы данных Самоката после завершения теста (Teardown)
    with allure.step(f"Очистка: Удаление курьера {courier_dict['login']}"):
        login_res = http_session.post(Endpoints.COURIER_LOGIN, json={
            "login": courier_dict["login"], 
            "password": courier_dict["password"]
        })
        if login_res.status_code == 200:
            courier_id = login_res.json().get("id")
            http_session.delete(f"{Endpoints.COURIER_CREATE}/{courier_id}")