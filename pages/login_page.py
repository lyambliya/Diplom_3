from .base_page import BasePage
from locators import LoginLocators
import allure

class LoginPage(BasePage):
    
    @allure.step("Войти с email и паролем")
    def login(self, email, password):
        self.send_keys(LoginLocators.EMAIL_INPUT, email)
        self.send_keys(LoginLocators.PASSWORD_INPUT, password)
        self.click(LoginLocators.LOGIN_BUTTON)
    
    @allure.step("Перейти к восстановлению пароля")
    def go_to_forgot_password(self):
        self.click(LoginLocators.FORGOT_PASSWORD_LINK)