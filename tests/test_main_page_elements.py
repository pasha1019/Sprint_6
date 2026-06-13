import allure
import pytest

from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from data.links import BASE_URL
from pages.main_page import MainPageScooter


class TestQuestions:
    """Тесты блока FAQ: проверка текста ответов для каждого из 8 вопросов."""

    @allure.title('Проверка текста ответов на вопросы о важном')
    @allure.description('Тест проверяет, что текст ответа соответствует ожидаемому для каждого вопроса FAQ')
    @pytest.mark.parametrize("index,expected_text", [
        (1, 'Сутки — 400 рублей. Оплата курьеру — наличными или картой.'),
        (2, 'Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.'),
        (3, 'Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.'),
        (4, 'Только начиная с завтрашнего дня. Но скоро станем расторопнее.'),
        (5, 'Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.'),
        (6, 'Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.'),
        (7, 'Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.'),
        (8, 'Да, обязательно. Всем самокатов! И Москве, и Московской области.'),
    ])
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
