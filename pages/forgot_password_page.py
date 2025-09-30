from .base_page import BasePage
from locators import ForgotPasswordLocators
import allure

class ForgotPasswordPage(BasePage):
    
    @allure.step("Ввести email для восстановления")
    def enter_email_for_restore(self, email):
        self.send_keys(ForgotPasswordLocators.EMAIL_INPUT, email)
    
    @allure.step("Нажать кнопку восстановления")
    def click_restore_button(self):
        self.click(ForgotPasswordLocators.RESTORE_BUTTON)
    
    @allure.step("Переключить видимость пароля")
    def toggle_password_visibility(self):
        if self.is_element_visible(ForgotPasswordLocators.PASSWORD_VISIBILITY_TOGGLE, timeout=2):
            self.click(ForgotPasswordLocators.PASSWORD_VISIBILITY_TOGGLE)
    
    def is_password_field_active(self):
        return self.is_element_visible(ForgotPasswordLocators.ACTIVE_INPUT_FIELD)
    
    def is_forgot_password_page_loaded(self):
        return "forgot-password" in self.get_current_url()