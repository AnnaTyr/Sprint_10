import pytest
import allure

from tests.base_test import BaseTest
from locators.main_page_locators import *


class TestOrderForm(BaseTest):

    @allure.title('Проверка, что при вызове такси отображается форма заказа со всеми 6 тарифами с одним активным')
    def test_order_form_tariffs(self, main_page, go_to_tariffs):
        with allure.step('Проверить, что в форме 6 тарифов, один из которых активный'):
            tariffs = main_page.find_elements(TCARD_TITLE)
            for i, tariff_name in enumerate(main_page.tariffs.keys()):
                assert tariffs[i].text == tariff_name
            assert main_page.wait_element_visibility(ACTIVE_TCARD)

    @pytest.mark.xfail(reason="Описание тарифов Сонный и Разговорчивый не соответствуют ТЗ")
    @allure.title("Проверка тултипов тарифов")
    def test_tariff_description(self, main_page, go_to_tariffs):
        with allure.step('Проверить отображение описания тарифов'):
            tariffs = main_page.find_elements(TCARD_TITLE)
            for i, (tariff_name, tariff_description) in enumerate(main_page.tariffs.items()):
                tariffs[i].click()
                main_page.wait_element_visibility(TOOLTIP)
                main_page.hover(TOOLTIP)
                if not (tariff_name == (tn := main_page.find_element(TARIFF_NAME_TOOLTIP).text) and \
                    tariff_description == (td := main_page.find_element(TARIFF_DESC_TOOLTIP).text)):
                            self.errors_list.append(
                                "Название или описание тарифа не соответствуют ТЗ:\n"
                                f"Ожидаемое название = {tariff_name}\n"
                                f"Ожидаемое описание = {tariff_description}\n"
                                f"Фактическое название = {tn}\n"
                                f"фактическое описание = {td}\n"
                            )

        self.assert_errors(self.errors_list)

    @allure.title('Проверка отображения блоков под тарифами')
    def test_tariff_page_forms_visibility(self, main_page, go_to_tariffs):
        locators_list = [PHONE_INPUT, PAYMENT_CHOICE, COMMENT_INPUT, ORDER_REQUIREMENTS]

        with allure.step("Проверить отображение элементов"):
            for locator in locators_list:
                if not main_page.find_element(locator):
                    self.errors_list.append(f"Элемент {locator['name']} не отображается на странице\n")

        self.assert_errors(self.errors_list)
