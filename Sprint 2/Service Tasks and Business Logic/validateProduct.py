
def validate_product(product):

    # Check the product name
    name_valid = (
        isinstance(product.get("productName"), str)
        and bool(product["productName"].strip())
    )

    # Check the price
    price = product.get("productPrice")
    price_valid = (
        type(price) in (int, float)
        and 0 < price < float("inf")
    )

    # Check the stock quantity
    stock = product.get("stockQuantity")
    stock_valid = (
        type(stock) is int
        and stock >= 0
    )

    # Server-side allergen validation
    # Prevent products with missing allergen information
    # from progressing to publication.
    allergens = product.get("allergenInformation")
    allergens_valid = (
        isinstance(allergens, str)
        and bool(allergens.strip())
        and len(allergens) <= 500
    )

    # Check whether all business rules are satisfied
    product_valid = (
        name_valid
        and price_valid
        and stock_valid
        and allergens_valid
    )

    return {"productValid": product_valid}


# Automated validation tests
if __name__ == "__main__":

    valid_product = {
        "productName": "Carrots",
        "productPrice": 3.50,
        "stockQuantity": 20,
        "allergenInformation": "None"
    }

    # Test 1: Valid product
    assert validate_product(valid_product) == {
        "productValid": True
    }

    # Test 2: Invalid price
    assert validate_product({
        **valid_product,
        "productPrice": -2
    }) == {"productValid": False}

    # Test 3: Invalid stock
    assert validate_product({
        **valid_product,
        "stockQuantity": -5
    }) == {"productValid": False}

    # Test 4: Missing allergen information
    missing_allergens = valid_product.copy()
    del missing_allergens["allergenInformation"]

    assert validate_product(missing_allergens) == {
        "productValid": False
    }

    # Test 5: Empty allergen information
    assert validate_product({
        **valid_product,
        "allergenInformation": ""
    }) == {"productValid": False}

    # Test 6: Whitespace-only allergen information
    assert validate_product({
        **valid_product,
        "allergenInformation": "   "
    }) == {"productValid": False}

    # Test 7: Null allergen information
    assert validate_product({
        **valid_product,
        "allergenInformation": None
    }) == {"productValid": False}

    # Test 8: Declared allergens
    assert validate_product({
        **valid_product,
        "allergenInformation": "Milk, eggs"
    }) == {"productValid": True}

    # Test 9: Allergen information exceeds maximum length
    assert validate_product({
        **valid_product,
        "allergenInformation": "A" * 501
    }) == {"productValid": False}

    # Test 10: Incorrect allergen data type
    assert validate_product({
        **valid_product,
        "allergenInformation": 123
    }) == {"productValid": False}

    print("All 10 product validation tests passed.")
