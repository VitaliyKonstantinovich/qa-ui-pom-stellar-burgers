from selenium.webdriver.common.by import By


class LoginPageLocators:
    EMAIL_INPUT = (
        By.XPATH,
        "//label[contains(normalize-space(), 'Email')]/following-sibling::input"
    )
    PASSWORD_INPUT = (
        By.XPATH,
        "//label[contains(normalize-space(), 'Пароль')]/following-sibling::input"
    )
    LOGIN_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Войти']"
    )
    LOGIN_TITLE = (
        By.XPATH,
        "//h2[normalize-space()='Вход']"
    )