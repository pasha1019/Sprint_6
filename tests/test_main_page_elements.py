import allure
import pytest

from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from data.links import BASE_URL
from data.static import FAQ_ANSWERS
from pages.main_page import MainPageScooter


class TestQuestions:
    """Тесты блока FAQ: проверка текста ответов для каждого из 8 вопросов."""

    @allure.title('Проверка текста ответов на вопросы о важном')
    @allure.description('Тест проверяет, что текст ответа соответствует ожидаемому для каждого вопроса FAQ')
    @pytest.mark.parametrize("index,expected_text", FAQ_ANSWERS.items())
    def test_faq_answer(self, driver, index, expected_text):
        """Параметризованный тест: открыть главную, принять cookies, кликнуть на вопрос, проверить ответ."""
        wait = WebDriverWait(driver, 20)
        driver.get(BASE_URL)
        wait.until(ec.url_to_be(BASE_URL))
        page = MainPageScooter(driver)
        with allure.step('Принять cookies'):
            page.accept_cookies()
        with allure.step(f'Кликнуть на вопрос {index} и проверить ответ'):
            actual_text = page.click_question_by_index(index)
        with allure.step('Сравнить фактический текст с ожидаемым'):
            assert actual_text == expected_text, (
                f'Текст ответа на вопрос {index} не совпадает.\n'
                f'Ожидалось: {expected_text}\n'
                f'Получено:  {actual_text}'
            )
