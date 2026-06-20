from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_BUTTON = (
        By.XPATH,
        "//p[normalize-space()='Конструктор']/ancestor::*[self::a or self::div][1]"
    )

    ORDER_FEED_BUTTON = (
        By.XPATH,
        "//p[contains(normalize-space(), 'Лента')]/ancestor::*[self::a or self::div][1]"
    )

    LOGIN_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Войти в аккаунт']"
    )

    FIRST_INGREDIENT = (
        By.XPATH,
        "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]"
    )

    INGREDIENT_DETAILS_MODAL_TITLE = (
        By.XPATH,
        "//h2[contains(normalize-space(), 'Детали ингредиента')]"
    )

    MODAL_CLOSE_BUTTON = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]//button"
    )

    CONSTRUCTOR_DROP_AREA = (
        By.XPATH,
        "//ul[contains(@class, 'BurgerConstructor_basket__list') or contains(@class, 'basket__list')]"
    )