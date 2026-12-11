from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import pytest


@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    chrome_driver.maximize_window()
    yield chrome_driver


def test_language(driver):
    language = 'Ruby'
    driver.get('https://www.qa-practice.com/elements/select/single_select')
    choose_language = driver.find_element(By.NAME, 'choose_language')
    dropdown = Select(choose_language)
    dropdown.select_by_visible_text(language)
    submit_button = driver.find_element(By.NAME, 'submit')
    submit_button.click()
    result_text = driver.find_element(By.ID, 'result-text')
    assert result_text.text == language, (
        f'Expected: {language}, Actual: {result_text.text}'
    )
