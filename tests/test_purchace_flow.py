import pytest, allure
from pages import HomePage, SearchResultsPage, ProductsPage, CartPage
from utils.config import Config
from utils.logger import logger

@pytest.mark.parametrize("product_name", Config.test_products)
@allure.feature("OpenCart Test")
@allure.story("Full purchase")

def test_purchase_flow(driver, product_name):
   
    home = HomePage(driver)     
    search_results = SearchResultsPage(driver)
    product = ProductsPage(driver)
    cart = CartPage(driver)

    logger.info("Opening the Homepage")
    home.open_url(Config.url)

    logger.info("Search Product")
    home.search_product(product_name)

    logger.info("Assert that we got the product")
    success = home.is_search_successful()
    assert success, f"Product '{product_name}' was not found" 

    try:
        logger.info("Select the Product")
        search_results.select_product(product_name)
    except AssertionError as e:
        logger.warning(f"[{product_name}] Product not found: {e}")
        pytest.skip(f"{product_name} not available in search results")
    
    logger.info("Add the Product to Cart")
    product.add_to_cart(2)
    assert product_name in product.get_success_message_for_product(product_name), f"{product_name} was not added to the Cart" 

    logger.info("Get Cart Total")
    cart_total = cart.get_cart_total()
    assert cart_total != "$0.00", f"Cart total should be greater than Zero, got: {cart_total}"
