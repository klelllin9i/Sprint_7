import allure
import requests

from data import REQUEST_TIMEOUT
from urls import ORDERS_URL


@allure.feature('Список заказов')
class TestOrderList:

    @allure.title('В теле ответа возвращается список заказов')
    def test_get_orders_returns_list_of_orders(self):
        response = requests.get(ORDERS_URL, timeout=REQUEST_TIMEOUT)

        assert response.status_code == 200
        assert isinstance(response.json().get('orders'), list)
