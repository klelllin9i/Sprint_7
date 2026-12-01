import allure
import pytest

import data
from helpers import generate_random_string
from methods.courier_methods import CourierMethods


@allure.feature('Создание курьера')
class TestCreateCourier:

    @allure.title('Курьера можно создать: код 201 и ok = true')
    def test_create_courier_with_valid_data_returns_ok(self, courier_payload):
        response = CourierMethods.create_courier(courier_payload)

        assert response.status_code == 201
        assert response.json() == {'ok': True}

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_create_courier_twice_returns_error(self, registered_courier):
        response = CourierMethods.create_courier(registered_courier)

        assert response.status_code == data.LOGIN_ALREADY_USED_CODE
        assert response.json()['message'] == data.LOGIN_ALREADY_USED

    @allure.title('Нельзя создать курьера с занятым логином и другими данными')
    def test_create_courier_with_used_login_returns_error(self, registered_courier):
        payload = {
            'login': registered_courier['login'],
            'password': generate_random_string(),
            'firstName': generate_random_string(),
        }

        response = CourierMethods.create_courier(payload)

        assert response.status_code == data.LOGIN_ALREADY_USED_CODE
        assert response.json()['message'] == data.LOGIN_ALREADY_USED

    @allure.title('Без обязательного поля курьер не создаётся: {field}')
    @pytest.mark.parametrize('field', ['login', 'password'])
    def test_create_courier_without_required_field_returns_error(self, courier_payload, field):
        payload = courier_payload.copy()
        del payload[field]

        response = CourierMethods.create_courier(payload)

        assert response.status_code == 400
        assert response.json()['message'] == data.NOT_ENOUGH_DATA_TO_CREATE
