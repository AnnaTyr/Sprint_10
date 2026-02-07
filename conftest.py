import pytest
from selenium import webdriver

from locators.main_page_locators import *
from tests.base_test import BaseTest
from pages.main_page import MainPage


@pytest.fixture(scope='function')
def create_driver():
    driver = webdriver.Chrome()
    BaseTest.clear_errors_list()
    yield driver

    driver.quit()


@pytest.fixture(scope='function')
def main_page(create_driver):
    """Открывает страницу логина"""
    page = MainPage(create_driver)
    page.open_page(page.url)

    return page


@pytest.fixture(scope='function')
def go_to_tariffs(main_page):
    """Ввод адресов и переход на страницу тарифов"""
    main_page.fill_in_addresses_and_go_to_tariffs()


@pytest.fixture(scope='function')
def create_order(main_page, go_to_tariffs):
    """Заказ такси"""
    main_page.add_laptop_table()
    price = main_page.find_element(ORDER_PRICE).text
    main_page.click(MAKE_ORDER_BUTTON)
    return price
