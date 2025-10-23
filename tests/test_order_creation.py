import pytest
import requests
from data.urls import URLs
from data.order_data import generate_order_data, get_color_test_cases


class TestOrderCreation:
    """Тесты для ручки создания заказа /api/v1/orders"""

    @pytest.mark.parametrize('color', get_color_test_cases())
    def test_create_order_with_different_colors(self, color):
        """Создание заказа с разными вариантами цветов"""
        payload = generate_order_data(color=color)
        
        response = requests.post(URLs.ORDERS, json=payload)
        
        assert response.status_code == 201
        response_data = response.json()
        assert "track" in response_data
        assert isinstance(response_data["track"], int)

    def test_create_order_with_black_color(self): 
        payload = generate_order_data(color=['BLACK'])
        
        response = requests.post(URLs.ORDERS, json=payload)
        
        assert response.status_code == 201
        assert "track" in response.json()

    def test_create_order_with_grey_color(self):
        payload = generate_order_data(color=['GREY'])
        
        response = requests.post(URLs.ORDERS, json=payload)
        
        assert response.status_code == 201
        assert "track" in response.json()

    def test_create_order_with_both_colors(self):
        payload = generate_order_data(color=['BLACK', 'GREY'])
        
        response = requests.post(URLs.ORDERS, json=payload)
        
        assert response.status_code == 201
        assert "track" in response.json()

    def test_create_order_without_color(self):
        payload = generate_order_data()  
        
        response = requests.post(URLs.ORDERS, json=payload)
        
        assert response.status_code == 201
        assert "track" in response.json()

    def test_create_order_response_contains_track(self):
        payload = generate_order_data(color=['BLACK'])
        
        response = requests.post(URLs.ORDERS, json=payload)
        
        assert response.status_code == 201
        response_data = response.json()
        assert "track" in response_data
        assert isinstance(response_data["track"], int)
        assert response_data["track"] > 0