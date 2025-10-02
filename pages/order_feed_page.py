from .base_page import BasePage
from locators import OrderFeedLocators, CommonLocators
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class OrderFeedPage(BasePage):
    
    @allure.step("Кликнуть на заказ")
    def click_order(self, index=0):
        orders = self.find_elements(OrderFeedLocators.ORDER_ITEM)
        if orders and index < len(orders):
            orders[index].click()
    
    def get_order_number(self, index=0):
        orders = self.find_elements(OrderFeedLocators.ORDER_ITEM)
        if orders and index < len(orders):
            try:
                number_element = orders[index].find_element(*OrderFeedLocators.ORDER_NUMBER)
                return number_element.text
            except:
                return None
        return None
    
    def get_all_order_numbers(self):
        orders = self.find_elements(OrderFeedLocators.ORDER_ITEM)
        order_numbers = []
        for order in orders:
            try:
                number_element = order.find_element(*OrderFeedLocators.ORDER_NUMBER)
                order_numbers.append(number_element.text.replace('#', ''))
            except:
                continue
        return order_numbers
    
    def get_total_orders_count(self):
        try:
            text = self.get_text(OrderFeedLocators.ORDERS_COUNT_TOTAL)
            return int(text.replace(' ', ''))
        except:
            return 0
    
    def get_today_orders_count(self):
        try:
            text = self.get_text(OrderFeedLocators.ORDERS_COUNT_TODAY)
            return int(text.replace(' ', ''))
        except:
            return 0
    
    def get_orders_in_progress(self):
        try:
            elements = self.find_elements(OrderFeedLocators.ORDERS_IN_PROGRESS)
            return [elem.text for elem in elements]
        except:
            return []
    
    def is_modal_visible(self):
        return self.is_element_visible(CommonLocators.MODAL)
    
    @allure.step("Ожидание появления модального окна")
    def wait_for_modal_appearance(self, timeout=3):
        """Ждем появления модального окна в течение указанного времени"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(CommonLocators.MODAL)
            )
        except:
            pass