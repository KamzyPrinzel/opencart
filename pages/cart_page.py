from selenium.webdriver.common.by import By
from pages import BasePage
from utils.logger import logger

class CartPage(BasePage):
    cart_total = (By.CSS_SELECTOR, ".btn.btn-lg.btn-inverse.btn-block.dropdown-toggle")

    def get_cart_total(self):
        
        logger.info("Fetching cart total")
        total = self.get_text(*self.cart_total)
        logger.info(f"Cart total found: {total}")
        return total