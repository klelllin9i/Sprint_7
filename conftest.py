import pytest
import requests

from data import REQUEST_TIMEOUT
from helpers import create_courier, delete_courier, generate_courier_payload
from urls import CANCEL_ORDER_URL


@pytest.fixture
def courier_payload():
    """Данные нового курьера. После теста курьер удаляется."""
    payload = generate_courier_payload()
    yield payload
    delete_courier(payload)


@pytest.fixture
def registered_courier(courier_payload):
    """Курьер, зарегистрированный до начала теста."""
    response = create_courier(courier_payload)
    assert response.status_code == 201, f'Не удалось подготовить курьера: {response.text}'
    return courier_payload


@pytest.fixture
def created_tracks():
    """Треки заказов, созданных в тесте. После теста заказы отменяются."""
    tracks = []
    yield tracks
    for track in tracks:
        requests.put(CANCEL_ORDER_URL, params={'track': track}, timeout=REQUEST_TIMEOUT)
