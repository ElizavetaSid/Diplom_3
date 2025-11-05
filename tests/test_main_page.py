import allure
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from locators.main_page_locators import MainPageLocators
from pages.main_page import MainPage

class TestMainPage:

    @allure.title("Проверка перехода по клику на «Конструктор»")
    def test_constructor_navigation(self, driver):
        main_page = MainPage(driver)

        with allure.step('Открытие страницы входа'):
            main_page.navigate_to_account_page()

        with allure.step('Нажатие на "Конструктор"'):
            constructor_tab = driver.find_element(*MainPageLocators.CONSTRUCTOR_TAB)
            driver.execute_script("arguments[0].click();", constructor_tab)

        with allure.step('Проверка отображения раздела "Собери бургер"'):
            assert main_page.check_construction_section_displayed(), 'Раздел "Собери бургер" не отображается!'


    @allure.title("Проверка перехода по клику на раздел «Лента заказов»")
    def test_order_feed_navigation(self, driver):
        main_page = MainPage(driver)

        with allure.step('Открытие страницы входа'):
            main_page.navigate_to_account_page()

        with allure.step('Нажатие на "Ленту заказов"'):
            orderfeed_tab = driver.find_element(*MainPageLocators.ORDER_FEED_TAB)
            driver.execute_script("arguments[0].click();", orderfeed_tab)

        with allure.step('Проверка отображения раздела "Лента заказов"'):
            assert main_page.check_order_feed_section_displayed(), 'Раздел "Лента заказов" не отображается'


    @allure.title("Тест открытия попапа с деталями ингредиента")
    def test_ingredient_details_popup(self, driver):
        main_page = MainPage(driver)

        with allure.step('Открытие главной страницы'):
            main_page.navigate_to_main_page()

        with allure.step('Нажатие на ингредиент "Краторная булка N-200i"'):
            ingredient_bun = driver.find_element(*MainPageLocators.BUN_ITEM)
            driver.execute_script("argumets[0].click();", ingredient_bun)

        with allure.step('Проверка отображения попапа с деталями'):
            assert main_page.check_ingredient_details_displayed(), 'Попап с деталями ингредиента не отображается'


    @allure.title("Тест закрытия попапа с деталями ингредиента")
    def test_ingredient_details_popup_close(self, driver):
        main_page = MainPage(driver)

        with allure.step('Открытие главной страницы'):
            main_page.navigate_to_main_page()

        with allure.step('Нажатие на ингредиент "Краторная булка N-200i"'):
            main_page.click_ingredient_item()

        with allure.step('Нажатие на крестик в попапе'):
            main_page.click_close_popup_button()

        with allure.step('Проверка закрытия попапа'):
            assert main_page.check_ingredient_details_closed(), 'Попап с деталями ингредиента не закрылся'


    @allure.title("Тест увеличения счетчика ингредиента при добавлении")
    def test_ingredient_counter_increase(self, driver):
        main_page = MainPage(driver)

        with allure.step('Открытие главной страницы'):
            main_page.navigate_to_main_page()

        with allure.step('Получение счетчика соусов до добавления'):
            count_before = main_page.get_ingredient_counter_value()

        with allure.step('Добавление соуса в конструктор'):
            main_page.add_sauce_to_constructor()

        with allure.step('Получение счетчика соусов после добавления'):
            count_after = main_page.get_ingredient_counter_value()

        with allure.step('Проверка увеличения счетчика'):
            assert count_after > count_before, 'Счетчик ингредиента не увеличился после добавления'