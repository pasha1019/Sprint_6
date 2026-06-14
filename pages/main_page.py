from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import TimeoutException

from locators.locators_main_page import (
    LABEL_IMPORTANT_QUESTION,
    ORDER_BUTTON_TOP,
    ORDER_BUTTON_BOTTOM,
    SCOOTER_LOGO,
    YANDEX_LOGO,
    COOKIE_CONSENT_BUTTON,
    FAQ_LIST_QUESTIONS,
)


class MainPageScooter:

    def __init__(self, driver):
        self.driver = driver

    def accept_cookies(self):
        try:
            button = WebDriverWait(self.driver, 5).until(
                ec.element_to_be_clickable(COOKIE_CONSENT_BUTTON)
            )
            button.click()
            WebDriverWait(self.driver, 3).until(
                ec.invisibility_of_element_located(COOKIE_CONSENT_BUTTON)
            )
        except TimeoutException:
            pass

    @staticmethod
    def _scroll_to_center(driver, element):
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    def scroll_to_faq_block(self):
        faq_label = WebDriverWait(self.driver, 10).until(
            ec.visibility_of_element_located(LABEL_IMPORTANT_QUESTION)
        )
        self._scroll_to_center(self.driver, faq_label)

    def find_list_questions(self):
        self.scroll_to_faq_block()
        return WebDriverWait(self.driver, 10).until(
            ec.visibility_of_all_elements_located(FAQ_LIST_QUESTIONS)
        )

    def click_on_question(self, element):
        self._scroll_to_center(self.driver, element)
        element.click()
        answer = element.find_element(By.XPATH, "./following-sibling::div[contains(@class, 'accordion__panel')]")
        return WebDriverWait(self.driver, 10).until(ec.visibility_of(answer)).text

    def click_question_by_index(self, index):
        questions = self.find_list_questions()
        question = questions[index - 1]
        return self.click_on_question(question)

    def click_order_button_top(self):
        button = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(ORDER_BUTTON_TOP)
        )
        button.click()

    def click_order_button_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        button = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(ORDER_BUTTON_BOTTOM)
        )
        self._scroll_to_center(self.driver, button)
        button.click()

    def click_scooter_logo(self):
        logo = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(SCOOTER_LOGO)
        )
        self.driver.execute_script("arguments[0].click();", logo)

    def click_yandex_logo(self):
        main_window = self.driver.current_window_handle
        logo = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(YANDEX_LOGO)
        )
        logo.click()
        WebDriverWait(self.driver, 5).until(
            lambda d: len(d.window_handles) > 1
        )
        new_window = [w for w in self.driver.window_handles if w != main_window][0]
        return main_window, new_window
