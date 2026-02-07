import allure
import pytest

from locators.main_page_locators import *


class TestRoutePicker:

    @allure.title('Проверка отрисовки блока с выбором маршрута при разных адресах')
    def test_route_choice_different_addresses(self, main_page):
        address_from = 'Зубовский бульвар, 37'
        address_to = 'Хамовнический вал, 34'

        with allure.step('Ввести адрес Откуда'):
            main_page.fill_address(direction='from', address=address_from)

        with allure.step('Ввести адрес Куда'):
            main_page.fill_address(direction='to', address=address_to)

        with allure.step('Проверить, что отрисовался блок с выбором маршрута'):
            assert main_page.wait_element_visibility(TYPE_PICKER)

    @allure.title('Проверка отрисовки блока с выбором маршрута при одинаковом адресе')
    def test_route_choice_one_address(self, main_page):
        address = 'Хамовнический вал, 34'

        with allure.step('Ввести адрес Откуда'):
            main_page.fill_address(direction='from', address=address)

        with allure.step('Ввести адрес Куда'):
            main_page.fill_address(direction='to', address=address)

        with allure.step('Проверить, что отрисовался блок с выбором маршрута'):
            main_page.wait_element_visibility(ROUTE_DURATION)
            assert main_page.find_element(TEXT_IN_TYPE_PICKER).text == 'Авто Бесплатно' \
                   and main_page.find_element(ROUTE_DURATION).text == 'В пути 0 мин.'

    @pytest.mark.xfail(reason='Баг - не пересчитывается время при смене тарифа на оптимальный')
    @allure.title('Проверка, что при переключении между видами маршрута происходит смена активного таба и пересчет '
                  'времени и стоимости маршрута')
    def test_change_route_to_optimal(self, main_page):

        with allure.step('Ввести адреса Откуда - Куда'):
            main_page.fill_in_addresses()

        with allure.step('Переключить на другой тариф: оптимальный'):
            default_price = main_page.find_element(TEXT_IN_TYPE_PICKER).text
            default_time = main_page.find_element(ROUTE_DURATION).text
            main_page.change_tariff(type='Оптимальный')

        with allure.step('Проверить, что произошел перерасчет стоимости и времени'):
            new_price = main_page.find_element(TEXT_IN_TYPE_PICKER).text
            new_time = main_page.find_element(ROUTE_DURATION).text
            assert default_price != new_price and default_time != new_time

    @allure.title('Проверка, что при переключении на вид маршрута Свой происходит смена активного таба и становятся '
                  'активны типы передвижения')
    def test_change_route_to_mine(self, main_page):

        with allure.step('Ввести адреса Откуда - Куда'):
            main_page.fill_in_addresses()

        with allure.step('Переключить на другой тариф: свой'):
            main_page.wait_element_visibility(TYPE_PICKER)
            main_page.change_tariff(type='Свой')

        with allure.step('Проверить, что все типы передвижения стали активные'):
            assert len(main_page.find_elements(INACTIVE_ICON)) == 0 \
                   and len(main_page.find_elements(ACTIVE_ICON)) == 6

    @allure.title('Проверка, что при выборе вида маршрута Быстрый активна кнопка Вызвать такси')
    def test_order_taxi_is_clickable(self, main_page):

        with allure.step('Ввести адреса Откуда - Куда'):
            main_page.fill_in_addresses()

        with allure.step('Проверить, что при выборе Быстрый активна кнопка Вызвать такси'):
            main_page.wait_element_visibility(TYPE_PICKER)
            assert main_page.find_element(ACTIVE_TAB).text == 'Быстрый' \
                   and main_page.is_clickable(BUTTON_ORDER_TAXI)

    @allure.title('Проверка, что при выборе вида маршрута Свой, типа передвижения Драйв активна кнопка Забронировать')
    def test_reserve_drive_is_clickable(self, main_page):

        with allure.step('Ввести адреса Откуда - Куда'):
            main_page.fill_in_addresses()

        with allure.step('Переключить на другой тариф: свой'):
            main_page.wait_element_visibility(TYPE_PICKER)
            main_page.change_tariff(type='Свой')

        with allure.step('Выбрать тип передвижения drive'):
            main_page.click(TYPE_DRIVE_ICON)

        with allure.step('Проверить, что при выборе drive активна кнопка Забронировать'):
            assert main_page.is_clickable(BUTTON_RESERVE)
