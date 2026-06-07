from selenium.webdriver.common.by import By

class Registration():
    LOGIN_AND_REGISTRATION_BUTTON = (By.XPATH, ".//div[@class='header_flexRow__Xdqv1']/button[@class='buttonSecondary inButtonText undefined inButtonText']")
    NO_ACCOUNT_BUTTON = (By.XPATH, ".//div[@class='popUp_buttonRow__+W8JD']/button[@class='buttonSecondary inButtonText undefined inButtonText']")
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    PASSWORD_REPEAT_INPUT = (By.NAME, "submitPassword")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, ".//div[@class='popUp_buttonRow__+W8JD']/button[text()='Создать аккаунт']")
    MAIN_PAGE_URL = 'https://qa-desk.education-services.ru/'
    AVATAR = (By.XPATH, ".//div[@class='flexRow']/button[@class='circleSmall']")
    USER_NAME = (By.XPATH, ".//div[@class='header_flexRow__Xdqv1']//h3[@class='profileText name']")
    ERROR_MESSAGE = (By.XPATH, ".//div[@class='popUp_inputColumn__RgD8n']//span[@class='input_span__yWPqB']")
    EMAIL_FIELD = (By.XPATH, ".//div[@class='popUp_inputColumn__RgD8n']//div[@class='input_inputError__fLUP9']")
    PASSWORD_FIELD = (By.XPATH, ".//input[@placeholder='Пароль']/..")
    PASSWORD_REPEAT_FIELD = (By.XPATH, ".//input[@placeholder='Повторите пароль']/..")
    LOGOUT_BUTTON = (By.XPATH, ".//div[@class='header_flexRow__Xdqv1']//button[@class='spanGlobal btnSmall']")

class Login():
    LOGIN_BUTTON = (By.XPATH, ".//div[@class='popUp_buttonRow__+W8JD']/button[@class='buttonPrimary inButtonText undefined inButtonText']")

class CreateAd:
    POST_AD = (By.XPATH, ".//div[@class='header_flexRow__Xdqv1']/button[@class='buttonPrimary inButtonText undefined inButtonText']")
    MODAL_WINDOW = (By.CLASS_NAME, 'popUp_shell__LuyqR')
    TEXT_MODAL_WINDOW = (By.XPATH, ".//form [@class='popUp_shell__LuyqR']//h1[text()='Чтобы разместить объявление, авторизуйтесь']")
    NAME_AD_INPUT = (By.NAME, 'name')
    DESCRIPTION_AD_INPUT = (By.XPATH, ".//form[@class='createListing_shellMobile__PCibS']//textarea[@class='textarea_inputStandart__IoNxq spanGlobal']")
    PRICE_INPUT = (By.NAME, 'price')
    DROPDOWN_BUTTON = (By.XPATH, ".//div[@class='dropDownMenu_dropMenu__sBxhz']//button[@class='dropDownMenu_arrowDown__pfGL1 dropDownMenu_noDefault__wSKsP']")
    DROPDOWN_CITY = (By.XPATH, ".//span[text()='Казань']/..")
    RADIOBUTTON_BU = (By.CLASS_NAME, 'radioUnput_inputRegular__FbVbr')
    CREATE_AD_BUTTON = (By.XPATH, ".//div[@class='createListingPage_createListingPageStyle__U-MJJ']//button[text()='Опубликовать']")
    CARD_AD_NAME = (By.XPATH, ".//div[@class='card']//h2[text()='Название тестового товара']")