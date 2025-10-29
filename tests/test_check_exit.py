from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ES
from curl import *
from locators import Locators
from data import timeout

class TestButtonCheckExit:
    def test_check_loging_out(self, login):
        driver = login

        # Ждем загрузки главной страницы
        WebDriverWait(driver, timeout).until(ES.url_to_be(base_url))

        # Нажимаем по кнопке "Личный кабинет"
        driver.find_element(*Locators.link_to_account).click()

        # Ждем загрузки надписи "Профиль"
        WebDriverWait(driver, timeout).until(ES.visibility_of_element_located(Locators.link_to_profile))

        # Нажимаем по кнопке "Выход"
        driver.find_element(*Locators.button_exit).click()

        # Ждем перехода на страницу логина
        WebDriverWait(driver, timeout).until(ES.url_to_be(login_url))

        # Проверяем URL адрес страницы логина
        assert driver.current_url == login_url