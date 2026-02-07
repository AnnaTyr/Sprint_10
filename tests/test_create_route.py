import allure
from locators.main_page_locators import *


class TestRoute:

    @allure.title('Проверка отрисовки маршрута')
    def test_create_route(self, main_page):
        address_from = 'Хамовнический вал, 34'
        address_to = 'Зубовский бульвар, 37'

        with allure.step('Ввести адрес Откуда'):
            main_page.fill_address(direction='from', address=address_from)

        with allure.step('Ввести адрес Куда'):
            main_page.fill_address(direction='to', address=address_to)

        with allure.step('Проверить, что маршрут отрисовался'):
            main_page.wait_element_visibility(ADDRESS_PIN)
            assert len(main_page.find_elements(ADDRESS_PIN)) == 2
