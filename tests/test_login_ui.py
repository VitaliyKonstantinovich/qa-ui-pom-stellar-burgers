import allure

from helpers.user_api import create_user, delete_user
from pages.login_page import LoginPage
from pages.main_page import MainPage


class TestLoginUI:
    @allure.title('Авторизация пользователя через UI')
    def test_login_user_via_ui(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)

        user_payload, create_response = create_user()
        create_body = create_response.json()
        access_token = create_body.get('accessToken')

        try:
            assert create_response.status_code == 200
            assert create_body['success'] is True

            main_page.click_login_button()
            assert login_page.is_login_page_opened()

            login_page.login(user_payload['email'], user_payload['password'])

            assert main_page.is_main_page_opened()
        finally:
            if access_token:
                delete_user(access_token)