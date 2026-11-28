import allure
import pytest
import requests

import data
from urls import ORDERS_URL


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Заказ создаётся с цветом: {color}')
    @pytest.mark.parametrize('color', [['BLACK'], ['GREY'], ['BLACK', 'GREY'], None])
    def test_create_order_with_color_options_returns_track(self, created_tracks, color):
        payload = dict(data.ORDER_PAYLOAD)
        if color is not None:
            payload['color'] = color

        response = requests.post(ORDERS_URL, json=payload, timeout=data.REQUEST_TIMEOUT)
        if response.status_code == 201:
            created_tracks.append(response.json().get('track'))

        assert response.status_code == 201
        assert isinstance(response.json().get('track'), int)
