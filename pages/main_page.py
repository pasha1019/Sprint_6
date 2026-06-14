from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

from data.links import BASE_URL
from locators.locators_main_page import (
    LABEL_IMPORTANT_QUESTION,
    ORDER_BUTTON_TOP,
    ORDER_BUTTON_BOTTOM,
    SCOOTER_LOGO,
    YANDEX_LOGO,
    FAQ_LIST_QUESTIONS,
)
from pages.base_page import BasePage


class MainPageScooter(BasePage):
    """Page object главной страницы сервиса аренды самокатов."""

    def open(self):
        """Открывает главную страницу и ожидает её полной загрузки."""
        self.open_page(BASE_URL)
        self.wait_for_url(BASE_URL)

    def wait_for_main_page(self):
        """Ожидает загрузки главной страницы (URL равен BASE_URL)."""
        self.wait_for_url(BASE_URL)

    def set_user_agent(self, user_agent):
        """Устанавливает User-Agent через Chrome DevTools Protocol для обхода проверок браузера."""
        self.driver.execute_cdp_cmd('Network.setUserAgentOverride', {
            'userAgent': user_agent
        })

    def scroll_to_faq_block(self):
        """Прокручивает страницу к заголовку блока «Вопросы о важном»."""
        faq_label = self._find_visible(LABEL_IMPORTANT_QUESTION)
        self._scroll_to_center(faq_label)

    def find_list_questions(self):
        """Прокручивает к FAQ и возвращает список всех элементов-аккордеонов с вопросами."""
        self.scroll_to_faq_block()
        return WebDriverWait(self.driver, 10).until(
            ec.visibility_of_all_elements_located(FAQ_LIST_QUESTIONS)
        )

    def click_on_question(self, element):
        """Кликает на переданный элемент вопроса и возвращает текст видимого ответа."""
        self._scroll_to_center(element)
        element.click()
        answer = element.find_element(By.XPATH, "./following-sibling::div[contains(@class, 'accordion__panel')]")
        return WebDriverWait(self.driver, 10).until(ec.visibility_of(answer)).text

    def click_question_by_index(self, index):
        """Находит вопрос по индексу (1-based) и возвращает текст соответствующего ответа."""
        questions = self.find_list_questions()
        question = questions[index - 1]
        return self.click_on_question(question)

    def click_order_button_top(self):
        """Нажимает верхнюю кнопку «Заказать», расположенную в шапке страницы."""
        self._click(ORDER_BUTTON_TOP)

    def click_order_button_bottom(self):
        """Прокручивает страницу в самый низ и нажимает нижнюю кнопку «Заказать»."""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        self._click(ORDER_BUTTON_BOTTOM)

    def click_scooter_logo(self):
        """Кликает на логотип «Самоката» для перехода на главную страницу."""
        self._click_js(SCOOTER_LOGO)

    def click_yandex_logo(self):
        """Кликает на логотип Яндекса и возвращает кортеж (handle основного окна, handle нового окна)."""
        main_window = self.driver.current_window_handle
        logo = self._find_clickable(YANDEX_LOGO)
        logo.click()
        WebDriverWait(self.driver, 5).until(
            lambda d: len(d.window_handles) > 1
        )
        new_window = [w for w in self.driver.window_handles if w != main_window][0]
        return main_window, new_window
