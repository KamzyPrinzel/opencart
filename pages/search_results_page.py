from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from utils.logger import logger


class SearchResultsPage(BasePage):
    product_titles = (By.CSS_SELECTOR, ".product-thumb h4 a")
    no_result = (By.XPATH, "//p[contains(text(),'There is no product that matches the search criteria')]")

    def select_product(self, product_name):
        logger.info(f"Selecting product: {product_name}")
        products = self.wait.until(EC.visibility_of_all_elements_located(self.product_titles))
        for product in products:
            if product.text.strip() == product_name:
                product.click()
                logger.info(f"Clicked product: {product_name}")
                return

        logger.error(f"Product '{product_name}' not found in search results")
        raise AssertionError(f"Product '{product_name}' not found in search results")

    def is_no_result_found(self):
        logger.info("Checking for 'no results' message")
        return self.get_text(*self.no_result)
