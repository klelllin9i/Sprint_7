import allure

from methods.order_methods import OrderMethods


@allure.feature('Список заказов')
class TestOrderList:

    @allure.title('В теле ответа возвращается список заказов')
    def test_get_orders_returns_list_of_orders(self):
        response = OrderMethods.get_orders()

        assert response.status_code == 200
        assert isinstance(response.json().get('orders'), list)
