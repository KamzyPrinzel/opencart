from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException, StaleElementReferenceException
from utils.logger import logger

class BasePage:


    def __init__(self, driver, timeout = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout, ignored_exceptions=StaleElementReferenceException)

    def open_url(self, url: str) -> None:
        self.driver.get(url)
    
    def enter_text(self, by, locator, text):
        try:
            element = self.wait.until(EC.visibility_of_element_located((by, locator)))

        except TimeoutException:
            logger.error(f"Element {locator} not found")
            raise
        element.clear()
        element.send_keys(text)

    def click(self, by, locator):
        try:
            element = self.wait.until(EC.element_to_be_clickable((by, locator)))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

            try:
                element.click()
            except ElementClickInterceptedException:
                self.driver.execute_script("arguments[0].click();", element)

        except TimeoutException:
            raise Exception(f"Element not clickable or not found: {locator}")
        
    def get_text(self, by, locator):
        try:
            element = self.wait.until(EC.visibility_of_element_located((by, locator)))
        except TimeoutException:
            logger.error(f"Element {locator} not found!")
            raise 
        return element.text