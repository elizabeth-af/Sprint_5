
from locators import CreateAd
from locators import Registration
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class TestCreatingAd:

    def test_create_ad_without_authorization(self, driver):
        driver.find_element(*CreateAd.POST_AD).click()
        assert driver.find_element(*CreateAd.MODAL_WINDOW).is_displayed()
        assert driver.find_element(*CreateAd.TEXT_MODAL_WINDOW).text == 'Чтобы разместить объявление, авторизуйтесь'

    def test_create_ad_as_logged_in_user(self, driver, registration_user):
        email = registration_user
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Registration.AVATAR))
        driver.find_element(*CreateAd.POST_AD).click()
        driver.find_element(*CreateAd.NAME_AD_INPUT).send_keys('Название тестового товара')
        driver.find_element(*CreateAd.DESCRIPTION_AD_INPUT).send_keys('Описание тестового заказа')
        driver.find_element(*CreateAd.PRICE_INPUT).send_keys(100)
        elements = driver.find_elements(*CreateAd.DROPDOWN_BUTTON)
        elements[1].click()
        driver.find_element(*CreateAd.DROPDOWN_CITY).click()
        driver.find_element(*CreateAd.RADIOBUTTON_BU).click()
        driver.find_element(*CreateAd.CREATE_AD_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Registration.AVATAR))
        driver.get("https://qa-desk.education-services.ru/profile")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(CreateAd.CARD_AD_NAME))
        assert driver.find_element(*CreateAd.CARD_AD_NAME).is_displayed()



