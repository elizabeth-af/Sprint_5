import pytest
import random
import string
from selenium import webdriver
from locators import Registration
from data import Data

@pytest.fixture(scope="function")
def driver():
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument('--window_size=1920,1080')
    driver = webdriver.Chrome(options=chrome_options)
    driver.get("https://qa-desk.education-services.ru")
    yield driver
    driver.quit()

@pytest.fixture
def generate_random_email():
    random_text = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{random_text}@test.ru"

@pytest.fixture()
def registration_user(driver, generate_random_email):
    email = generate_random_email
    driver.find_element(*Registration.LOGIN_AND_REGISTRATION_BUTTON).click()
    driver.find_element(*Registration.NO_ACCOUNT_BUTTON).click()
    driver.find_element(*Registration.EMAIL_INPUT).send_keys(email)
    driver.find_element(*Registration.PASSWORD_INPUT).send_keys(Data.password_for_account)
    driver.find_element(*Registration.PASSWORD_REPEAT_INPUT).send_keys(Data.password_for_account)
    driver.find_element(*Registration.CREATE_ACCOUNT_BUTTON).click()
    return email