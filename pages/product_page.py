from selenium.webdriver.common.by import By
from pages import BasePage
from utils.logger import logger


class ProductsPage(BasePage):
    quantity_field = (By.ID, "input-quantity")
    add_to_cart_button = (By.ID, "button-cart")

    def add_to_cart(self, quantity):
        logger.info(f"Adding quantity: {quantity}")
        self.enter_text(*self.quantity_field, quantity)
        self.click(*self.add_to_cart_button)

    def get_success_message_for_product(self, product_name):
        logger.info(f"Getting success message for product: {product_name}")
        locator = (
            By.XPATH,
            f"//div[contains(@class,'alert-success')]//a[normalize-space()='{product_name}']"
        )
        message = self.get_text(*locator)
        logger.info(f"Success message found: {message}")
        return message
