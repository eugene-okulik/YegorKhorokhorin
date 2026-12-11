from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest


@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    chrome_driver.maximize_window()
    yield chrome_driver


def test_sending_form(driver):
    driver.get('https://demoqa.com/automation-practice-form')
    first_name_field = driver.find_element(By.ID, 'firstName')
    first_name_field.send_keys('Yegor')
    last_name_field = driver.find_element(By.ID, 'lastName')
    last_name_field.send_keys('Tester')
    email_field = driver.find_element(By.ID, 'userEmail')
    email_field.send_keys('tester@example.com')
    gender_button = driver.find_element(By.ID, 'gender-radio-1')
    gender_button.click()
    mobile_number_field = driver.find_element(By.ID, 'userNumber')
    mobile_number_field.send_keys('4207771112221')
    calendar_field = driver.find_element(By.ID, 'dateOfBirthInput')
    calendar_field.click()
    select_year = driver.find_element(By.XPATH, '//*[@class = "react-datepicker__year-select"]')
    dropdown_year = Select(select_year)
    dropdown_year.select_by_visible_text('1999')
    select_month = driver.find_element(By.XPATH, '//*[@class = "react-datepicker__month-select"]')
    dropdown_month = Select(select_month)
    dropdown_month.select_by_visible_text('February')
    choose_data = driver.find_element(By.XPATH, '//*[@aria-label="Choose Tuesday, February 9th, 1999"]')
    choose_data.click()
    subjects = ['English', 'Biology']
    for subject in subjects:
        subjects_field = driver.find_element(
            By.CLASS_NAME, 'subjects-auto-complete__input'
        )
        subjects_field.send_keys(subject)

        subject_option = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, f'//*[text()="{subject}"]')
            )
        )
        subject_option.click()
    hobby_check_box = driver.find_element(By.ID, 'hobbies-checkbox-1')
    hobby_check_box.click()
    current_address_field = driver.find_element(By.ID, 'currentAddress')
    current_address_field.send_keys('Testing address 1 Prague')
    state_field = driver.find_element(By.ID, 'react-select-3-input')
    state_field.send_keys('Uttar Pradesh')
    state_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, '//*[text()="Uttar Pradesh"]')
        )
    )
    state_option.click()
    city_field = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.ID, 'react-select-4-input')
        )
    )
    city_field.send_keys('Agra')
    city_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, '//*[text()="Agra"]')
        )
    )
    city_option.click()
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.ID, 'city'), 'Agra')
    )
    assert driver.find_element(By.ID, 'state').text == 'Uttar Pradesh'
    assert driver.find_element(By.ID, 'city').text == 'Agra'

    submit_button = driver.find_element(By.ID, 'submit')
    submit_button.click()
    result_rows = driver.find_elements(By.CSS_SELECTOR, '.modal-body tbody tr')
    for row in result_rows:
        cells = row.find_elements(By.TAG_NAME, 'td')
        print(f'{cells[0].text}: {cells[1].text}')
