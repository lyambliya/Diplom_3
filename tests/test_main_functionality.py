import pytest
import allure
import time
from pages.main_page import MainPage
from pages.profile_page import ProfilePage
from urls import MAIN_PAGE, ORDER_HISTORY_PAGE
from locators import CommonLocators, MainPageLocators

@allure.feature("Основной функционал")
class TestMainFunctionality:
    
    @allure.title("Переход в конструктор")
    def test_navigate_to_constructor(self, logged_in_user):
        driver, user_data = logged_in_user
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE)
        main_page.go_to_constructor()
        
        assert main_page.is_main_page_loaded()
    
    @allure.title("Переход в ленту заказов")
    def test_navigate_to_order_feed(self, logged_in_user):
        driver, user_data = logged_in_user
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE)
        main_page.go_to_order_feed()
        
        assert "/feed" in driver.current_url
    
    @allure.title("Открытие модального окна с деталями ингредиента")
    def test_ingredient_modal_opening(self, logged_in_user):
        driver, user_data = logged_in_user
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE)
        main_page.click_ingredient(0)
        
        assert main_page.is_modal_visible()
    
    @allure.title("Закрытие модального окна")
    def test_modal_closing(self, logged_in_user):
        driver, user_data = logged_in_user
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE)
        main_page.click_ingredient(0)
        
        assert main_page.is_modal_visible()
        main_page.close_modal()
        
        time.sleep(1)
        
        assert not main_page.is_modal_visible()
    
    @allure.title("Увеличение счетчика ингредиента при добавлении")
    def test_ingredient_counter_increase(self, logged_in_user):
        driver, user_data = logged_in_user
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE)
        
        initial_counter = main_page.get_ingredient_counter(5)
        main_page.drag_ingredient_to_constructor(5)
        
        time.sleep(1)
        
        new_counter = main_page.get_ingredient_counter(5)
        assert new_counter > initial_counter
    
    @allure.title("Оформление заказа авторизованным пользователем")
    def test_order_creation_by_logged_in_user(self, logged_in_user):
        driver, user_data = logged_in_user
        
        api_client = user_data["api_client"]
        response = api_client.create_order(["61c0c5a71d1f82001bdaaa6d", "61c0c5a71d1f82001bdaaa6f"])
        
        assert response.status_code == 200, f"Не удалось создать заказ: {response.text}"
        
        order_data = response.json()
        assert order_data['success'] == True, "Заказ не был создан успешно"
        
        order_number = str(order_data['order']['number'])
        
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE)
        
        main_page.go_to_personal_account()
        time.sleep(2)
        
        profile_page = ProfilePage(driver)
        profile_page.go_to_order_history()
        time.sleep(3)
        
        current_url = driver.current_url
        assert "/account/order-history" in current_url, "Не удалось перейти в историю заказов"
        
        page_source = driver.page_source
        assert order_number in page_source, f"Заказ {order_number} не найден в истории заказов"