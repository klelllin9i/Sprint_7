import allure
import pytest

import data
from helpers import create_courier, generate_random_string


@allure.feature('Создание курьера')
class TestCreateCourier:

    @allure.title('Курьера можно создать: код 201 и ok = true')
    def test_create_courier_with_valid_data_returns_ok(self, courier_payload):
        response = create_courier(courier_payload)

        assert response.status_code == 201
        assert response.json() == {'ok': True}

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_create_courier_twice_returns_error(self, registered_courier):
        response = create_courier(registered_courier)

        assert response.status_code == data.LOGIN_ALREADY_USED_CODE
        assert response.json()['message'] == data.LOGIN_ALREADY_USED

    @allure.title('Нельзя создать курьера с занятым логином и другими данными')
    def test_create_courier_with_used_login_returns_error(self, registered_courier):
        payload = {
            'login': registered_courier['login'],
            'password': generate_random_string(),
            'firstName': generate_random_string(),
        }

        response = create_courier(payload)

        assert response.status_code == data.LOGIN_ALREADY_USED_CODE
        assert response.json()['message'] == data.LOGIN_ALREADY_USED

    @allure.title('Без обязательного поля курьер не создаётся: {field}')
    @pytest.mark.parametrize('field', ['login', 'password'])
    def test_create_courier_without_required_field_returns_error(self, courier_payload, field):
        payload = {key: value for key, value in courier_payload.items() if key != field}

        response = create_courier(payload)

        assert response.status_code == 400
        assert response.json()['message'] == data.NOT_ENOUGH_DATA_TO_CREATE
