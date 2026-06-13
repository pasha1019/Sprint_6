import allure
import pytest

from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from data.links import BASE_URL, YA_URL
from pages.main_page import MainPageScooter
from pages.order_page import OrderPage


class TestOrderScooter:
    """Тесты полного сценария заказа самоката с двух точек входа (верхняя/нижняя кнопка)."""

    @allure.title('Позитивный сценарий заказа самоката')
    @allure.description('Проверка полного флоу с двух точек входа: верхняя и нижняя кнопка «Заказать» → '
                        'заполнить форму → подтвердить → проверить успешное создание → '
                        'логотип Самоката → логотип Яндекса')
    @pytest.mark.parametrize("order_data,entry_point", [
        (
            {
                'name': 'Иван',
                'surname': 'Петров',
                'address': 'ул. Ленина, д. 10',
                'metro': 'Черкизовская',
                'phone': '+79991234567',
                'date': '20.06.2026',
                'rental_period': 'сутки',
                'color': 'чёрный жемчуг',
                'comment': 'Позвонить за час'
            },
            'top'
        ),
        (
            {
                'name': 'Анна',
                'surname': 'Смирнова',
                'address': 'пр. Мира, д. 5, кв. 42',
                'metro': 'Сокольники',
                'phone': '+79997654321',
                'date': '25.06.2026',
                'rental_period': 'двое суток',
                'color': 'серая безысходность',
                'comment': ''
            },
            'bottom'
        ),
    ])
    def test_order_flow(self, driver, order_data, entry_point):
        """Параметризованный тест: заказ через топ/низ → форма → подтверждение → логотипы."""
        main_page = MainPageScooter(driver)
        order_page = OrderPage(driver)
        wait = WebDriverWait(driver, 20)

        with allure.step('Установить User-Agent (Firefox) для обхода проверки браузера'):
            driver.execute_cdp_cmd('Network.setUserAgentOverride', {
                'userAgent': 'Mozilla/5.0 (X11; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/115.0'
            })

        with allure.step('Открыть главную страницу'):
            driver.get(BASE_URL)
            wait.until(ec.url_to_be(BASE_URL))

        with allure.step('Принять cookies'):
            main_page.accept_cookies()

        with allure.step(f'Нажать кнопку «Заказать» ({entry_point})'):
            if entry_point == 'top':
                main_page.click_order_button_top()
            else:
                main_page.click_order_button_bottom()

        with allure.step('Дождаться загрузки страницы заказа'):
            wait.until(ec.url_contains('order'))

        with allure.step('Принять cookies на странице заказа'):
            main_page.accept_cookies()

        with allure.step('Заполнить форму заказа (шаг 1 — данные клиента)'):
            order_page.fill_step_1(
                name=order_data['name'],
                surname=order_data['surname'],
                address=order_data['address'],
                metro=order_data['metro'],
                phone=order_data['phone']
            )

        with allure.step('Нажать «Далее»'):
            order_page.click_next()

        with allure.step('Заполнить форму заказа (шаг 2 — информация об аренде)'):
            order_page.fill_step_2(
                date=order_data['date'],
                period=order_data['rental_period'],
                color=order_data['color'],
                comment=order_data['comment']
            )

        with allure.step('Нажать «Заказать»'):
            order_page.click_order_button()

        with allure.step('Подтвердить заказ в модальном окне'):
            order_page.confirm_order()

        with allure.step('Проверить, что появилось всплывающее окно с сообщением об успешном создании заказа'):
            success_text = order_page.get_success_text()
            assert 'Заказ оформлен' in success_text, (
                f'Ожидался текст "Заказ оформлен", получено: {success_text}'
            )

        with allure.step('Нажать на логотип «Самоката» и проверить переход на главную страницу'):
            main_page.click_scooter_logo()
            wait.until(ec.url_to_be(BASE_URL))
            assert driver.current_url == BASE_URL, (
                f'После клика по логотипу Самоката ожидался URL {BASE_URL}, '
                f'получен: {driver.current_url}'
            )

        with allure.step('Нажать на логотип Яндекса и проверить открытие ya.ru в новом окне'):
            main_window, new_window = main_page.click_yandex_logo()
            driver.switch_to.window(new_window)
            wait.until(ec.url_contains('ya.ru'))
            assert YA_URL in driver.current_url, (
                f'После клика по логотипу Яндекса ожидался URL {YA_URL}, '
                f'получен: {driver.current_url}'
            )
            driver.close()
            driver.switch_to.window(main_window)
