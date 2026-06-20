import allure

from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step('Проверить, что открыта страница входа')
    def is_login_page_opened(self):
        return self.is_visible(LoginPageLocators.LOGIN_TITLE)

    @allure.step('Заполнить поле Email')
    def fill_email(self, email):
        self.find_element(LoginPageLocators.EMAIL_INPUT).send_keys(email)

    @allure.step('Заполнить поле Пароль')
    def fill_password(self, password):
        self.find_element(LoginPageLocators.PASSWORD_INPUT).send_keys(password)

    @allure.step('Нажать кнопку входа')
    def click_login_button(self):
        self.click(LoginPageLocators.LOGIN_BUTTON)

    @allure.step('Авторизоваться пользователем')
    def login(self, email, password):
        self.fill_email(email)
        self.fill_password(password)
        self.click_login_button()