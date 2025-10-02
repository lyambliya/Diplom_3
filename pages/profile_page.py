from .base_page import BasePage
from locators import ProfileLocators
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProfilePage(BasePage):
    
    @allure.step("Перейти в историю заказов")
    def go_to_order_history(self):
        self.click(ProfileLocators.ORDER_HISTORY_LINK)
    
    @allure.step("Ожидание загрузки истории заказов")
    def wait_for_order_history_load(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains("/account/order-history")
        )
    
    @allure.step("Проверить что находимся на странице истории заказов")
    def is_on_order_history_page(self):
        return "/account/order-history" in self.get_current_url()
    
    @allure.step("Проверить наличие номера заказа на странице")
    def is_order_number_present(self, order_number):
        return order_number in self.get_page_source()
    
    @allure.step("Ожидание загрузки страницы профиля")
    def wait_for_profile_page_load(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains("/account/profile")
        )
    
    def is_profile_page_loaded(self):
        return self.is_element_visible(ProfileLocators.PROFILE_SECTION, timeout=5)
    
    @allure.step("Ожидание появления заказов в истории")
    def wait_for_orders_to_appear(self, timeout=10):
        def orders_loaded(driver):
            visible_text = self.get_visible_text()
            return ("история заказов" in visible_text.lower() and 
                    "загрузка..." not in visible_text.lower())
        
        WebDriverWait(self.driver, timeout).until(orders_loaded)