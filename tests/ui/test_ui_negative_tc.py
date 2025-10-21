import pytest
from page_objects.login_page import LoginPage
from Test_data.test_data import TestData
from utilities.logger import get_logger

logger = get_logger("UI Negative Tests")


@pytest.mark.ui
def test_invalid_password(driver):
    logger.info("=== Negative: Invalid Password ===")
    login_page = LoginPage(driver)
    login_page.open_login_page()

    logger.debug(f"Attempting login with username: {TestData.VALID_USERNAME}")
    login_page.login(TestData.VALID_USERNAME, TestData.INVALID_PASSWORD)

    error_msg = login_page.get_error_message()
    logger.debug(f"Error message displayed: {error_msg}")

    if TestData.ERROR_INVALID_LOGIN in error_msg:
        logger.warning("Expected error displayed for invalid password")
    else:
        logger.error(f"Unexpected error message: {error_msg}")

    assert TestData.ERROR_INVALID_LOGIN in error_msg


@pytest.mark.ui
def test_invalid_credentials(driver):
    logger.info("=== Negative: Invalid Credentials ===")
    login_page = LoginPage(driver)
    login_page.open_login_page()

    logger.debug(f"Attempting login with username: {TestData.INVALID_USERNAME}")
    login_page.login(TestData.INVALID_USERNAME, TestData.INVALID_PASSWORD)

    error_msg = login_page.get_error_message()
    logger.debug(f"Error message displayed: {error_msg}")

    if TestData.ERROR_INVALID_LOGIN in error_msg:
        logger.warning("Expected error displayed for invalid credentials")
    else:
        logger.error(f"Unexpected error message: {error_msg}")

    assert TestData.ERROR_INVALID_LOGIN in error_msg