import pytest
import random
import string
from selenium import webdriver
from locators import Registration
from data import Data, Urls
from helpers import Help

@pytest.fixture(scope="function")
def driver():
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument('--window_size=1920,1080')
    driver = webdriver.Chrome(options=chrome_options)
    driver.get(Urls.main_page)
    yield driver
    driver.quit()


@pytest.fixture()
def registration_user(driver):
    email = Help.generate_random_email()
    driver.find_element(*Registration.LOGIN_AND_REGISTRATION_BUTTON).click()
    driver.find_element(*Registration.NO_ACCOUNT_BUTTON).click()
    driver.find_element(*Registration.EMAIL_INPUT).send_keys(email)
    driver.find_element(*Registration.PASSWORD_INPUT).send_keys(Data.password_for_account)
    driver.find_element(*Registration.PASSWORD_REPEAT_INPUT).send_keys(Data.password_for_account)
    driver.find_element(*Registration.CREATE_ACCOUNT_BUTTON).click()
    return email