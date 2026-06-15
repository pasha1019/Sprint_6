import allure
import pytest

from data.links import BASE_URL, YA_URL
from data.static import ORDER_PARAMS, USER_AGENT
from pages.main_page import MainPageScooter
from pages.order_page import OrderPage


class TestOrderScooter:

    @allure.title('Открытие формы заказа через верхнюю кнопку «Заказать»')
    @allure.description('Проверка, что клик по верхней кнопке «Заказать» открывает страницу заказа')
    def test_open_order_form_top(self, driver):
        main_page = MainPageScooter(driver)
        order_page = OrderPage(driver)

        with allure.step('Установить User-Agent'):
            main_page.set_user_agent(USER_AGENT)
        with allure.step('Открыть главную страницу и принять cookies'):
            main_page.open()
            main_page.accept_cookies()
        with allure.step('Нажать кнопку «Заказать» в шапке страницы'):
            main_page.click_order_button_top()
        with allure.step('Проверить, что открылась страница заказа'):
            order_page.wait_for_order_page()
            assert 'order' in main_page.get_current_url()

    @allure.title('Открытие формы заказа через нижнюю кнопку «Заказать»')
    @allure.description('Проверка, что клик по нижней кнопке «Заказать» открывает страницу заказа')
    def test_open_order_form_bottom(self, driver):
        main_page = MainPageScooter(driver)
        order_page = OrderPage(driver)

        with allure.step('Установить User-Agent'):
            main_page.set_user_agent(USER_AGENT)
        with allure.step('Открыть главную страницу и принять cookies'):
            main_page.open()
            main_page.accept_cookies()
        with allure.step('Прокрутить страницу вниз и нажать кнопку «Заказать»'):
            main_page.click_order_button_bottom()
        with allure.step('Проверить, что открылась страница заказа'):
            order_page.wait_for_order_page()
            assert 'order' in main_page.get_current_url()

    @allure.title('Оформление заказа — проверка сообщения об успехе')
    @allure.description('Заполнение всех полей формы, подтверждение заказа и проверка текста «Заказ оформлен»')
    @pytest.mark.parametrize("order_data", [p[0] for p in ORDER_PARAMS])
    def test_successful_order(self, driver, order_data):
        with allure.step('Оформить заказ'):
            main_page, order_page = self._complete_order(driver, order_data)
        with allure.step('Проверить сообщение об успешном создании заказа'):
            success_text = order_page.get_success_text()
            assert 'Заказ оформлен' in success_text, (
                f'Ожидался текст "Заказ оформлен", получено: {success_text}'
            )

    @allure.title('Переход на главную страницу по логотипу Самоката после заказа')
    @allure.description('После оформления заказа клик по логотипу «Самоката» возвращает на главную страницу')
    def test_scooter_logo_after_order(self, driver):
        with allure.step('Оформить заказ'):
            main_page, order_page = self._complete_order(driver, ORDER_PARAMS[0][0])
        with allure.step('Нажать на логотип «Самоката»'):
            main_page.click_scooter_logo()
            main_page.wait_for_main_page()
        with allure.step('Проверить, что произошёл переход на главную страницу'):
            assert main_page.get_current_url() == BASE_URL, (
                f'После клика по логотипу Самоката ожидался URL {BASE_URL}, '
                f'получен: {main_page.get_current_url()}'
            )

    @allure.title('Переход на ya.ru по логотипу Яндекса после заказа')
    @allure.description('После оформления заказа клик по логотипу Яндекса открывает ya.ru в новом окне')
    def test_yandex_logo_after_order(self, driver):
        with allure.step('Оформить заказ'):
            main_page, order_page = self._complete_order(driver, ORDER_PARAMS[0][0])
        with allure.step('Нажать на логотип Яндекса'):
            main_window, new_window = main_page.click_yandex_logo()
        with allure.step('Переключиться на новое окно и проверить URL'):
            main_page.switch_to_window(new_window)
            main_page.wait_for_url_contains('ya.ru')
            assert YA_URL in main_page.get_current_url(), (
                f'После клика по логотипу Яндекса ожидался URL {YA_URL}, '
                f'получен: {main_page.get_current_url()}'
            )

    def _complete_order(self, driver, order_data, entry_point='top'):
        main_page = MainPageScooter(driver)
        order_page = OrderPage(driver)

        with allure.step('Установить User-Agent'):
            main_page.set_user_agent(USER_AGENT)
        with allure.step('Открыть главную страницу и принять cookies'):
            main_page.open()
            main_page.accept_cookies()
        with allure.step(f'Нажать кнопку «Заказать» ({entry_point})'):
            if entry_point == 'top':
                main_page.click_order_button_top()
            else:
                main_page.click_order_button_bottom()
        with allure.step('Дождаться загрузки страницы заказа и принять cookies'):
            order_page.wait_for_order_page()
            main_page.accept_cookies()
        with allure.step('Заполнить шаг 1 — данные клиента'):
            order_page.fill_step_1(
                name=order_data['name'],
                surname=order_data['surname'],
                address=order_data['address'],
                metro=order_data['metro'],
                phone=order_data['phone']
            )
        with allure.step('Нажать «Далее»'):
            order_page.click_next()
        with allure.step('Заполнить шаг 2 — информация об аренде'):
            order_page.fill_step_2(
                date=order_data['date'],
                period=order_data['rental_period'],
                color=order_data['color'],
                comment=order_data['comment']
            )
        with allure.step('Нажать «Заказать» и подтвердить заказ'):
            order_page.click_order_button()
            order_page.confirm_order()
        with allure.step('Дождаться сообщения об успешном создании заказа'):
            order_page.wait_for_success_modal()

        return main_page, order_page
