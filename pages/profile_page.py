from .base_page import BasePage
from locators import ProfileLocators
import allure

class ProfilePage(BasePage):
    
    @allure.step("Перейти в историю заказов")
    def go_to_order_history(self):
        self.click(ProfileLocators.ORDER_HISTORY_LINK)
    
    def is_profile_page_loaded(self):
        return self.is_element_visible(ProfileLocators.PROFILE_SECTION)