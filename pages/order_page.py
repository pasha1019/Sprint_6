from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import TimeoutException


class OrderPage:
    next_button = (By.XPATH, "//button[text()='Далее']")
    order_button = (By.XPATH, "//div[contains(@class,'Order_Buttons')]//button[text()='Заказать']")
    confirm_yes_button = (By.XPATH, "//div[contains(@class,'Order_Modal')]//button[text()='Да']")
    confirm_no_button = (By.XPATH, "//div[contains(@class,'Order_Modal')]//button[text()='Нет']")
    success_modal = (By.XPATH, "//div[contains(@class,'Order_Modal') and contains(.,'Заказ оформлен')]")
    success_header = (By.XPATH, "//div[contains(@class,'Order_Modal')]//div[contains(@class,'Order_ModalHeader')]")

    def __init__(self, driver):
        self.driver = driver

    @staticmethod
    def _scroll_to_center(driver, element):
        """Прокручивает страницу так, чтобы элемент оказался в центре viewport."""
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    def _wait_for_overlay_to_disappear(self):
        """Ожидает исчезновения оверлея, если он есть на странице."""
        try:
            overlay = WebDriverWait(self.driver, 3).until(
                ec.presence_of_element_located((By.XPATH, "//div[contains(@class,'Order_Overlay')]"))
            )
            WebDriverWait(self.driver, 5).until(
                ec.invisibility_of_element(overlay)
            )
        except TimeoutException:
            pass

    def _fill_input_by_placeholder(self, placeholder, value):
        """Находит поле ввода по placeholder, очищает и вводит значение."""
        locator = (By.XPATH, f"//input[@placeholder='{placeholder}']")
        element = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(locator)
        )
        self._scroll_to_center(self.driver, element)
        element.clear()
        element.send_keys(value)

    def _select_metro_station(self, station):
        """Вводит название станции в поле метро и выбирает первый вариант из выпадающего списка."""
        metro_input_locator = (By.XPATH, "//input[@placeholder='* Станция метро']")
        metro_input = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(metro_input_locator)
        )
        self._scroll_to_center(self.driver, metro_input)
        metro_input.click()
        metro_input.clear()
        metro_input.send_keys(station)
        option_locator = (By.XPATH, f"//button[contains(@class,'select-search__option') and contains(.,'{station}')]")
        option = WebDriverWait(self.driver, 5).until(
            ec.element_to_be_clickable(option_locator)
        )
        option.click()

    def _select_date(self, date_value):
        """Вводит дату в поле «Когда привезти самокат» и нажимает Enter."""
        date_input_locator = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
        date_input = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(date_input_locator)
        )
        self._scroll_to_center(self.driver, date_input)
        date_input.click()
        date_input.clear()
        date_input.send_keys(date_value)
        date_input.send_keys(u'\ue007')

    def _select_rental_period(self, period):
        """Открывает дропдаун срока аренды и выбирает указанный период."""
        dropdown_locator = (By.XPATH, "//div[contains(@class,'Dropdown-control')]")
        dropdown = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(dropdown_locator)
        )
        self._scroll_to_center(self.driver, dropdown)
        dropdown.click()
        option_locator = (By.XPATH, f"//div[contains(@class,'Dropdown-menu')]//div[text()='{period}']")
        option = WebDriverWait(self.driver, 5).until(
            ec.element_to_be_clickable(option_locator)
        )
        option.click()

    def _select_color(self, color):
        """Отмечает чекбокс цвета самоката, если он ещё не выбран."""
        checkbox_locator = (By.XPATH, f"//label[contains(@class,'Checkbox_Label') and contains(text(),'{color}')]//input")
        self._scroll_to_center(
            self.driver,
            WebDriverWait(self.driver, 5).until(ec.presence_of_element_located(checkbox_locator)))
        color_element = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(checkbox_locator)
        )
        if not color_element.is_selected():
            color_element.click()

    def fill_step_1(self, name, surname, address, metro, phone):
        """Заполняет шаг 1 формы заказа: имя, фамилия, адрес, метро, телефон."""
        self._wait_for_overlay_to_disappear()
        self._fill_input_by_placeholder('* Имя', name)
        self._fill_input_by_placeholder('* Фамилия', surname)
        self._fill_input_by_placeholder('* Адрес: куда привезти заказ', address)
        self._select_metro_station(metro)
        self._fill_input_by_placeholder('* Телефон: на него позвонит курьер', phone)

    def fill_step_2(self, date, period, color, comment):
        """Заполняет шаг 2 формы заказа: дата, срок аренды, цвет, комментарий."""
        self._wait_for_overlay_to_disappear()
        self._select_date(date)
        self._select_rental_period(period)
        self._select_color(color)
        if comment:
            self._fill_input_by_placeholder('Комментарий для курьера', comment)

    def click_next(self):
        """Нажимает кнопку «Далее» для перехода ко второму шагу формы."""
        next_btn = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(self.next_button)
        )
        self._scroll_to_center(self.driver, next_btn)
        next_btn.click()

    def click_order_button(self):
        """Нажимает кнопку «Заказать» в форме заказа."""
        order_btn = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(self.order_button)
        )
        self._scroll_to_center(self.driver, order_btn)
        order_btn.click()

    def confirm_order(self):
        """Подтверждает заказ в модальном окне кнопкой «Да»."""
        yes_btn = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(self.confirm_yes_button)
        )
        yes_btn.click()

    def wait_for_success_modal(self):
        """Ожидает появления модального окна с сообщением об успешном заказе."""
        return WebDriverWait(self.driver, 10).until(
            ec.visibility_of_element_located(self.success_modal)
        )

    def get_success_text(self):
        """Возвращает текст модального окна успешного заказа."""
        modal = self.wait_for_success_modal()
        return modal.text
