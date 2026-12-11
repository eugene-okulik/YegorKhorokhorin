from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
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


def test_cart(driver):
    driver.get('http://testshop.qa-practice.com/')
    product = driver.find_element(
        By.XPATH, '//img[@alt="Customizable Desk"]'
    )
    product_name = product.get_attribute('alt')
    product_card = product.find_element(
        By.XPATH, './ancestor::form'
    )

    cart_button_on_product = product_card.find_element(
        By.CSS_SELECTOR, 'a[aria-label="Shopping cart"]'
    )
    actions = ActionChains(driver)
    actions.move_to_element(product)
    actions.click(cart_button_on_product)
    actions.perform()
    popup_product = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, '.product-name.product_display_name')
        )
    ).text
    assert product_name in popup_product, (
        f'Expected: {product_name}, Actual: {popup_product}'
    )
