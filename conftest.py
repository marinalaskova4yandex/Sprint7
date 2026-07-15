import pytest
import requests
import allure
from urls import Endpoints
from new_user import register_new_courier_and_return_login_password
from helpers import generate_random_suffix  # Импортируем готовый генератор

@pytest.fixture
def http_session():
    session = requests.Session()
    yield session
    session.close()

@pytest.fixture
def courier_data():
    """Фикстура возвращает словарь с уникальными данными"""
    suffix = generate_random_suffix(5)  # Чистый вызов без примитивной логики
    return {
        "login": f"lilu_{suffix}",
        "password": "12345",
        "firstName": "lilu"
    }

@pytest.fixture
def registered_courier(http_session):
    with allure.step("Подготовка: Регистрация нового курьера через внешний хелпер"):
        courier_list = register_new_courier_and_return_login_password()
        
    courier_dict = {
        "login": courier_list[0],
        "password": courier_list[1],
        "firstName": courier_list[2]
    }
    yield courier_dict
    
    with allure.step(f"Очистка: Удаление курьера {courier_dict['login']}"):
        login_res = http_session.post(Endpoints.COURIER_LOGIN, json={
            "login": courier_dict["login"], 
            "password": courier_dict["password"]
        })
        if login_res.status_code == 200:
            courier_id = login_res.json().get("id")
            http_session.delete(f"{Endpoints.COURIER_CREATE}/{courier_id}")