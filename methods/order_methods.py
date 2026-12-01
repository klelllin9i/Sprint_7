import allure
import requests

from data import REQUEST_TIMEOUT
from urls import CANCEL_ORDER_URL, ORDERS_URL


class OrderMethods:

    @staticmethod
    @allure.step('Создать заказ')
    def create_order(payload):
        return requests.post(ORDERS_URL, json=payload, timeout=REQUEST_TIMEOUT)

    @staticmethod
    @allure.step('Получить список заказов')
    def get_orders():
        return requests.get(ORDERS_URL, timeout=REQUEST_TIMEOUT)

    @staticmethod
    @allure.step('Отменить заказ')
    def cancel_order(track):
        return requests.put(CANCEL_ORDER_URL, params={'track': track}, timeout=REQUEST_TIMEOUT)
