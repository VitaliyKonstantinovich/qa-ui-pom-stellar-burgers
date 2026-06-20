import allure

from selenium.webdriver.support.ui import WebDriverWait

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    @allure.step('Нажать кнопку оформления заказа')
    def click_make_order_button(self):
        button = self.find_element(OrderPageLocators.MAKE_ORDER_BUTTON, timeout=15)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            button
        )
        self.driver.execute_script("arguments[0].click();", button)

    @allure.step('Проверить, что модальное окно заказа открыто')
    def is_order_modal_opened(self):
        return self.is_visible(OrderPageLocators.ORDER_MODAL)

    @allure.step('Получить номер созданного заказа')
    def get_order_number(self):
        def real_order_number_is_ready(driver):
            text = self.get_text(OrderPageLocators.ORDER_NUMBER, timeout=15).strip()
            return text if text.isdigit() and text != '9999' else False

        return WebDriverWait(self.driver, 40).until(real_order_number_is_ready)

    @allure.step('Закрыть модальное окно заказа')
    def close_order_modal(self):
        close_button = self.find_element(
            OrderPageLocators.ORDER_MODAL_CLOSE_BUTTON,
            timeout=25
        )
        self.driver.execute_script("arguments[0].click();", close_button)
        self.wait_for_invisibility(OrderPageLocators.ORDER_MODAL_OVERLAY, timeout=15)
        self.wait_for_invisibility(OrderPageLocators.ORDER_MODAL, timeout=15)