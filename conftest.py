import pytest

from helpers import generate_courier_payload
from methods.courier_methods import CourierMethods
from methods.order_methods import OrderMethods


@pytest.fixture
def courier_payload():
    """Данные нового курьера. После теста курьер удаляется."""
    payload = generate_courier_payload()
    yield payload
    credentials = {'login': payload['login'], 'password': payload['password']}
    courier_id = CourierMethods.login_courier(credentials).json().get('id')
    CourierMethods.delete_courier(courier_id)


@pytest.fixture
def registered_courier(courier_payload):
    """Курьер, зарегистрированный до начала теста."""
    CourierMethods.create_courier(courier_payload)
    return courier_payload


@pytest.fixture
def created_tracks():
    """Треки заказов, созданных в тесте. После теста заказы отменяются."""
    tracks = []
    yield tracks
    for track in tracks:
        OrderMethods.cancel_order(track)
