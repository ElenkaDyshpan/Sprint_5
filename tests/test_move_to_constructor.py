from selenium.webdriver.support import expected_conditions as ES
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
from data import timeout
from curl import * 

class TestTransitionFromAccountToConstructor:
    def test_check_transition_from_account_to_constructor_by_constructor_button(self, login):
        driver = login

        # Ждем перехода на главную страницу
        WebDriverWait(driver, timeout).until(ES.url_to_be(base_url))

        # Нажимаем по кнопке "Личный кабинет"
        driver.find_element(*Locators.link_to_account).click()

        # Ждем загрузки надписи "Конструктор"
        WebDriverWait(driver, timeout).until(ES.visibility_of_element_located(Locators.button_constaction))

        # Нажимаем по кнопке "Конструктор"
        driver.find_element(*Locators.button_constaction).click()

        # Ждем перехода на главную страницу
        WebDriverWait(driver, timeout).until(ES.url_to_be(base_url))

        # Проверяем что мы на главной странице
        assert driver.current_url == base_url

class TestTransitionToConstructorByLogo:
    def test_transition_from_account_to_constructor_by_Logo(self, login):
        driver = login

         # Ждем перехода на главную страницу
        WebDriverWait(driver, timeout).until(ES.url_to_be(base_url))

        # Нажимаем по кнопке "Личный кабинет"
        driver.find_element(*Locators.link_to_account).click()

        # Ждем загрузки надписи "Профиль"
        WebDriverWait(driver, timeout).until (ES.visibility_of_element_located(Locators.link_to_profile))

        # Нажимаем по "logo"
        driver.find_element(*Locators.logo).click()

        # Ждем перехода на главную страницу
        WebDriverWait(driver, timeout).until(ES.url_to_be(base_url))
        
        # Проверяем что мы на главной странице
        assert driver.current_url == base_url
