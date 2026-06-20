import allure

from pages.main_page import MainPage


class TestIngredientModal:
    @allure.title('Открытие окна с деталями ингредиента')
    def test_open_ingredient_details_modal(self, driver):
        main_page = MainPage(driver)

        main_page.open_first_ingredient_details()

        assert main_page.is_ingredient_details_modal_opened()

    @allure.title('Закрытие окна с деталями ингредиента по крестику')
    def test_close_ingredient_details_modal(self, driver):
        main_page = MainPage(driver)

        main_page.open_first_ingredient_details()
        assert main_page.is_ingredient_details_modal_opened()

        main_page.close_ingredient_details()

        assert main_page.is_ingredient_details_modal_closed()