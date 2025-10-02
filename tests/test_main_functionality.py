import pytest
import allure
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
        
        assert main_page.is_order_feed_page_loaded()
    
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
        
        main_page.wait_for_modal_to_close()
        
        assert not main_page.is_modal_visible()
    
    @allure.title("Увеличение счетчика ингредиента при добавлении")
    def test_ingredient_counter_increase(self, logged_in_user):
        driver, user_data = logged_in_user
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE)
        
        initial_counter = main_page.get_ingredient_counter(5)
        main_page.drag_ingredient_to_constructor(5)
        
        main_page.wait_for_counter_update(5, initial_counter)
        
        new_counter = main_page.get_ingredient_counter(5)
        assert new_counter > initial_counter
    
    @allure.title("Оформление заказа авторизованным пользователем")
    def test_order_creation_by_logged_in_user(self, logged_in_user, created_order):
        driver, user_data = logged_in_user
        
        order_number = str(created_order)
        
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE)
        
        main_page.wait_for_content_loaded()
        
        main_page.go_to_personal_account()
        
        main_page.wait_for_content_loaded()
        
        profile_page = ProfilePage(driver)
        profile_page.go_to_order_history()
        
        profile_page.wait_for_order_history_load()
        
        profile_page.wait_for_orders_to_appear()
        
        current_url = profile_page.get_current_url()
        assert "/account/order-history" in current_url, "Не удалось перейти в историю заказов"
        
        visible_text = profile_page.get_visible_text()
        assert "история заказов" in visible_text.lower(), "Страница истории заказов не загрузилась"
        assert "загрузка..." not in visible_text.lower(), "Страница все еще загружается"
        
        page_source = profile_page.get_page_source()
        assert order_number in page_source, f"Заказ {order_number} не найден в истории заказов"