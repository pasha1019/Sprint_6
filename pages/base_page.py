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
        """Ожидает, когда текущий URL станет равен указанному, и возвращает его."""
        WebDriverWait(self.driver, timeout).until(ec.url_to_be(url))
        return self.driver.current_url

    def wait_for_url_contains(self, text, timeout=10):
        """Ожидает, когда текущий URL начнёт содержать указанный текст, и возвращает его."""
        WebDriverWait(self.driver, timeout).until(ec.url_contains(text))
        return self.driver.current_url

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

    def set_user_agent(self, user_agent):
        """Устанавливает User-Agent через Chrome DevTools Protocol."""
        self.driver.execute_cdp_cmd('Network.setUserAgentOverride', {
            'userAgent': user_agent
        })

    def scroll_to_bottom(self):
        """Прокручивает страницу в самый низ."""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def get_current_window_handle(self):
        """Возвращает handle текущего окна."""
        return self.driver.current_window_handle

    def get_window_handles(self):
        """Возвращает список всех handles окон."""
        return self.driver.window_handles

    def wait_for_new_window(self, timeout=5):
        """Ожидает появления нового окна (количество окон становится больше 1)."""
        WebDriverWait(self.driver, timeout).until(
            lambda d: len(d.window_handles) > 1
        )

    def _find_all_visible(self, locator, timeout=10):
        """Ожидает появления всех видимых элементов по локатору и возвращает их список."""
        return WebDriverWait(self.driver, timeout).until(
            ec.visibility_of_all_elements_located(locator)
        )

    def _click_element(self, element):
        """Прокручивает к элементу и кликает на него."""
        self._scroll_to_center(element)
        element.click()

    def _get_text_of_visible_child(self, parent_element, child_xpath, timeout=10):
        """Находит дочерний элемент по XPath, ожидает его видимости и возвращает текст."""
        child = parent_element.find_element('xpath', child_xpath)
        return WebDriverWait(self.driver, timeout).until(
            ec.visibility_of(child)
        ).text

    def _format_locator(self, template, **kwargs):
        """Форматирует шаблон локатора и возвращает кортеж ('xpath', ...)."""
        return ('xpath', template.format(**kwargs))

    def _fill_and_submit(self, locator, value):
        """Заполняет поле и нажимает Enter."""
        element = self._find_clickable(locator)
        self._scroll_to_center(element)
        element.click()
        element.clear()
        element.send_keys(value)
        element.send_keys(u'\ue007')

    def _ensure_checked(self, locator):
        """Отмечает чекбокс, если он ещё не выбран."""
        element = self._find_clickable(locator)
        self._scroll_to_center(element)
        if not element.is_selected():
            element.click()

    def _wait_for_invisibility_of(self, locator, timeout=5):
        """Ожидает исчезновения элемента с экрана."""
        WebDriverWait(self.driver, timeout).until(
            ec.invisibility_of_element_located(locator)
        )

    def _find_present(self, locator, timeout=5):
        """Ожидает появления элемента в DOM."""
        return WebDriverWait(self.driver, timeout).until(
            ec.presence_of_element_located(locator)
        )
