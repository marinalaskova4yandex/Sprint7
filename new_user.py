import requests
from urls import Endpoints
from helpers import generate_random_string

def register_new_courier_and_return_login_password():
    login_pass = []
    
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    
    response = requests.post(Endpoints.COURIER_CREATE, data=payload)
    
    if response.status_code == 201:
        login_pass.extend([login, password, first_name])
        
    return login_pass