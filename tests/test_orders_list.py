import requests
from data.urls import URLs


class TestOrdersList:
    """Тесты для ручки получения списка заказов /api/v1/orders"""

    def test_get_orders_list_returns_list(self):
        response = requests.get(URLs.ORDERS)
        
        assert response.status_code == 200
        
        response_data = response.json()
        
        assert "orders" in response_data
        assert isinstance(response_data["orders"], list)