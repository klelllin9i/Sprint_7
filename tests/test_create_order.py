import allure
import pytest

import data
from methods.order_methods import OrderMethods


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Заказ создаётся с параметрами цвета: {color_field}')
    @pytest.mark.parametrize('color_field', [
        {'color': ['BLACK']},
        {'color': ['GREY']},
        {'color': ['BLACK', 'GREY']},
        {},
    ])
    def test_create_order_with_color_options_returns_track(self, created_tracks, color_field):
        payload = {**data.ORDER_PAYLOAD, **color_field}

        response = OrderMethods.create_order(payload)
        created_tracks.append(response.json().get('track'))

        assert response.status_code == 201
        assert isinstance(response.json().get('track'), int)
