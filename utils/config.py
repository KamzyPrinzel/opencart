class Config:
    
    url = "https://demo.opencart.com"
    valid_product = ["MacBook", "iPhone"]
    invalid_products = [
        "Hamburger",
        "Ham",
        "Suya",
        "Kpomo",
        "Boole"
    ]

    test_products = [valid_product] + invalid_products