import pytest
import allure

from tests.base_test import BaseTest
from locators.main_page_locators import *


class TestMakeTaxiOrder(BaseTest):

    @allure.title("Проверка окна поиска поездки")
    def test_wait_car_window(self, main_page, create_order):
        with allure.step('Проверить окно поиска поездки'):
            main_page.check_car_search_window(self.errors_list)

        self.assert_errors(self.errors_list)

    @allure.title("Проверка окна поездки")
    def test_ordered_car_window(self, main_page, create_order):
        with allure.step('Проверить окно поездки'):
            main_page.wait_element_visibility(SEARCH_TIME)
            main_page.wait_element_invisible(SEARCH_TIME, 60)
            main_page.check_car_ordered_window(self.errors_list)

        self.assert_errors(self.errors_list)

    @allure.title("Проверка деталей заказа")
    def test_order_details(self, main_page, create_order):
        with allure.step('Проверить детали поездки'):
            main_page.wait_element_visibility(SEARCH_TIME)
            main_page.check_order_details_price(create_order, self.errors_list)

        self.assert_errors(self.errors_list)

    @pytest.mark.xfail(reason="Не отменяется заказ")
    @allure.title("Проверка отмены заказа")
    def test_cancel_order(self, main_page, create_order):
        with allure.step('Отменить поездку'):
            main_page.wait_element_visibility(SEARCH_TIME)
            main_page.find_elements(ORDER_BUTTONS)[0].click()
            assert main_page.wait_element_invisible(SEARCH_TIME, 1), 'Не удалось отменить поездку'
