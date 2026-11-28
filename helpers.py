import random
import string

import allure
import requests

from data import REQUEST_TIMEOUT
from urls import COURIER_LOGIN_URL, COURIER_URL


def generate_random_string(length=10):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))


def generate_courier_payload():
    return {
        'login': generate_random_string(),
        'password': generate_random_string(),
        'firstName': generate_random_string(),
    }


@allure.step('Создать курьера')
def create_courier(payload):
    return requests.post(COURIER_URL, data=payload, timeout=REQUEST_TIMEOUT)


@allure.step('Авторизовать курьера')
def login_courier(payload):
    return requests.post(COURIER_LOGIN_URL, data=payload, timeout=REQUEST_TIMEOUT)


@allure.step('Удалить курьера, если он был создан')
def delete_courier(payload):
    credentials = {'login': payload['login'], 'password': payload['password']}
    response = login_courier(credentials)
    if response.status_code == 200:
        courier_id = response.json()['id']
        requests.delete(f'{COURIER_URL}/{courier_id}', timeout=REQUEST_TIMEOUT)
