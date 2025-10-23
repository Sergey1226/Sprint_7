import pytest
import requests
from helpers.courier import register_new_courier_and_return_login_password
from data.urls import URLs


@pytest.fixture
def create_and_delete_courier():
    """
    Фикстура для создания курьера перед тестом и удаления после
    Использует готовый метод register_new_courier_and_return_login_password
    """
    # Создаем курьера перед тестом
    courier_data = register_new_courier_and_return_login_password()
    
    if courier_data:
        login, password, first_name = courier_data
        
        # Получаем ID курьера для последующего удаления
        login_response = requests.post(
            URLs.COURIER_LOGIN, 
            data={"login": login, "password": password}
        )
        
        courier_id = None
        if login_response.status_code == 200:
            courier_id = login_response.json().get('id')
        
        yield courier_data  # передаем данные в тест
        
        # После теста удаляем курьера
        if courier_id:
            requests.delete(f"{URLs.COURIER}/{courier_id}")
    else:
        yield None


@pytest.fixture
def generate_courier_data():
    """
    Фикстура для генерации данных курьера без создания в системе
    """
    from helpers.courier import generate_random_string
    
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    
    return [login, password, first_name]