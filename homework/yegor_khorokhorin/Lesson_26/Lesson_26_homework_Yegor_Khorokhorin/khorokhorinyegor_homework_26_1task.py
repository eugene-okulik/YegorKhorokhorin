from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest


@pytest.fixture()
def driver():
    options = Options()
    options.add_argument("--unsafely-treat-insecure-origin-as-secure=http://testshop.qa-practice.com")
    chrome_driver = webdriver.Chrome(options=options)
    chrome_driver.maximize_window()
    yield chrome_driver
    chrome_driver.quit()


def test_product_in_cart(driver):
    driver.get('http://testshop.qa-practice.com/')
    first_product = driver.find_element(
        By.XPATH, '//img[@alt="Customizable Desk"]'
    )
    product_name = first_product.get_attribute('alt')
    ActionChains(driver).key_down(Keys.COMMAND).click(first_product).key_up(Keys.COMMAND).perform()
    WebDriverWait(driver, 10).until(
        EC.number_of_windows_to_be(2)
    )
    tabs = driver.window_handles
    driver.switch_to.window(tabs[1])
    add_to_cart = driver.find_element(By.ID, 'add_to_cart')
    add_to_cart.click()
    button_continue = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, '//*[@class="btn btn-secondary"]')
        )
    )
    button_continue.click()
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.CLASS_NAME, 'my_cart_quantity'), '1'
        )
    )
    driver.close()
    driver.switch_to.window(tabs[0])
    driver.refresh()
    cart_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, '//*[@class="fa fa-shopping-cart fa-stack"]')
        )
    )
    cart_button.click()
    cart_result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.XPATH, '//*[@class="d-inline align-top h6 fw-bold"]')
        )
    ).text
    result_text = cart_result.split('(')[0].strip()
    assert product_name == result_text, (
        f'Expected: {product_name}, Actual: {result_text}')
