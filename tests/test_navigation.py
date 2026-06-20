import allure

from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


class TestNavigation:
    @allure.title('Переход по клику на раздел Лента заказов')
    def test_open_order_feed_page(self, driver):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        main_page.click_order_feed_button()

        assert order_feed_page.is_order_feed_opened()

    @allure.title('Переход по клику на Конструктор')
    def test_open_constructor_page(self, driver):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        main_page.click_order_feed_button()
        assert order_feed_page.is_order_feed_opened()

        main_page.click_constructor_button()

        assert main_page.is_main_page_opened()