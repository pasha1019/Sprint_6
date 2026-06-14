from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import TimeoutException

from locators.locators_order_page import (
    NEXT_BUTTON,
    ORDER_BUTTON,
    CONFIRM_YES_BUTTON,
    CONFIRM_NO_BUTTON,
    SUCCESS_MODAL,
    SUCCESS_HEADER,
    OVERLAY,
    METRO_INPUT,
    DATE_INPUT,
    RENTAL_PERIOD_DROPDOWN,
    INPUT_BY_PLACEHOLDER,
    METRO_OPTION_BY_STATION,
    RENTAL_PERIOD_OPTION,
    COLOR_CHECKBOX,
)


class OrderPage:

    def __init__(self, driver):
        self.driver = driver

    @staticmethod
    def _scroll_to_center(driver, element):
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    def _wait_for_overlay_to_disappear(self):
        try:
            overlay = WebDriverWait(self.driver, 3).until(
                ec.presence_of_element_located(OVERLAY)
            )
            WebDriverWait(self.driver, 5).until(
                ec.invisibility_of_element(overlay)
            )
        except TimeoutException:
            pass

    def _fill_input_by_placeholder(self, placeholder, value):
        locator = (By.XPATH, INPUT_BY_PLACEHOLDER.format(placeholder=placeholder))
        element = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(locator)
        )
        self._scroll_to_center(self.driver, element)
        element.clear()
        element.send_keys(value)

    def _select_metro_station(self, station):
        metro_input = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(METRO_INPUT)
        )
        self._scroll_to_center(self.driver, metro_input)
        metro_input.click()
        metro_input.clear()
        metro_input.send_keys(station)
        option_locator = (By.XPATH, METRO_OPTION_BY_STATION.format(station=station))
        option = WebDriverWait(self.driver, 5).until(
            ec.element_to_be_clickable(option_locator)
        )
        option.click()

    def _select_date(self, date_value):
        date_input = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(DATE_INPUT)
        )
        self._scroll_to_center(self.driver, date_input)
        date_input.click()
        date_input.clear()
        date_input.send_keys(date_value)
        date_input.send_keys(u'\ue007')

    def _select_rental_period(self, period):
        dropdown = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(RENTAL_PERIOD_DROPDOWN)
        )
        self._scroll_to_center(self.driver, dropdown)
        dropdown.click()
        option_locator = (By.XPATH, RENTAL_PERIOD_OPTION.format(period=period))
        option = WebDriverWait(self.driver, 5).until(
            ec.element_to_be_clickable(option_locator)
        )
        option.click()

    def _select_color(self, color):
        checkbox_locator = (By.XPATH, COLOR_CHECKBOX.format(color=color))
        self._scroll_to_center(
            self.driver,
            WebDriverWait(self.driver, 5).until(ec.presence_of_element_located(checkbox_locator)))
        color_element = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(checkbox_locator)
        )
        if not color_element.is_selected():
            color_element.click()

    def fill_step_1(self, name, surname, address, metro, phone):
        self._wait_for_overlay_to_disappear()
        self._fill_input_by_placeholder('* Имя', name)
        self._fill_input_by_placeholder('* Фамилия', surname)
        self._fill_input_by_placeholder('* Адрес: куда привезти заказ', address)
        self._select_metro_station(metro)
        self._fill_input_by_placeholder('* Телефон: на него позвонит курьер', phone)

    def fill_step_2(self, date, period, color, comment):
        self._wait_for_overlay_to_disappear()
        self._select_date(date)
        self._select_rental_period(period)
        self._select_color(color)
        if comment:
            self._fill_input_by_placeholder('Комментарий для курьера', comment)

    def click_next(self):
        next_btn = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(NEXT_BUTTON)
        )
        self._scroll_to_center(self.driver, next_btn)
        next_btn.click()

    def click_order_button(self):
        order_btn = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(ORDER_BUTTON)
        )
        self._scroll_to_center(self.driver, order_btn)
        order_btn.click()

    def confirm_order(self):
        yes_btn = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(CONFIRM_YES_BUTTON)
        )
        yes_btn.click()

    def wait_for_success_modal(self):
        return WebDriverWait(self.driver, 10).until(
            ec.visibility_of_element_located(SUCCESS_MODAL)
        )

    def get_success_text(self):
        modal = self.wait_for_success_modal()
        return modal.text
