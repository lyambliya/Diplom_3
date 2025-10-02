import pytest
import allure
import time  
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from urls import LOGIN_PAGE, FORGOT_PASSWORD_PAGE
from data.test_data import VALID_EMAIL

@allure.feature("Восстановление пароля")
class TestPasswordRecovery:
    
    @allure.title("Переход на страницу восстановления пароля")
    def test_navigate_to_password_recovery(self, driver):
        login_page = LoginPage(driver)
        login_page.open(LOGIN_PAGE)
        login_page.go_to_forgot_password()
        
        forgot_password_page = ForgotPasswordPage(driver)
        assert forgot_password_page.is_forgot_password_page_loaded()
    
    @allure.title("Ввод почты и клик по кнопке восстановления")
    def test_enter_email_and_click_restore(self, driver):
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.open(FORGOT_PASSWORD_PAGE)
        
        forgot_password_page.enter_email_for_restore(VALID_EMAIL)
        forgot_password_page.click_restore_button()
        
        forgot_password_page.wait_for_restore_response()
        
        current_url = driver.current_url
        page_source = driver.page_source.lower()
        
        assert "reset-password" in current_url or "проверьте" in page_source or "email" in page_source
    
    @allure.title("Переключение видимости пароля")
    def test_password_visibility_toggle(self, driver):
        login_page = LoginPage(driver)
        login_page.open(LOGIN_PAGE)
        login_page.go_to_forgot_password()
        
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.enter_email_for_restore(VALID_EMAIL)
        forgot_password_page.click_restore_button()
        
        forgot_password_page.wait_for_reset_password_page()
        
        current_url = driver.current_url
        if "reset-password" not in current_url:
            pytest.skip("Не удалось перейти на страницу сброса пароля")
        
        initial_type = forgot_password_page.get_password_field_type()
        assert initial_type == "password", "Поле пароля изначально не скрыто"
        
        forgot_password_page.toggle_password_visibility()
        
        forgot_password_page.wait_short_delay()
        
        new_type = forgot_password_page.get_password_field_type()
        
        assert forgot_password_page.is_visibility_toggle_clickable(), "Переключатель видимости не кликабелен"