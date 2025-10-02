from .base_page import BasePage
from locators import MainPageLocators, NavigationLocators, CommonLocators
import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class MainPage(BasePage):
    
    @allure.step("Перейти в личный кабинет")
    def go_to_personal_account(self):
        self.click(NavigationLocators.PERSONAL_ACCOUNT_LINK)
    
    @allure.step("Перейти в ленту заказов")
    def go_to_order_feed(self):
        self.click(NavigationLocators.ORDER_FEED_LINK)
    
    @allure.step("Перейти в конструктор")
    def go_to_constructor(self):
        self.click(NavigationLocators.CONSTRUCTOR_LINK)
    
    @allure.step("Кликнуть на ингредиент")
    def click_ingredient(self, index=0):
        ingredients = self.find_elements(MainPageLocators.INGREDIENT_ITEM)
        if ingredients and index < len(ingredients):
            ingredients[index].click()
    
    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        self.click(CommonLocators.MODAL_CLOSE_BUTTON)
    
    def is_modal_visible(self):
        return self.is_element_visible(CommonLocators.MODAL)
    
    def get_modal_title(self):
        if self.is_modal_visible():
            return self.get_text(CommonLocators.MODAL_TITLE)
        return ""
    
    @allure.step("Нажать кнопку оформления заказа")
    def click_order_button(self):
        self.wait_for_element_clickable(MainPageLocators.ORDER_BUTTON).click()
    
    def get_ingredient_counter(self, index=0):
        ingredients = self.find_elements(MainPageLocators.INGREDIENT_ITEM)
        if ingredients and index < len(ingredients):
            try:
                counter_elements = ingredients[index].find_elements(*MainPageLocators.INGREDIENT_COUNTER)
                if counter_elements:
                    counter_text = counter_elements[0].text
                    return int(counter_text) if counter_text.isdigit() else 0
            except:
                return 0
        return 0
    
    @allure.step("Перетащить ингредиент в конструктор")
    def drag_ingredient_to_constructor(self, ingredient_index=0):
        ingredients = self.find_elements(MainPageLocators.INGREDIENT_ITEM)
        constructor = self.find_element(MainPageLocators.BURGER_CONSTRUCTOR)
        
        if ingredients and ingredient_index < len(ingredients):
            action = ActionChains(self.driver)
            action.drag_and_drop(ingredients[ingredient_index], constructor).perform()
    
    def is_order_created_modal_visible(self):
        return self.is_element_visible(CommonLocators.MODAL)
    
    def is_main_page_loaded(self):
        return self.is_element_visible(MainPageLocators.CONSTRUCTOR_TITLE)
    
    def is_order_feed_page_loaded(self):
        return "/feed" in self.get_current_url()
    
    def wait_for_modal_to_close(self):
        self.wait_for_element_invisible(CommonLocators.MODAL)

    @allure.step("Ожидание закрытия модального окна")
    def wait_for_modal_to_close(self, timeout=5):
        self.wait_for_element_invisible(CommonLocators.MODAL, timeout)
    
    @allure.step("Ожидание обновления счетчика")
    def wait_for_counter_update(self, ingredient_index, initial_counter, timeout=5):
        def counter_updated(driver):
            current_counter = self.get_ingredient_counter(ingredient_index)
            return current_counter > initial_counter
        
        WebDriverWait(self.driver, timeout).until(counter_updated)
    
    @allure.step("Ожидание загрузки страницы")
    def wait_for_page_load(self, timeout=5):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
    
    def is_order_feed_page_loaded(self):
        return "/feed" in self.get_current_url()