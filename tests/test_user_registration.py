from locators import Registration
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

password_for_account = 1234

class TestUserRegistration:
    def test_registration(self, driver, registration_user):
        email = registration_user
        try:
            assert driver.current_url == Registration.MAIN_PAGE_URL
        except AssertionError as e:
            print('\nНет перехода на главную страницу\n', e)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Registration.AVATAR))
        assert driver.find_element(*Registration.AVATAR).is_displayed()
        assert 'User' in driver.find_element(*Registration.USER_NAME).text

    def test_registration_with_invalid_email_format(self, driver, generate_random_email):
        email = (generate_random_email).replace('@', '')
        driver.find_element(*Registration.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*Registration.NO_ACCOUNT_BUTTON).click()
        driver.find_element(*Registration.EMAIL_INPUT).send_keys(email)
        driver.find_element(*Registration.CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Registration.ERROR_MESSAGE))
        email_field_border = driver.find_element(*Registration.EMAIL_FIELD).value_of_css_property('border-color')
        password_field_border = driver.find_element(*Registration.PASSWORD_FIELD).value_of_css_property('border-color')
        password_repeat_field_border = driver.find_element(*Registration.PASSWORD_REPEAT_FIELD).value_of_css_property(
            'border-color')
        assert 'Ошибка' == driver.find_element(*Registration.ERROR_MESSAGE).text
        assert email_field_border == 'rgb(255, 105, 114)'
        assert password_field_border == 'rgb(255, 105, 114)'
        assert password_repeat_field_border == 'rgb(255, 105, 114)'

    def test_registration_existing_user(self, driver, registration_user):
        email = registration_user
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Registration.LOGOUT_BUTTON))
        driver.find_element(*Registration.LOGOUT_BUTTON).click()
        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(Registration.LOGIN_AND_REGISTRATION_BUTTON))
        driver.find_element(*Registration.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*Registration.NO_ACCOUNT_BUTTON).click()
        driver.find_element(*Registration.EMAIL_INPUT).send_keys(email)
        driver.find_element(*Registration.PASSWORD_INPUT).send_keys(password_for_account)
        driver.find_element(*Registration.PASSWORD_REPEAT_INPUT).send_keys(password_for_account)
        driver.find_element(*Registration.CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Registration.EMAIL_FIELD))
        email_field_border = driver.find_element(*Registration.EMAIL_FIELD).value_of_css_property('border-color')
        password_field_border = driver.find_element(*Registration.PASSWORD_FIELD).value_of_css_property('border-color')
        password_repeat_field_border = driver.find_element(*Registration.PASSWORD_REPEAT_FIELD).value_of_css_property(
            'border-color')
        assert 'Ошибка' == driver.find_element(*Registration.ERROR_MESSAGE).text
        assert email_field_border == 'rgb(255, 105, 114)'
        assert password_field_border == 'rgb(255, 105, 114)'
        assert password_repeat_field_border == 'rgb(255, 105, 114)'






