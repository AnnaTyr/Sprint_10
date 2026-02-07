import re

import allure
from pages.base_page import BasePage
from locators.main_page_locators import *


class MainPage(BasePage):

    url = "https://ez-route.stand.praktikum-services.ru/"
    tariffs = {
        "Рабочий": "Для деловых особ, которых отвлекают",
        "Сонный": "Для тех, кто не выспался",
        "Отпускной": "Если пришла пора отдохнуть",
        "Разговорчивый": "Если мысли не выходят из головы",
        "Утешительный": "Если хочется свернуться калачиком",
        "Глянцевый": "Если нужно блистать"
    }

    @allure.step('Заполнить поле ввода')
    def fill_address(self, direction: str, address: str):
        if direction == 'from':
            self.find_element(INPUT_FROM).send_keys(address)
        elif direction == 'to':
            self.find_element(INPUT_TO).send_keys(address)
        else:
            raise Exception('Передано неверное направление')

    @allure.step('Выставить предустановленные адреса Откуда - Куда')
    def fill_in_addresses(self):
        address_from = 'Зубовский бульвар, 37'
        address_to = 'Хамовнический вал, 34'
        self.fill_address("from", address_from)
        self.fill_address('to', address_to)
        self.wait_element_visibility(TYPE_PICKER)

    @allure.step('Выбрать тариф')
    def change_tariff(self, type: str):
        tariffs = self.find_elements(INACTIVE_TAB)
        for tariff in tariffs:
            if tariff.text == type:
                tariff.click()
        assert self.find_element(ACTIVE_TAB).text == type

    @allure.step('Вызвать такси')
    def fill_in_addresses_and_go_to_tariffs(self):
        self.fill_in_addresses()
        self.wait_element_visibility(BUTTON_ORDER_TAXI)
        self.click(BUTTON_ORDER_TAXI)
        self.wait_element_visibility(TARIFF_PICKER)

    @allure.step("Добавить стол для ноутбука в заказ")
    def add_laptop_table(self):
        self.click(ORDER_REQUIREMENTS)
        self.click(LAPTOP_SWITCH)

    @allure.step("Проверить окно поиска заказа")
    def check_car_search_window(self, errors_list: list):
        if not self.wait_element_visibility(SEARCH_TIME):
            errors_list.append("Не отображается таймер поиска машины")

        buttons = self.find_elements(ORDER_BUTTONS)
        for i, button in enumerate(('Отменить', 'Детали')):
            text_content = buttons[i].text
            if not text_content == button:
                errors_list.append(
                    f"Не найдена кнопка {button}"
                )

    @allure.step("Проверить окно заказа")
    def check_car_ordered_window(self, errors_list: list):
        buttons = self.find_elements(ORDER_BUTTONS)
        for i, button in enumerate(('Водитель', 'Отменить', 'Детали')):
            text_content = buttons[i].text
            if button == 'Водитель':
                if not (re.findall(r'\d.\d', text_content) and re.findall(r'[А-ЯЁ][а-яё-]+$', text_content)):
                    errors_list.append(
                        "Не найдено имя и рейтинг водителя"
                    )
            else:
                if not text_content == button:
                    errors_list.append(
                        f"Не найдена кнопка {button}"
                    )

        arrival_time = self.find_element(ARRIVAL_TIME).text
        if not re.findall(r'\d мин. и приедет', arrival_time):
            errors_list.append(
                "Не найдено время ожидания"
            )

        car_number = self.find_element(CAR_NUMBER).text
        if not re.findall(
                r'[а-я] \d{3} [а-я]{2}', car_number
        ):
            errors_list.append(
                "Не найден номер автомобиля"
            )


    @allure.step("Проверить цену в деталях заказа заказа")
    def check_order_details_price(self, price: str, errors_list: list):
        self.find_elements(ORDER_BUTTONS)[1].click()
        if (actual_price := re.findall(r'\d{3}', self.find_element(ORDER_PRICE_IN_DETAILS).text)[0]) not in price:
            errors_list.append(
                "Цена поездки не совпадает c изначальной\n"
                f"Ожидаемая цена: {price}\n"
                f"Фактическая цена: {actual_price}"
            )
