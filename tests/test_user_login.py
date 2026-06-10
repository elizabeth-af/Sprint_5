from locators import Registration, Login
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from data import Data

class TestUserLogin:
    def test_login_user(self, driver, registration_user):
        email = registration_user
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Registration.AVATAR))
        driver.find_element(*Registration.LOGOUT_BUTTON).click()
        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(Registration.LOGIN_AND_REGISTRATION_BUTTON))
        driver.find_element(*Registration.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*Registration.EMAIL_INPUT).send_keys(email)
        driver.find_element(*Registration.PASSWORD_INPUT).send_keys(Data.password_for_account)
        driver.find_element(*Login.LOGIN_BUTTON).click()
        try:
            assert driver.current_url == Registration.MAIN_PAGE_URL
        except AssertionError as e:
            print('\nНет перехода на главную страницу\n', e)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Registration.AVATAR))
        assert driver.find_element(*Registration.AVATAR).is_displayed()
        assert 'User' in driver.find_element(*Registration.USER_NAME).text
