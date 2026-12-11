from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest


@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    chrome_driver.maximize_window()
    yield chrome_driver


def test_start_button(driver):
    driver.get('https://the-internet.herokuapp.com/dynamic_loading/2')
    start_button = driver.find_element(By.XPATH, '//*[@id="start"]/button')
    start_button.click()
    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, 'finish'))
    )
    assert result.text == 'Hello World!'
