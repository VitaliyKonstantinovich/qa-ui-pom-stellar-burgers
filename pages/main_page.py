import allure

from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step('Кликнуть по элементу через JavaScript')
    def _click_via_js(self, locator):
        element = self.find_element(locator, timeout=15)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step('Проверить, что открыта главная страница')
    def is_main_page_opened(self):
        return self.is_visible(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Нажать кнопку Конструктор')
    def click_constructor_button(self):
        self._click_via_js(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Нажать кнопку Лента заказов')
    def click_order_feed_button(self):
        self._click_via_js(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step('Нажать кнопку входа на главной странице')
    def click_login_button(self):
        self.click(MainPageLocators.LOGIN_BUTTON)

    @allure.step('Открыть детали первого ингредиента')
    def open_first_ingredient_details(self):
        self.click(MainPageLocators.FIRST_INGREDIENT)

    @allure.step('Закрыть модальное окно деталей ингредиента')
    def close_ingredient_details(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_for_invisibility(MainPageLocators.INGREDIENT_DETAILS_MODAL_TITLE)

    @allure.step('Проверить, что модальное окно деталей ингредиента открыто')
    def is_ingredient_details_modal_opened(self):
        return self.is_visible(MainPageLocators.INGREDIENT_DETAILS_MODAL_TITLE)

    @allure.step('Проверить, что модальное окно деталей ингредиента закрыто')
    def is_ingredient_details_modal_closed(self):
        try:
            return self.wait_for_invisibility(
                MainPageLocators.INGREDIENT_DETAILS_MODAL_TITLE
            )
        except Exception:
            return False

    @allure.step('Получить значение счётчика первого ингредиента')
    def get_first_ingredient_counter_value(self):
        ingredient = self.find_element(MainPageLocators.FIRST_INGREDIENT)
        counters = ingredient.find_elements(
            By.XPATH,
            ".//*[contains(@class, 'counter_counter__num')]"
        )

        if not counters:
            return 0

        text = counters[0].text.strip()

        if not text:
            return 0

        return int(text)

    @allure.step('Получить элементы для drag-and-drop')
    def _get_drag_elements(self):
        source = self.find_element(MainPageLocators.FIRST_INGREDIENT)
        target = self.find_element(MainPageLocators.CONSTRUCTOR_DROP_AREA)

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", source
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", target
        )

        return source, target

    @allure.step('Проверить, что счётчик первого ингредиента увеличился')
    def _is_first_ingredient_counter_increased(self, old_value, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: self.get_first_ingredient_counter_value() > old_value
            )
            return True
        except TimeoutException:
            return False

    @allure.step('Перетащить ингредиент через ActionChains')
    def _drag_and_drop_by_action_chains(self):
        source, target = self._get_drag_elements()

        (
            ActionChains(self.driver)
            .click_and_hold(source)
            .pause(0.5)
            .move_to_element(target)
            .pause(0.5)
            .release(target)
            .perform()
        )

    @allure.step('Перетащить ингредиент через drag_and_drop')
    def _drag_and_drop_by_selenium_method(self):
        source, target = self._get_drag_elements()

        ActionChains(self.driver).drag_and_drop(source, target).perform()

    @allure.step('Перетащить ингредиент через JavaScript')
    def _drag_and_drop_via_js(self):
        source, target = self._get_drag_elements()

        self.driver.execute_script(
            """
            const source = arguments[0];
            const target = arguments[1];

            function fireDragEvent(type, elem, dataTransfer) {
                const event = new DragEvent(type, {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                elem.dispatchEvent(event);
            }

            const dataTransfer = new DataTransfer();

            fireDragEvent('dragstart', source, dataTransfer);
            fireDragEvent('dragenter', target, dataTransfer);
            fireDragEvent('dragover', target, dataTransfer);
            fireDragEvent('drop', target, dataTransfer);
            fireDragEvent('dragend', source, dataTransfer);
            """,
            source,
            target
        )

    @allure.step('Добавить первый ингредиент в заказ')
    def add_first_ingredient_to_order(self):
        before_counter = self.get_first_ingredient_counter_value()

        drag_methods = [
            self._drag_and_drop_by_action_chains,
            self._drag_and_drop_by_selenium_method,
            self._drag_and_drop_via_js
        ]

        for drag_method in drag_methods:
            try:
                drag_method()
            except Exception:
                continue

            if self._is_first_ingredient_counter_increased(before_counter):
                return

    @allure.step('Дождаться изменения счётчика первого ингредиента')
    def wait_until_first_ingredient_counter_changes(self, old_value, timeout=15):
        WebDriverWait(self.driver, timeout).until(
            lambda d: self.get_first_ingredient_counter_value() > old_value
        )