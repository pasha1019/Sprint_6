from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import TimeoutException

from locators.locators_base_page import COOKIE_CONSENT_BUTTON


class BasePage:
    """Базовый класс для всех page objects. Содержит общие методы работы с элементами."""

    def __init__(self, driver):
        """Сохраняет экземпляр драйвера для использования в дочерних страницах."""
        self.driver = driver

    def _scroll_to_center(self, element):
        """Прокручивает страницу так, чтобы элемент оказался в центре viewport."""
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    def _find_visible(self, locator, timeout=10):
        """Ожидает появления видимого элемента по локатору и возвращает его."""
        return WebDriverWait(self.driver, timeout).until(
            ec.visibility_of_element_located(locator)
        )

    def _find_clickable(self, locator, timeout=10):
        """Ожидает, когда элемент станет кликабельным, и возвращает его."""
        return WebDriverWait(self.driver, timeout).until(
            ec.element_to_be_clickable(locator)
        )

    def _click(self, locator, timeout=10):
        """Ожидает кликабельность, прокручивает до элемента и кликает."""
        element = self._find_clickable(locator, timeout)
        self._scroll_to_center(element)
        element.click()

    def _click_js(self, locator, timeout=10):
        """Кликает по элементу через JavaScript (обходит перекрытия других элементов)."""
        element = self._find_clickable(locator, timeout)
        self.driver.execute_script("arguments[0].click();", element)

    def _fill(self, locator, value, timeout=10):
        """Ожидает кликабельность, прокручивает, очищает поле и вводит указанное значение."""
        element = self._find_clickable(locator, timeout)
        self._scroll_to_center(element)
        element.clear()
        element.send_keys(value)

    def open_page(self, url):
        """Открывает указанный URL в браузере."""
        self.driver.get(url)

    def get_current_url(self):
        """Возвращает текущий URL страницы."""
        return self.driver.current_url

    def switch_to_window(self, handle):
        """Переключает фокус на указанное окно по его handle."""
        self.driver.switch_to.window(handle)

    def close_window(self):
        """Закрывает текущее окно браузера."""
        self.driver.close()

    def wait_for_url(self, url, timeout=10):
        """Ожидает, когда текущий URL станет равен указанному."""
        WebDriverWait(self.driver, timeout).until(ec.url_to_be(url))

    def wait_for_url_contains(self, text, timeout=10):
        """Ожидает, когда текущий URL начнёт содержать указанный текст."""
        WebDriverWait(self.driver, timeout).until(ec.url_contains(text))

    def accept_cookies(self, timeout=5):
        """Нажимает кнопку «да все привыкли» для принятия cookies, если баннер виден."""
        try:
            button = self._find_clickable(COOKIE_CONSENT_BUTTON, timeout)
            button.click()
            WebDriverWait(self.driver, 3).until(
                ec.invisibility_of_element_located(COOKIE_CONSENT_BUTTON)
            )
        except TimeoutException:
            pass
