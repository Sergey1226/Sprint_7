from helpers.courier import generate_random_string


def generate_order_data(color=None):
    """Генерирует данные для создания заказа"""
    return {
        "firstName": generate_random_string(8),
        "lastName": generate_random_string(8),
        "address": f"ул. {generate_random_string(6)}, д. {generate_random_string(2)}",
        "metroStation": 4,
        "phone": "+7999" + generate_random_string(7),
        "rentTime": 3,
        "deliveryDate": "2025-12-31",
        "comment": generate_random_string(15),
        "color": color
    }


def get_color_test_cases():
    """Возвращает тестовые случаи для параметризации цветов"""
    return [
        ['BLACK'],
        ['GREY'], 
        ['BLACK', 'GREY'],
        []
    ]