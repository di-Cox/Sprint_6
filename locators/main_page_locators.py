from selenium.webdriver.common.by import By

class MainPageLocators:

    # --------------------- Логотипы ---------------------#

    # Логотип "Самокат" в шапке страницы
    heder_logo_scooter = (By.XPATH, '//a[@href="/"]')

    # Логотип "Яндекс" в шапке страницы
    header_logo_yandex = (By.XPATH, '//a[@href="//yandex.ru"]')

    #--------------------- Секция "Вопросы о важном" ---------------------#

    faq_section = (By.XPATH, '//div[contains(@class,"Home_FAQ__")]')

    faq_question_item = {
        1: (By.ID, "accordion__heading-0"),
        2: (By.ID, "accordion__heading-1"),
        3: (By.ID, "accordion__heading-2"),
        4: (By.ID, "accordion__heading-3"),
        5: (By.ID, "accordion__heading-4"),
        6: (By.ID, "accordion__heading-5"),
        7: (By.ID, "accordion__heading-6"),
        8: (By.ID, "accordion__heading-7"),
    }

    faq_answer_item = {
        1: (By.ID, "accordion__panel-0"),
        2: (By.ID, "accordion__panel-1"),
        3: (By.ID, "accordion__panel-2"),
        4: (By.ID, "accordion__panel-3"),
        5: (By.ID, "accordion__panel-4"),
        6: (By.ID, "accordion__panel-5"),
        7: (By.ID, "accordion__panel-6"),
        8: (By.ID, "accordion__panel-7"),
    }

    #------------------------- Кнопки "Заказать" -------------------------#

    order_button_in_heder = (By.XPATH, "//button[contains(@class, 'Button_Button__ra12g')]")
    order_button_in_main = (By.XPATH, "//button[contains(@class, 'Button_UltraBig__UU3Lp')]")

    #------------------------- Заголовок главной страницы -------------------------#

    main_header = (By.XPATH, '//div[contains(@class,"Home_Header__iJKdX")]')

    title_dzen = (By.XPATH, './/span[text() = "Главная"]')