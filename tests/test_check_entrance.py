from selenium.webdriver.support import expected_conditions as ES
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
from curl import *
from data import Credentials, timeout

class TestEneterByEnterButtonOnMainPage:
    def test_check_entrance_by_enter_button_on_main_page(seif, start_from_main_page):
        driver = start_from_main_page

        # Нажимаем кнопку "Войти в аккаунт"
        driver.find_element(*Locators.entrance_on_the_main).click()

        # Ищем поля и проходим авторизацию
        driver.find_element(*Locators.field_email).send_keys(Credentials.email)
        driver.find_element(*Locators.field_password).send_keys(Credentials.password)
        driver.find_element(*Locators.button_entrance).click()   

        # Ждем перехода на главную страницу
        WebDriverWait(driver, timeout).until(ES.url_to_be(base_url))

        # Проверяем, что мы на основной странице сайта
        assert driver.current_url == base_url

class TestCheckEntranceFromRecoveryForm:
    def test_login_from_password_recovery_form(self, start_from_recovery_page):
        driver = start_from_recovery_page

        # Дожидаемся загрузки страницы восстановления пароля
        WebDriverWait(driver, timeout).until(ES.url_to_be(recovery_password_url))

        # Нажимаем на маленькую кнопку "Войти"
        driver.find_element(*Locators.inscription_entrance).click()

        # Ждем загрузку страницы авторизации
        WebDriverWait(driver, timeout).until(ES.url_to_be(login_url))

        # Ищем поля и проходим авторизацию
        driver.find_element(*Locators.field_email).send_keys(Credentials.email)
        driver.find_element(*Locators.field_password).send_keys(Credentials.password)
        driver.find_element(*Locators.button_entrance).click() 

        # Ждем перехода на главную страницу
        WebDriverWait(driver, timeout).until(ES.url_to_be(base_url))

        # Проверяем что мы на основной странице сайта
        assert driver.current_url == base_url

class TestCheckEntranceFromRegisterPage:
    def test_enter_from_register_page(self, start_from_register_page):
        driver = start_from_register_page

        # Нажимаем кнопку "Войти"
        driver.find_element(*Locators.inscription_entrance).click()

        # Ищем поля и проходим авторизацию
        driver.find_element(*Locators.field_email).send_keys(Credentials.email)
        driver.find_element(*Locators.field_password).send_keys(Credentials.password)
        driver.find_element(*Locators.button_entrance).click()   

        # Ждем перехода на главную страницу
        WebDriverWait(driver, timeout).until(ES.url_to_be(base_url))

        # Проверяем что мы на основной странице
        assert driver.current_url == base_url

class TestCheckEntranceByPersonalAccoutButton:
    def test_enter_from_personal_accout_button(self, start_from_main_page):
        driver = start_from_main_page

        # Нажимаем кнопку "Личный кабинет"
        driver.find_element(*Locators.link_to_account).click()

        # Ищем поля и проходим авторизацию
        driver.find_element(*Locators.field_email).send_keys(Credentials.email)
        driver.find_element(*Locators.field_password).send_keys(Credentials.password)
        driver.find_element(*Locators.button_entrance).click()   

        # Ждем перехода на главную страницу
        WebDriverWait(driver, timeout).until(ES.url_to_be(base_url))

        # Проверяем что мы на основной странице
        assert driver.current_url == base_url