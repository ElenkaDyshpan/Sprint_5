from curl import profile_url
from selenium.webdriver.support import expected_conditions as ES
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
from data import timeout

class TestCheckPageProfile:
    def test_transition_to_profile (self, login):
        driver = login

        # Нажимаем по кнопке "Личный кабинет"
        driver.find_element(*Locators.link_to_account).click()

        # Ждем перехода на страницу профиля
        WebDriverWait(driver, timeout).until(ES.url_to_be(profile_url))

        # Проверяем что мы на странице профиля
        assert driver.current_url == profile_url


                                         

