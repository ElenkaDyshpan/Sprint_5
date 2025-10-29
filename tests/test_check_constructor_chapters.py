import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ES
from data import timeout
from locators import Locators

class TestCheckChapters:
    @pytest.mark.parametrize('chapter, locator', [['Соусы', Locators.inscription_sause], ['Начинки', Locators.inscription_fillings]])
    def test_check_chapters(self, chapter, locator, start_from_main_page):
        driver = start_from_main_page
        
        # Нажимаем на нужный раздел
        WebDriverWait(driver, timeout).until(ES.visibility_of_element_located(locator)).click()

        # Проверяем наличие активного раздела
        new_element = WebDriverWait(driver, 10).until(ES.presence_of_element_located(Locators.active_section))
        assert new_element.is_displayed()

        # Проверяем, что активная вкладка соответствует нужному разделу
        active_tab = WebDriverWait(driver, 10).until (ES.visibility_of_element_located(Locators.active_section))
        assert chapter in active_tab.text

class TestCheckChaptersBread:
    def test_check_chapters_bread(self, start_from_main_page):
        driver = start_from_main_page

        # Переходим на любой другой раздел, например "Соусы"
        WebDriverWait(driver, timeout).until(ES.visibility_of_element_located(Locators.inscription_sause)).click()
            

        # Нажимаем на раздел "Булки"
        WebDriverWait(driver, timeout).until(ES.visibility_of_element_located(Locators.inscription_bread)).click()

        # Проверяем наличие активного раздела
        new_element = WebDriverWait(driver, timeout).until(ES.presence_of_element_located(Locators.active_section))
        assert new_element.is_displayed()

        # Проверяем, что активная вкладка соответствует разделу "Булки"
        active_tab = WebDriverWait(driver, timeout).until (ES.visibility_of_element_located(Locators.active_section))
        assert 'Булки' in active_tab.text