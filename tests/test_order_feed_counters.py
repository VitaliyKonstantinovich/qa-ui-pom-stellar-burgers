import allure

from helpers.user_api import create_user, delete_user
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from pages.order_page import OrderPage


class TestOrderFeedCounters:
    @allure.title('Счётчик Выполнено за всё время увеличивается после оформления заказа')
    def test_all_time_counter_increases_after_create_order(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        order_feed_page = OrderFeedPage(driver)
        order_page = OrderPage(driver)

        user_payload, create_response = create_user()
        create_body = create_response.json()
        access_token = create_body.get('accessToken')

        try:
            assert create_response.status_code == 200
            assert create_body['success'] is True

            main_page.click_order_feed_button()
            old_all_time_counter = order_feed_page.get_all_time_counter()

            main_page.click_constructor_button()
            main_page.click_login_button()
            assert login_page.is_login_page_opened()

            login_page.login(user_payload['email'], user_payload['password'])
            assert main_page.is_main_page_opened()

            main_page.add_first_ingredient_to_order()
            order_page.click_make_order_button()
            assert order_page.is_order_modal_opened()

            order_page.get_order_number()
            order_page.close_order_modal()

            main_page.click_order_feed_button()
            assert order_feed_page.is_order_feed_opened()

            order_feed_page.wait_until_all_time_counter_changes(old_all_time_counter)
            new_all_time_counter = order_feed_page.get_all_time_counter()

            assert new_all_time_counter > old_all_time_counter
        finally:
            if access_token:
                delete_user(access_token)

    @allure.title('Счётчик Выполнено за сегодня увеличивается после оформления заказа')
    def test_today_counter_increases_after_create_order(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        order_feed_page = OrderFeedPage(driver)
        order_page = OrderPage(driver)

        user_payload, create_response = create_user()
        create_body = create_response.json()
        access_token = create_body.get('accessToken')

        try:
            assert create_response.status_code == 200
            assert create_body['success'] is True

            main_page.click_order_feed_button()
            old_today_counter = order_feed_page.get_today_counter()

            main_page.click_constructor_button()
            main_page.click_login_button()
            assert login_page.is_login_page_opened()

            login_page.login(user_payload['email'], user_payload['password'])
            assert main_page.is_main_page_opened()

            main_page.add_first_ingredient_to_order()
            order_page.click_make_order_button()
            assert order_page.is_order_modal_opened()

            order_page.get_order_number()
            order_page.close_order_modal()

            main_page.click_order_feed_button()
            assert order_feed_page.is_order_feed_opened()

            order_feed_page.wait_until_today_counter_changes(old_today_counter)
            new_today_counter = order_feed_page.get_today_counter()

            assert new_today_counter > old_today_counter
        finally:
            if access_token:
                delete_user(access_token)