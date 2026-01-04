from selenium.webdriver.common.by import By
from pages import BasePage
from utils.config import Config

class HomePage(BasePage):
    search_box = (By.NAME, "search")
    search_button = (By.XPATH, "//i[@class='fa-solid fa-magnifying-glass']")
    search_results = (By.CSS_SELECTOR, ".d-inline.d-md-none.d-lg-inline")
    def get_url(self):
        self.open_url(Config.url)

    def search_product(self, product):
        self.enter_text(*self.search_box, product)
        self.click(*self.search_button) 

    def is_search_successful(self):
        return self.get_text(*self.search_results)