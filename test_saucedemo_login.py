import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_input = (By.ID, "user-name")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "login-button")
        self.error_message = (By.CSS_SELECTOR, "[data-test='error']")

    def enter_username(self, username):
        self.driver.find_element(*self.username_input).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(*self.password_input).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.login_button).click()

    def get_error_message(self):
        return self.driver.find_element(*self.error_message).text

    def is_error_visible(self):
        try:
            WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located(self.error_message))
            return True
        except:
            return False


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.inventory_container = (By.ID, "inventory_container")

    def is_loaded(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.inventory_container)
            )
            return True
        except:
            return False


@allure.title("Успешный логин (standard_user / secret_sauce)")
def test_successful_login(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    with allure.step("Ввод корректных учетных данных"):
        login_page.enter_username("standard_user")
        login_page.enter_password("secret_sauce")
        login_page.click_login()

    with allure.step("Проверка URL и загрузки страницы товаров"):
        assert driver.current_url == "https://www.saucedemo.com/inventory.html"
        assert inventory_page.is_loaded(), "Страница инвентаря не загрузилась"


@allure.title("Логин с неверным паролем")
def test_invalid_password(driver):
    login_page = LoginPage(driver)

    with allure.step("Ввод правильного логина и неправильного пароля"):
        login_page.enter_username("standard_user")
        login_page.enter_password("wrong_password")
        login_page.click_login()

    with allure.step("Проверка отображения ошибки"):
        assert login_page.is_error_visible()
        error_text = login_page.get_error_message()
        assert "Username and password do not match" in error_text


@allure.title("Логин заблокированного пользователя (locked_out_user)")
def test_locked_out_user(driver):
    login_page = LoginPage(driver)

    with allure.step("Вход под заблокированным пользователем"):
        login_page.enter_username("locked_out_user")
        login_page.enter_password("secret_sauce")
        login_page.click_login()

    with allure.step("Проверка сообщения об ошибке"):
        assert login_page.is_error_visible()
        error_text = login_page.get_error_message()
        assert "Sorry, this user has been locked out." in error_text


@allure.title("Логин с пустыми полями")
def test_empty_fields(driver):
    login_page = LoginPage(driver)

    with allure.step("Нажатие кнопки Login без ввода данных"):
        login_page.click_login()

    with allure.step("Проверка сообщения об ошибке"):
        assert login_page.is_error_visible()
        error_text = login_page.get_error_message()
        assert "Username is required" in error_text


@allure.title("Логин пользователем performance_glitch_user (с задержкой)")
def test_performance_glitch_user(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    with allure.step("Вход под пользователем с задержкой"):
        login_page.enter_username("performance_glitch_user")
        login_page.enter_password("secret_sauce")
        login_page.click_login()

    with allure.step("Проверка перехода на страницу инвентаря"):
        assert driver.current_url == "https://www.saucedemo.com/inventory.html"
        assert inventory_page.is_loaded(), "Страница не загрузилась даже с задержкой"