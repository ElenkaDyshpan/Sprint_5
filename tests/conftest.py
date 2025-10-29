import pytest
from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from curl import *
from locators import Locators
from selenium.webdriver.support import expected_conditions as ES
from selenium.webdriver.support.wait import WebDriverWait
from generation import email_password_generate
from data import Credentials

@pytest.fixture
def driver ():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture(scope='function')
def login(driver: WebDriver):
    login_page=login_url
    driver.get(login_page)

    # Ищем поля и проходим авторизацию
    driver.find_element(*Locators.field_email).send_keys(Credentials.email)
    driver.find_element(*Locators.field_password).send_keys(Credentials.password)
    driver.find_element(*Locators.button_entrance).click()

    return driver

@pytest.fixture(scope='function')
def start_from_login_page(driver: WebDriver):
    login_page=login_url
    driver.get(login_page)

    return driver

@pytest.fixture(scope='function')
def start_from_register_page(driver: WebDriver):
    register_page = registration_url
    driver.get(register_page)

    return driver

@pytest.fixture(scope='function')
def start_from_main_page(driver: WebDriver):
    main_page = base_url
    driver.get(main_page)

    return driver

@pytest.fixture(scope='function')
def start_from_recovery_page(driver: WebDriver):
    recovery_page = recovery_password_url
    driver.get(recovery_page)

    return driver
    