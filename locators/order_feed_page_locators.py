from selenium.webdriver.common.by import By


class OrderFeedPageLocators:
    ORDER_FEED_TITLE = (
        By.XPATH,
        "//h1[contains(normalize-space(), 'Лента заказов')]"
    )

    ALL_TIME_COUNTER = (
        By.XPATH,
        "//p[contains(text(), 'Выполнено за все время:')]/following-sibling::p"
    )

    TODAY_COUNTER = (
        By.XPATH,
        "//p[contains(text(), 'Выполнено за сегодня:')]/following-sibling::p"
    )

    IN_PROGRESS_ORDERS = (
        By.XPATH,
        "//p[contains(normalize-space(), 'В работе')]/following-sibling::ul[1]//li"
    )