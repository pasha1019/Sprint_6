from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import TimeoutException


class MainPageScooter:

    label_important_question = (By.XPATH, "//div[contains(@class,'Home_SubHeader') and text()='Вопросы о важном']")
    order_button_top = (By.XPATH, "//*[contains(@class,'Header_Nav')]//button[normalize-space()='Заказать']")
    order_button_bottom = (By.XPATH, "//*[contains(@class,'Home_FinishButton')]//button[normalize-space()='Заказать']")
    scooter_logo = (By.XPATH, "//a[contains(@class,'Header_LogoScooter')]")
    yandex_logo = (By.XPATH, "//a[contains(@class,'Header_LogoYandex')]")
    cookie_consent_button = (By.XPATH, "//button[text()='да все привыкли']")

    class FAQ:
        list_questions = (By.XPATH, "//div[contains(@class,'accordion__heading')]")

    def __init__(self, driver):
        self.driver = driver

    def accept_cookies(self):
        """Нажимает кнопку «да все привыкли» для принятия cookies, если она видна."""
        try:
            button = WebDriverWait(self.driver, 5).until(
                ec.element_to_be_clickable(self.cookie_consent_button)
            )
            button.click()
            WebDriverWait(self.driver, 3).until(
                ec.invisibility_of_element_located(self.cookie_consent_button)
            )
        except TimeoutException:
            pass

    @staticmethod
    def _scroll_to_center(driver, element):
        """Прокручивает страницу так, чтобы элемент оказался в центре viewport."""
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    def scroll_to_faq_block(self):
        """Прокручивает к заголовку «Вопросы о важном»."""
        faq_label = WebDriverWait(self.driver, 10).until(
            ec.visibility_of_element_located(self.label_important_question)
        )
        self._scroll_to_center(self.driver, faq_label)

    def find_list_questions(self):
        """Прокручивает к блоку FAQ и возвращает список всех вопросов-аккордеонов."""
        self.scroll_to_faq_block()
        return WebDriverWait(self.driver, 10).until(
            ec.visibility_of_all_elements_located(self.FAQ.list_questions)
        )
    
    def click_on_question(self, element):
        """Кликает на переданный элемент вопроса и возвращает текст видимого ответа."""
        self._scroll_to_center(self.driver, element)
        element.click()
        answer = element.find_element(By.XPATH, "./following-sibling::div[contains(@class, 'accordion__panel')]")
        return WebDriverWait(self.driver, 10).until(ec.visibility_of(answer)).text

    def click_question_by_index(self, index):
        """Находит вопрос по индексу (1-based) и возвращает текст ответа."""
        questions = self.find_list_questions()
        question = questions[index - 1]
        return self.click_on_question(question)

    def click_order_button_top(self):
        """Нажимает верхнюю кнопку «Заказать» в шапке страницы."""
        button = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(self.order_button_top)
        )
        button.click()

    def click_order_button_bottom(self):
        """Прокручивает вниз и нажимает нижнюю кнопку «Заказать»."""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        button = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(self.order_button_bottom)
        )
        self._scroll_to_center(self.driver, button)
        button.click()

    def click_scooter_logo(self):
        """Кликает на логотип «Самоката» для перехода на главную страницу."""
        logo = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(self.scooter_logo)
        )
        self.driver.execute_script("arguments[0].click();", logo)

    def click_yandex_logo(self):
        """Кликает на логотип Яндекса и возвращает (handle основного окна, handle нового окна)."""
        main_window = self.driver.current_window_handle
        logo = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(self.yandex_logo)
        )
        logo.click()
        WebDriverWait(self.driver, 5).until(
            lambda d: len(d.window_handles) > 1
        )
        new_window = [w for w in self.driver.window_handles if w != main_window][0]
        return main_window, new_window
