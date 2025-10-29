from selenium.webdriver.support import expected_conditions as ES
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
from curl import *
from data import Credentials, timeout
from generation import email_password_generate

class TestChekNewRegister:
    def test_registration(self, start_from_register_page):
        driver = start_from_register_page

        # Генерация email и password
        email, password = email_password_generate()

        # Ищем поле "Имя" и заполняем его
        driver.find_element(*Locators.field_name).send_keys(Credentials.name)

        # Ищем поле "Email" и заполняем его
        driver.find_element(*Locators.field_email).send_keys(email)

        # Ищем поле "Пароль" и заполняем его
        driver.find_element(*Locators.field_password).send_keys(password)

        # Нажимаем на кнопку "Зарегистрироваться"
        driver.find_element(*Locators.button_login).click()

        # Ждем кнопку "Войти"
        WebDriverWait(driver, timeout).until(ES.visibility_of_element_located(Locators.button_entrance))
        
        # Ищем поле "email" и заполняем его
        driver.find_element(*Locators.field_email).send_keys(email)

        # Ищем поле "Пароль" и заполняем его
        driver.find_element(*Locators.field_password).send_keys(password)

        # Находим надпись "Войти" и нажимаем
        driver.find_element(*Locators.button_entrance).click()

        # Ждем перехода на главную страницу
        WebDriverWait(driver, timeout).until(ES.url_to_be(base_url))

        # Проверяем что мы авторизовались созданным аккаунтом перейдя на главную страницу
        assert driver.current_url == base_url

class TestCheckingCreationExistingAccount:
    def test_existing_account(self, start_from_register_page):
        driver = start_from_register_page

        # Ищем поле "Имя" и заполняем его
        driver.find_element(*Locators.field_name).send_keys(Credentials.name) 
        
        # Ищем поле "email" и заполняем его
        driver.find_element(*Locators.field_email).send_keys(Credentials.email)

        # Ищем поле "Пароль" и заполняем его
        driver.find_element(*Locators.field_password).send_keys(Credentials.password)

        # Жмем на кнопку "Зарегистрироваться"
        driver.find_element(*Locators.button_login).click()

        # Ждем ошибку регистрции
        assert WebDriverWait(driver, timeout).until(ES.visibility_of_element_located(Locators.inscription_error_account))

class TestCheckRegisterNoName():
    def test_check_register_no_name(self, start_from_register_page):
        driver = start_from_register_page

        # Генерация email и password
        email, password = email_password_generate()

        # Ищем поле "email" и заполняем его
        driver.find_element(*Locators.field_email).send_keys(email)

        # Ищем поле "Пароль" и заполняем его
        driver.find_element(*Locators.field_password).send_keys(password)

        # Жмем на кнопку "Зарегистрироваться"
        driver.find_element(*Locators.button_login).click()

        # Проверяем что мы на странице регистрации
        assert driver.current_url == registration_url

class TestCheckingErrorPassword:
    def test_error_password(self, start_from_register_page):
        driver = start_from_register_page
        
        # Ищем поле "Имя" и заполняем его
        driver.find_element(*Locators.field_name).send_keys(Credentials.name) 
        
        # Ищем поле "email" и заполняем его
        driver.find_element(*Locators.field_email).send_keys(Credentials.email)

        # Ищем поле "Пароль" и заполняем его
        driver.find_element(*Locators.field_password).send_keys('123')

        # Жмем на кнопку "Зарегистрироваться"
        driver.find_element(*Locators.button_login).click()

        # Ждем ошибку регистрации 
        assert WebDriverWait(driver, timeout).until(ES.visibility_of_element_located(Locators.inscription_error_password))

class TestCheckingErrorPassword:
    def test_no_password(self, start_from_register_page):
        driver = start_from_register_page

        # Ищем поле "Имя" и заполняем его
        driver.find_element(*Locators.field_name).send_keys(Credentials.name) 
        
        # Ищем поле "email" и заполняем его
        driver.find_element(*Locators.field_email).send_keys(Credentials.email)

        # Жмем на кнопку "Зарегистрироваться"
        driver.find_element(*Locators.button_login).click()

        # Проверка текущего URL, должны остаться на странице регистрации
        assert driver.current_url == registration_url





