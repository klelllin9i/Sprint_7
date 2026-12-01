import allure
import requests

from data import REQUEST_TIMEOUT
from urls import COURIER_LOGIN_URL, COURIER_URL


class CourierMethods:

    @staticmethod
    @allure.step('Создать курьера')
    def create_courier(payload):
        return requests.post(COURIER_URL, data=payload, timeout=REQUEST_TIMEOUT)

    @staticmethod
    @allure.step('Авторизовать курьера')
    def login_courier(payload):
        return requests.post(COURIER_LOGIN_URL, data=payload, timeout=REQUEST_TIMEOUT)

    @staticmethod
    @allure.step('Удалить курьера')
    def delete_courier(courier_id):
        return requests.delete(f'{COURIER_URL}/{courier_id}', timeout=REQUEST_TIMEOUT)
