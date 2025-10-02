import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import random
import requests
from urls import BASE_URL
from helpers.api_client import ApiClient

API_BASE = f"{BASE_URL}/api"

@pytest.fixture
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    driver = webdriver.Chrome(options=chrome_options)
    yield driver
    driver.quit()

@pytest.fixture
def registered_user():
    unique_id = random.randint(10000, 99999)
    user_data = {
        "email": f"test_{unique_id}@example.com",
        "password": "Password123",
        "name": f"Test User {unique_id}"
    }
    
    register_response = requests.post(f"{API_BASE}/auth/register", json=user_data)
    
    if register_response.status_code != 200:
        pytest.fail("Регистрация не удалась")
    
    register_json = register_response.json()
    if not register_json.get("success"):
        pytest.fail("Регистрация не успешна")
    
    access_token = register_json.get("accessToken")
    user_data["access_token"] = access_token
    user_data["api_client"] = ApiClient(access_token)
    
    yield user_data
    
    if access_token:
        requests.delete(f"{API_BASE}/auth/user", 
                       headers={"Authorization": access_token})

@pytest.fixture
def logged_in_user(driver, registered_user):
    from urls import MAIN_PAGE
    
    access_token = registered_user["access_token"]
    driver.get(MAIN_PAGE)
    
    driver.execute_script("localStorage.clear();")
    driver.execute_script(f"localStorage.setItem('accessToken', '{access_token}');")
    driver.refresh()
    
    yield driver, registered_user

@pytest.fixture
def created_order(registered_user):
    api_client = registered_user["api_client"]
    response = api_client.create_order(["61c0c5a71d1f82001bdaaa6d", "61c0c5a71d1f82001bdaaa6f"])
    
    if response.status_code == 200:
        order_data = response.json()
        return order_data['order']['number']
    else:
        pytest.fail("Не удалось создать заказ для теста")