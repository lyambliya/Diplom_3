from selenium.webdriver.common.by import By

class CommonLocators:
    MODAL = (By.CSS_SELECTOR, "[class*='Modal_modal']")
    MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR, "[class*='Modal_modal__close']")
    MODAL_TITLE = (By.CSS_SELECTOR, "[class*='Modal_modal__title']")

class NavigationLocators:
    CONSTRUCTOR_LINK = (By.LINK_TEXT, "Конструктор")
    ORDER_FEED_LINK = (By.LINK_TEXT, "Лента Заказов")
    PERSONAL_ACCOUNT_LINK = (By.LINK_TEXT, "Личный Кабинет")

class LoginLocators:
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='name']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Восстановить пароль")

class ForgotPasswordLocators:
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='name']")
    RESTORE_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    PASSWORD_VISIBILITY_TOGGLE = (By.CSS_SELECTOR, ".input__icon")
    ACTIVE_INPUT_FIELD = (By.CSS_SELECTOR, ".input_status_active")

class MainPageLocators:
    INGREDIENT_ITEM = (By.CSS_SELECTOR, "[class*='BurgerIngredient_ingredient']")
    INGREDIENT_COUNTER = (By.CSS_SELECTOR, "[class*='counter_counter__num']")
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")
    BURGER_CONSTRUCTOR = (By.CSS_SELECTOR, "[class*='BurgerConstructor_basket']")
    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")

class ProfileLocators:
    ORDER_HISTORY_LINK = (By.LINK_TEXT, "История заказов")
    PROFILE_SECTION = (By.CSS_SELECTOR, "[class*='Profile_profile']")

class OrderFeedLocators:
    ORDER_ITEM = (By.CSS_SELECTOR, "[class*='OrderHistory_listItem']")
    ORDER_NUMBER = (By.CSS_SELECTOR, "[class*='text_type_digits-default']")
    ORDERS_COUNT_TOTAL = (By.XPATH, "//p[text()='Выполнено за все время']/following-sibling::p")
    ORDERS_COUNT_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня']/following-sibling::p")
    ORDERS_IN_PROGRESS = (By.CSS_SELECTOR, "[class*='OrderFeed_orderListReady'] li")