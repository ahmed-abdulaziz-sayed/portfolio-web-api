import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import Settings

TITLE = (By.CSS_SELECTOR, "[data-test='title']")
ERROR = (By.CSS_SELECTOR, "[data-test='error']")
LOGIN_BUTTON = (By.ID, "login-button")


def log_in(driver, settings: Settings, user: str, password: str) -> None:
    driver.get(settings.shop_url)
    wait = WebDriverWait(driver, settings.timeout)
    wait.until(EC.visibility_of_element_located(LOGIN_BUTTON))
    driver.find_element(By.ID, "user-name").send_keys(user)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(*LOGIN_BUTTON).click()


@pytest.mark.smoke
@pytest.mark.ui
@pytest.mark.positive
def test_valid_user_sees_products(driver, settings: Settings):
    log_in(driver, settings, "standard_user", "secret_sauce")
    title = WebDriverWait(driver, settings.timeout).until(EC.visibility_of_element_located(TITLE))
    assert title.text == "Products"


@pytest.mark.ui
@pytest.mark.negative
def test_locked_out_user_is_refused(driver, settings: Settings):
    log_in(driver, settings, "locked_out_user", "secret_sauce")
    error = WebDriverWait(driver, settings.timeout).until(EC.visibility_of_element_located(ERROR))
    assert "locked out" in error.text.lower()
