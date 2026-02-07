from selenium.webdriver.common.by import By

INPUT_FROM = {
    'locator': [By.XPATH, '//input[@id="from"]'],
    'name': 'Поле ввода откуда'
}
INPUT_TO = {
    'locator': [By.XPATH, '//input[@id="to"]'],
    'name': 'Поле ввода куда'
}
ADDRESS_PIN = {
    'locator': [By.XPATH, '//ymaps[contains(@class, "route-pin__text-a")]'],
    'name': 'Пин с адресом'
}
TYPE_PICKER = {
    'locator': [By.XPATH, '//div[@class="type-picker shown"]'],
    'name': 'Блок с выбором маршрута'
}
TEXT_IN_TYPE_PICKER = {
    'locator': [By.XPATH, '//div[@class="text"]'],
    'name': 'Текст в блоке с выбором маршрута'
}
ROUTE_DURATION = {
    'locator': [By.XPATH, '//div[@class="duration"]'],
    'name': 'Длительность маршрута'
}
ACTIVE_TAB = {
    'locator': [By.XPATH, '//div[@class="mode active"]'],
    'name': 'Активный таб'
}
INACTIVE_TAB = {
    'locator': [By.XPATH, '//div[@class="mode"]'],
    'name': 'Неактивный таб'
}
INACTIVE_ICON = {
    'locator': [By.XPATH, '//div[contains(@class, "type disabled")]'],
    'name': 'Неактивная иконка типа передвижения'
}
ACTIVE_ICON = {
    'locator': [By.XPATH, '//div[contains(@class, "type")]/img[@class="type-icon"]'],
    'name': 'Активная иконка типа передвижения'
}
BUTTON_ORDER_TAXI = {
    'locator': [By.XPATH, '//button[text()="Вызвать такси"]'],
    'name': 'Кнопка Вызвать такси'
}
TYPE_DRIVE_ICON = {
    'locator': [By.XPATH, '//div[@class="type drive"]'],
    'name': 'Иконка типа передвижения drive'
}
BUTTON_RESERVE = {
    'locator': [By.XPATH, '//button[text()="Забронировать"]'],
    'name': 'Кнопка Забронировать'
}
TARIFF_PICKER = {
    'locator': [By.XPATH, '//div[@class="tariff-picker shown"]'],
    'name': 'Форма выбора тарифа'
}
ACTIVE_TCARD = {
    'locator': [By.XPATH, '//div[@class="tcard active"]'],
    'name': 'Активная карточка тарифа'
}
TCARD_TITLE = {
    'locator': [By.XPATH, '//div[@class="tcard-title"]'],
    'name': 'Название тарифа в карточке'
}
ORDER_PRICE = {
    'locator': [By.XPATH, '//div[@class="tcard active"]//div[@class="tcard-price"]'],
    'name': 'Название тарифа в карточке'
}
ORDER_PRICE_IN_DETAILS = {
    'locator': [By.XPATH, '//div[text()="Еще про поездку"]/../div[@class="o-d-sh"]'],
    'name': 'Цена поездки в деталях заказа'
}
TOOLTIP = {
    'locator': [By.XPATH, '//button[@customclass="tcard-i"]'],
    'name': 'Тултип тарифа'
}
TARIFF_NAME_TOOLTIP = {
    'locator': [By.XPATH, '//div[@class="i-title"]'],
    'name': 'Название тарифа в тултипе'
}
TARIFF_DESC_TOOLTIP = {
    'locator': [By.XPATH, '//div[@class="i-dPrefix"]'],
    'name': 'Описание тарифа в тултипе'
}
PHONE_INPUT = {
    'locator': [By.XPATH, '//div[@class="np-button"]'],
    'name': 'Название тарифа в карточке'
}
COMMENT_INPUT = {
    'locator': [By.XPATH, '//input[@id="comment"]'],
    'name': 'Тултип тарифа'
}
PAYMENT_CHOICE = {
    'locator': [By.XPATH, '//div[contains(@class, "pp-button")]'],
    'name': 'Название тарифа в тултипе'
}
ORDER_REQUIREMENTS = {
    'locator': [By.XPATH, '//div[@class="reqs"]'],
    'name': 'Описание тарифа в тултипе'
}
LAPTOP_SWITCH = {
    'locator': [By.XPATH, '//span[@class="slider round"]'],
    'name': 'Переключатель столика ноутбука'
}
MAKE_ORDER_BUTTON = {
    'locator': [By.XPATH, '//button[@class="smart-button"]'],
    'name': 'Кнопка заказа такси'
}
SEARCH_TIME = {
    'locator': [By.XPATH, '//div[@class="order-header-time"]'],
    'name': 'Таймер поиска заказа'
}

ARRIVAL_TIME = {
    'locator': [By.XPATH, '//div[@class="order-header-title"]'],
    'name': 'Кнопка заказа такси'
}
CAR_NUMBER = {
    'locator': [By.XPATH, '//div[@class="number"]'],
    'name': 'Кнопка заказа такси'
}
ORDER_BUTTONS = {
    'locator': [By.XPATH, '//div[@class="order-btn-group"]'],
    'name': 'Кнопка заказа такси'
}