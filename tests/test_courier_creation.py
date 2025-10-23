import pytest
import requests
from data.urls import URLs
from data.messages import ErrorMessages
from helpers.courier import register_new_courier_and_return_login_password, generate_random_string


class TestCreateCourier:
    """Тесты для ручки создания курьера"""
    
    def test_create_courier_success(self):
        courier_data = register_new_courier_and_return_login_password()
        
        assert courier_data is not None
        assert len(courier_data) == 3
        
        login, password, first_name = courier_data
        self._delete_courier(login, password)
    
    def test_create_duplicate_courier_error(self):
        first_courier_data = register_new_courier_and_return_login_password()
        login, password, first_name = first_courier_data
        
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        
        second_response = requests.post(URLs.COURIER, data=payload)
        
        assert second_response.status_code == 409
        assert second_response.json()["message"] == ErrorMessages.DUPLICATE_LOGIN
        
        self._delete_courier(login, password)
    
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_create_courier_missing_required_field(self, missing_field):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        
        del payload[missing_field]
        
        response = requests.post(URLs.COURIER, data=payload)
        
        assert response.status_code == 400
        assert response.json()["message"] == ErrorMessages.MISSING_FIELD_COURIER
    
    def test_create_courier_success_response_code(self):
        courier_data = register_new_courier_and_return_login_password()
        
        assert courier_data is not None  
        assert len(courier_data) == 3
        
        login, password, first_name = courier_data
        self._delete_courier(login, password)
    
    def test_create_courier_success_response_body(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        
        payload = {
            "login": login,
            "password": password
        }
        
        response = requests.post(URLs.COURIER, data=payload)
        
        assert response.status_code == 201
        assert response.json()["ok"] is True
        
        self._delete_courier(login, password)
    
    def test_create_courier_existing_login_error(self):
        first_courier_data = register_new_courier_and_return_login_password()
        login, password, first_name = first_courier_data
        
        second_payload = {
            "login": login,  
            "password": generate_random_string(10),  
            "firstName": generate_random_string(10)  
        }
        
        second_response = requests.post(URLs.COURIER, data=second_payload)
        
        assert second_response.status_code == 409
        assert second_response.json()["message"] == ErrorMessages.DUPLICATE_LOGIN
        
        self._delete_courier(login, password)
    
    def _delete_courier(self, login, password):
        login_response = requests.post(
            URLs.COURIER_LOGIN, 
            data={"login": login, "password": password}
        )
        
        assert login_response.status_code == 200, "Курьер не найден для удаления"
        
        courier_id = login_response.json()["id"]
        delete_response = requests.delete(f"{URLs.COURIER}/{courier_id}")
        
        assert delete_response.status_code == 200, "Не удалось удалить курьера"
        assert delete_response.json()["ok"] is True