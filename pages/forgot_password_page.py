from .base_page import BasePage
from locators import ForgotPasswordLocators
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class ForgotPasswordPage(BasePage):
    
    @allure.step("Ввести email для восстановления")
    def enter_email_for_restore(self, email):
        self.send_keys(ForgotPasswordLocators.EMAIL_INPUT, email)
    
    @allure.step("Нажать кнопку восстановления")
    def click_restore_button(self):
        self.click(ForgotPasswordLocators.RESTORE_BUTTON)
    
    @allure.step("Ожидание ответа на восстановление")
    def wait_for_restore_response(self, timeout=5):
        def response_received(driver):
            current_url = driver.current_url
            page_source = driver.page_source.lower()
            return ("reset-password" in current_url or 
                    "проверьте" in page_source or 
                    "email" in page_source or
                    "код" in page_source)
        
        WebDriverWait(self.driver, timeout).until(response_received)
    
    @allure.step("Ожидание страницы сброса пароля")
    def wait_for_reset_password_page(self, timeout=5):
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains("reset-password")
        )
    
    @allure.step("Переключить видимость пароля")
    def toggle_password_visibility(self):
        visibility_locator = (By.XPATH, "//div[contains(@class, 'input__icon-action')]")
        self.click(visibility_locator)
    
    @allure.step("Получить тип поля пароля")
    def get_password_field_type(self):
        password_field_locator = (By.XPATH, "//input[@type='password']")
        try:
            element = WebDriverWait(self.driver, 3).until(
                EC.presence_of_element_located(password_field_locator)
            )
            return element.get_attribute("type")
        except:
            return "password"
    
    @allure.step("Проверить кликабельность переключателя видимости")
    def is_visibility_toggle_clickable(self):
        visibility_locator = (By.XPATH, "//div[contains(@class, 'input__icon-action')]")
        try:
            element = WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable(visibility_locator)
            )
            return True
        except:
            return False
    
    @allure.step("Короткая задержка")
    def wait_short_delay(self):
        WebDriverWait(self.driver, 1).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
    
    def is_forgot_password_page_loaded(self):
        return "forgot-password" in self.get_current_url()