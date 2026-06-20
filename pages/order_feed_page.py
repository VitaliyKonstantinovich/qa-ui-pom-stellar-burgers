import re
import time

import allure

from selenium.common.exceptions import TimeoutException

from locators.order_feed_page_locators import OrderFeedPageLocators
from pages.base_page import BasePage


class OrderFeedPage(BasePage):
    @allure.step('Проверить, что открыта лента заказов')
    def is_order_feed_opened(self):
        return self.is_visible(OrderFeedPageLocators.ORDER_FEED_TITLE)

    @allure.step('Получить значение счётчика заказов за всё время')
    def get_all_time_counter(self):
        return int(self.get_text(OrderFeedPageLocators.ALL_TIME_COUNTER).strip())

    @allure.step('Получить значение счётчика заказов за сегодня')
    def get_today_counter(self):
        return int(self.get_text(OrderFeedPageLocators.TODAY_COUNTER).strip())

    @allure.step('Получить список заказов в работе')
    def get_in_progress_orders(self):
        elements = self.find_elements(OrderFeedPageLocators.IN_PROGRESS_ORDERS)
        return [element.text.strip() for element in elements if element.text.strip()]

    @allure.step('Нормализовать номер заказа')
    def _normalize_order_number(self, value):
        digits = ''.join(re.findall(r'\d+', str(value)))
        return str(int(digits)) if digits else ''

    @allure.step('Проверить, что номер заказа есть в разделе В работе')
    def is_order_number_in_progress(self, order_number):
        normalized_target = self._normalize_order_number(order_number)
        orders = self.get_in_progress_orders()

        normalized_orders = [
            self._normalize_order_number(order)
            for order in orders
        ]

        return normalized_target in normalized_orders

    @allure.step('Дождаться увеличения счётчика')
    def _wait_until_counter_increases(self, counter_locator, old_value, timeout=60):
        end_time = time.time() + timeout
        last_refresh_time = 0

        while time.time() < end_time:
            try:
                current_value = int(self.get_text(counter_locator, timeout=5).strip())

                if current_value > old_value:
                    return current_value
            except Exception:
                pass

            if time.time() - last_refresh_time >= 10:
                self.driver.refresh()
                self.wait_for_visibility(
                    OrderFeedPageLocators.ORDER_FEED_TITLE,
                    timeout=10
                )
                last_refresh_time = time.time()

            time.sleep(2)

        raise TimeoutException(
            f'Counter did not increase from {old_value} during {timeout} seconds'
        )

    @allure.step('Дождаться изменения счётчика заказов за всё время')
    def wait_until_all_time_counter_changes(self, old_value, timeout=60):
        return self._wait_until_counter_increases(
            OrderFeedPageLocators.ALL_TIME_COUNTER,
            old_value,
            timeout
        )

    @allure.step('Дождаться изменения счётчика заказов за сегодня')
    def wait_until_today_counter_changes(self, old_value, timeout=60):
        return self._wait_until_counter_increases(
            OrderFeedPageLocators.TODAY_COUNTER,
            old_value,
            timeout
        )

    @allure.step('Дождаться появления номера заказа в разделе В работе')
    def wait_until_order_number_appears_in_progress(self, order_number, timeout=60):
        end_time = time.time() + timeout
        last_refresh_time = 0

        while time.time() < end_time:
            try:
                if self.is_order_number_in_progress(order_number):
                    return True
            except Exception:
                pass

            if time.time() - last_refresh_time >= 10:
                self.driver.refresh()
                self.wait_for_visibility(
                    OrderFeedPageLocators.ORDER_FEED_TITLE,
                    timeout=10
                )
                last_refresh_time = time.time()

            time.sleep(2)

        raise TimeoutException(
            f'Order number {order_number} did not appear in progress during {timeout} seconds'
        )