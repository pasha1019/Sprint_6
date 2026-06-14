from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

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


class OrderPage(BasePage):
    """Page object страницы оформления заказа самоката."""

    def wait_for_order_page(self):
        """Ожидает загрузки страницы заказа (URL содержит 'order')."""
        self.wait_for_url_contains('order')

    def _wait_for_overlay_to_disappear(self):
        """Ожидает исчезновения фонового оверлея, если он перекрывает элементы формы."""
        try:
            overlay = WebDriverWait(self.driver, 3).until(
                ec.presence_of_element_located(OVERLAY)
            )
            WebDriverWait(self.driver, 5).until(
                ec.invisibility_of_element(overlay)
            )
        except Exception:
            pass

    def _fill_input_by_placeholder(self, placeholder, value):
        """Находит поле ввода по тексту placeholder и вводит указанное значение."""
        locator = (By.XPATH, INPUT_BY_PLACEHOLDER.format(placeholder=placeholder))
        self._fill(locator, value)

    def _select_metro_station(self, station):
        """Вводит название станции метро и выбирает первый вариант из выпадающего списка."""
        self._fill(METRO_INPUT, station)
        option_locator = (By.XPATH, METRO_OPTION_BY_STATION.format(station=station))
        self._click(option_locator)

    def _select_date(self, date_value):
        """Вводит дату в поле «Когда привезти самокат» и нажимает Enter для подтверждения."""
        date_input = self._find_clickable(DATE_INPUT)
        self._scroll_to_center(date_input)
        date_input.click()
        date_input.clear()
        date_input.send_keys(date_value)
        date_input.send_keys(u'\ue007')

    def _select_rental_period(self, period):
        """Открывает дропдаун срока аренды и выбирает указанный период (сутки, двое суток и т.д.)."""
        self._click(RENTAL_PERIOD_DROPDOWN)
        option_locator = (By.XPATH, RENTAL_PERIOD_OPTION.format(period=period))
        self._click(option_locator)

    def _select_color(self, color):
        """Отмечает чекбокс соответствующего цвета самоката, если он ещё не выбран."""
        checkbox_locator = (By.XPATH, COLOR_CHECKBOX.format(color=color))
        checkbox = WebDriverWait(self.driver, 5).until(ec.presence_of_element_located(checkbox_locator))
        self._scroll_to_center(checkbox)
        color_element = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(checkbox_locator)
        )
        if not color_element.is_selected():
            color_element.click()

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
