import allure
import pytest
import requests

import data
from helpers import generate_courier_payload, generate_random_string
from methods.courier_methods import CourierMethods


@allure.feature('Логин курьера')
class TestLoginCourier:

    @allure.title('Курьер может авторизоваться, в ответе есть id')
    def test_login_with_valid_credentials_returns_id(self, registered_courier):
        payload = {
            'login': registered_courier['login'],
            'password': registered_courier['password'],
        }

        response = CourierMethods.login_courier(payload)

        assert response.status_code == 200
        assert isinstance(response.json().get('id'), int)

    @allure.title('Ошибка при неправильном значении поля: {field}')
    @pytest.mark.parametrize('field', ['login', 'password'])
    def test_login_with_wrong_value_returns_error(self, registered_courier, field):
        payload = {
            'login': registered_courier['login'],
            'password': registered_courier['password'],
        }
        payload[field] = generate_random_string(12)

        response = CourierMethods.login_courier(payload)

        assert response.status_code == data.ACCOUNT_NOT_FOUND_CODE
        assert response.json()['message'] == data.ACCOUNT_NOT_FOUND

    @allure.title('Ошибка при отсутствии поля: {field}')
    @pytest.mark.parametrize('field', [
        'login',
        pytest.param(
            'password',
            marks=pytest.mark.xfail(
                reason='Известный баг: сервер не отвечает на логин без поля password',
                raises=requests.exceptions.ReadTimeout,
            ),
        ),
    ])
    def test_login_without_required_field_returns_error(self, registered_courier, field):
        payload = {
            'login': registered_courier['login'],
            'password': registered_courier['password'],
        }
        del payload[field]

        response = CourierMethods.login_courier(payload)

        assert response.status_code == 400
        assert response.json()['message'] == data.NOT_ENOUGH_DATA_TO_LOGIN

    @allure.title('Ошибка при авторизации несуществующего пользователя')
    def test_login_nonexistent_courier_returns_error(self):
        payload = generate_courier_payload()
        del payload['firstName']

        response = CourierMethods.login_courier(payload)

        assert response.status_code == data.ACCOUNT_NOT_FOUND_CODE
        assert response.json()['message'] == data.ACCOUNT_NOT_FOUND
