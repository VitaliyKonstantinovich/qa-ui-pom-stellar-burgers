import allure

from pages.main_page import MainPage


class TestIngredientCounter:
    @allure.title('Счётчик ингредиента увеличивается при добавлении в заказ')
    def test_ingredient_counter_increases_after_add_to_order(self, driver):
        main_page = MainPage(driver)

        before_counter = main_page.get_first_ingredient_counter_value()

        main_page.add_first_ingredient_to_order()
        main_page.wait_until_first_ingredient_counter_changes(before_counter)

        after_counter = main_page.get_first_ingredient_counter_value()

        assert after_counter > before_counter