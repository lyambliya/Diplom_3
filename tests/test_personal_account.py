import pytest
import allure
from pages.main_page import MainPage
from pages.profile_page import ProfilePage
from urls import MAIN_PAGE

@allure.feature("Личный кабинет")
class TestPersonalAccount:
    
    @allure.title("Переход по клику на Личный кабинет")
    def test_navigate_to_personal_account(self, logged_in_user):
        driver, user_data = logged_in_user
        
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE)
        main_page.go_to_personal_account()
        
        current_url = driver.current_url
        assert "/account" in current_url
    
    @allure.title("Переход в раздел История заказов")
    def test_navigate_to_order_history(self, logged_in_user):
        driver, user_data = logged_in_user
        
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE)
        main_page.go_to_personal_account()
        
        assert "/account" in driver.current_url, "Не находимся в личном кабинете"
        
        profile_page = ProfilePage(driver)
        profile_page.go_to_order_history()
        
        assert "/account/order-history" in driver.current_url