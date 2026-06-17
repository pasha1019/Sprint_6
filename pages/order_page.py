from selenium.common.exceptions import TimeoutException

from data.static import USER_AGENT
from locators.locators_order_page import (
    NEXT_BUTTON,
    ORDER_BUTTON,
    CONFIRM_YES_BUTTON,
    SUCCESS_MODAL,
    OVERLAY,
    METRO_INPUT,
    DATE_INPUT,
    RENTAL_PERIOD_DROPDOWN,
    INPUT_BY_PLACEHOLDER,
    METRO_OPTION_BY_STATION,
    RENTAL_PERIOD_OPTION,
    COLOR_CHECKBOX,
)
from pages.base_page import BasePage
from pages.main_page import MainPageScooter


class OrderPage(BasePage):
    """Page object страницы оформления заказа самоката."""

    def wait_for_order_page(self):
        """Ожидает загрузки страницы заказа (URL содержит 'order') и возвращает текущий URL."""
        return self.wait_for_url_contains('order')

    def _wait_for_overlay_to_disappear(self):
        """Ожидает исчезновения фонового оверлея, если он перекрывает элементы формы."""
        try:
            self._find_present(OVERLAY, timeout=3)
            self._wait_for_invisibility_of(OVERLAY, timeout=5)
        except TimeoutException:
            pass

    def _fill_input_by_placeholder(self, placeholder, value):
        """Находит поле ввода по тексту placeholder и вводит указанное значение."""
        locator = self._format_locator(INPUT_BY_PLACEHOLDER, placeholder=placeholder)
        self._fill(locator, value)

    def _select_metro_station(self, station):
        """Вводит название станции метро и выбирает первый вариант из выпадающего списка."""
        self._fill(METRO_INPUT, station)
        option_locator = self._format_locator(METRO_OPTION_BY_STATION, station=station)
        self._click(option_locator)

    def _select_date(self, date_value):
        """Вводит дату в поле «Когда привезти самокат» и нажимает Enter для подтверждения."""
        self._fill_and_submit(DATE_INPUT, date_value)

    def _select_rental_period(self, period):
        """Открывает дропдаун срока аренды и выбирает указанный период (сутки, двое суток и т.д.)."""
        self._click(RENTAL_PERIOD_DROPDOWN)
        option_locator = self._format_locator(RENTAL_PERIOD_OPTION, period=period)
        self._click(option_locator)

    def _select_color(self, color):
        """Отмечает чекбокс соответствующего цвета самоката, если он ещё не выбран."""
        checkbox_locator = self._format_locator(COLOR_CHECKBOX, color=color)
        self._ensure_checked(checkbox_locator)

    def fill_step_1(self, name, surname, address, metro, phone):
        """Заполняет шаг 1 формы заказа: имя, фамилия, адрес, станция метро, телефон."""
        self._wait_for_overlay_to_disappear()
        self._fill_input_by_placeholder('* Имя', name)
        self._fill_input_by_placeholder('* Фамилия', surname)
        self._fill_input_by_placeholder('* Адрес: куда привезти заказ', address)
        self._select_metro_station(metro)
        self._fill_input_by_placeholder('* Телефон: на него позвонит курьер', phone)

    def fill_step_2(self, date, period, color, comment):
        """Заполняет шаг 2 формы заказа: дата доставки, срок аренды, цвет самоката, комментарий."""
        self._wait_for_overlay_to_disappear()
        self._select_date(date)
        self._select_rental_period(period)
        self._select_color(color)
        if comment:
            self._fill_input_by_placeholder('Комментарий для курьера', comment)

    def click_next(self):
        """Нажимает кнопку «Далее» для перехода ко второму шагу формы."""
        self._click(NEXT_BUTTON)

    def click_order_button(self):
        """Нажимает кнопку «Заказать» в форме заказа."""
        self._click(ORDER_BUTTON)

    def confirm_order(self):
        """Подтверждает заказ в модальном окне кнопкой «Да»."""
        self._click(CONFIRM_YES_BUTTON)

    def wait_for_success_modal(self):
        """Ожидает появления модального окна с сообщением об успешном заказе и возвращает его."""
        return self._find_visible(SUCCESS_MODAL)

    def get_success_text(self):
        """Возвращает текст модального окна, подтверждающего успешное создание заказа."""
        modal = self.wait_for_success_modal()
        return modal.text

    def complete_order(self, driver, order_data):
        """Полный цикл оформления заказа: создаёт MainPageScooter, открывает главную, заполняет форму, подтверждает.
        Возвращает кортеж (main_page, self)."""
        main_page = MainPageScooter(driver)
        main_page.set_user_agent(USER_AGENT)
        main_page.open()
        main_page.accept_cookies()
        main_page.click_order_button_top()
        self.wait_for_order_page()
        main_page.accept_cookies()
        self.fill_step_1(
            name=order_data['name'],
            surname=order_data['surname'],
            address=order_data['address'],
            metro=order_data['metro'],
            phone=order_data['phone']
        )
        self.click_next()
        self.fill_step_2(
            date=order_data['date'],
            period=order_data['rental_period'],
            color=order_data['color'],
            comment=order_data['comment']
        )
        self.click_order_button()
        self.confirm_order()
        self.wait_for_success_modal()
        return main_page, self
