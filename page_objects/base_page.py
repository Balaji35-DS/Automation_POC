# page_objects/base_page.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from utilities.logger import get_logger
import time

logger = get_logger("BASE_PAGE")


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def find_visible(self, locator):
        logger.info(f"Waiting for visibility of element: {locator}")
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_presence(self, locator):
        logger.info(f"Waiting for presence of element: {locator}")
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator, retries=2):
        logger.info(f"Clicking element: {locator}")
        for attempt in range(retries + 1):
            try:
                elem = self.wait.until(EC.element_to_be_clickable(locator))
                elem.click()
                return
            except StaleElementReferenceException:
                logger.warning(
                    f"StaleElementReference when clicking {locator}, "
                    f"retry {attempt}/{retries}"
                )
                time.sleep(0.5)
            except TimeoutException:
                logger.exception(
                    f"Timeout waiting for element to be clickable: {locator}"
                )
                raise

    def type(self, locator, text):
        logger.info(f"Typing into element: {locator}")
        elem = self.find_visible(locator)
        elem.clear()
        elem.send_keys(text)

    def get_text(self, locator):
        logger.info(f"Reading text from element: {locator}")
        elem = self.find_visible(locator)
        return elem.text

    def is_visible(self, locator):
        try:
            visible = self.wait.until(EC.visibility_of_element_located(locator))
            logger.info(f"Element visible: {locator}")
            return True if visible else False
        except Exception:
            logger.warning(f"Element not visible: {locator}")
            return False
