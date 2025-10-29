from selenium.webdriver.common.by import By

class Locators:
    # Кнопка "Войти в аккаунт" на главной странице
    entrance_on_the_main = (By.XPATH, '//button[text()="Войти в аккаунт"]')

    # Основной логотип
    logo = (By.XPATH, '//header/nav/div') # TODO переделать на ссылку на главную

    # Кнопка "Выход"
    button_exit = (By.XPATH, '//button[text()="Выход"]')

    # Ссылка на профиль
    link_to_profile = (By.XPATH, '//a[@href="/account/profile"]')

    # Надпись "Булки"
    inscription_bread = (By.XPATH, '//span[contains(text(), "Булки")]')

    # Ссылка на "Личный кабинет"
    link_to_account = (By.XPATH, '//a[@href="/account"]')

    # Надпись "Соусы"
    inscription_sause = (By.XPATH, '//span[contains(text(), "Соусы")]')

    # Ссылка "Зарегистрироваться"
    link_to_register = (By.XPATH, '//a[@href="/register"]')

    # Надпись "Начинки"
    inscription_fillings = (By.XPATH, '//span[contains(text(), "Начинки")]')

    # Активный раздел с начинками
    active_section = (By.XPATH, '//div [contains(@class, "tab_tab_type_current")]')

    # Надпись "Такой пользователь уже существует"
    inscription_error_account = (By.XPATH, '//p[contains(text(), "Такой пользователь уже существует")]')

    # Надпись "Некорректный пароль"
    inscription_error_password = (By.XPATH, '//p[contains(text(), "Некорректный пароль")]')

    # Кнопка "Восстановить пароль"
    button_restore_password = (By.XPATH, '//a[@href="/forgot-password"]')

    # Надпись "Войти"
    inscription_entrance = (By.XPATH, '//a[@href="/login"]')

    # Кнопка "Войти"
    button_entrance = (By.XPATH, '//button[contains(text(), "Войти")]')

    # Кнопка "Оформить заказ"
    button_arrange_order = (By.XPATH, '//button[contains(text(), "Оформить заказ")]')

    # Кнопка "Зарегистрироваться"
    button_login = (By.XPATH, '//button[contains(text(), "Зарегистрироваться")]')

    # Кнопка "Конструктор"
    button_constaction = (By.XPATH, '//a[@href="/"]')

    # Поле "Имя"
    field_name = (By.XPATH, '//div[label[contains(text(), "Имя")]]//input')

    # Поле "email"
    field_email = (By.XPATH, '//div[label[contains(text(), "Email")]]//input')

    # Поле "Пароль"
    field_password = (By.XPATH, '//div[label[contains(text(), "Пароль")]]//input')
    