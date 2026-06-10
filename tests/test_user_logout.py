from locators import Registration
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class TestUserLogout:
    def test_logout_user(self, driver, registration_user):
        email = registration_user
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Registration.LOGOUT_BUTTON))
        driver.find_element(*Registration.LOGOUT_BUTTON).click()
        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(Registration.LOGIN_AND_REGISTRATION_BUTTON))
        assert driver.find_element(*Registration.LOGIN_AND_REGISTRATION_BUTTON).is_displayed()
        try:
            assert driver.find_element(*Registration.AVATAR).is_displayed()
        except NoSuchElementException:
            pass
        try:
            assert driver.find_element(*Registration.USER_NAME).is_displayed()
        except NoSuchElementException:
            pass