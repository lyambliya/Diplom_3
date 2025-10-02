from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
import allure

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    @allure.step("Открыть страницу {url}")
    def open(self, url):
        self.driver.get(url)
    
    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
    
    def find_elements(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )
    
    @allure.step("Кликнуть на элемент")
    def click(self, locator):
        element = self.find_element(locator)
        try:
            element.click()
        except StaleElementReferenceException:
            element = self.find_element(locator)
            element.click()
    
    @allure.step("Ввести текст в поле")
    def send_keys(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator):
        return self.find_element(locator).text
    
    def is_element_visible(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
    
    def get_current_url(self):
        return self.driver.current_url
    
    @allure.step("Обновить страницу")
    def refresh(self):
        self.driver.refresh()
    
    def wait_for_element_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
    
    def wait_for_element_invisible(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )
    
    def get_page_source(self):
        return self.driver.page_source
    
    def wait_for_page_load(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
    
    @allure.step("Получить видимый текст страницы")
    def get_visible_text(self):
        return self.driver.find_element("tag name", "body").text
    
    @allure.step("Ожидание загрузки контента")
    def wait_for_content_loaded(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script(
                "return document.readyState === 'complete' && "
                "document.getElementById('root') && "
                "document.getElementById('root').children.length > 0"
            )
        )