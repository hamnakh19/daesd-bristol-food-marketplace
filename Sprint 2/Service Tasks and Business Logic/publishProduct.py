
def publish_product(product):

    # Check if the product details are valid
    product_valid = product.get("productValid") is True

    # Check if organic certification is claimed
    is_organic = product.get("isOrganicCertified")

    # Check the certification result
    certification_status = product.get("certificationStatus")

    # Only publish valid products that are either
    # non-organic or have verified organic certification.
    can_publish = (
        product_valid
        and (
            is_organic is False
            or (
                is_organic is True
                and certification_status == "VALID"
            )
        )
    )

    # Return the product's listing status
    if can_publish:
        return {"listingStatus": "PUBLISHED"}
    else:
        return {"listingStatus": "NOT_PUBLISHED"}


# Automated publication tests
if __name__ == "__main__":

    # Test 1: Valid non-organic product
    assert publish_product({
        "productValid": True,
        "isOrganicCertified": False
    }) == {"listingStatus": "PUBLISHED"}

    # Test 2: Valid organic certification
    assert publish_product({
        "productValid": True,
        "isOrganicCertified": True,
        "certificationStatus": "VALID"
    }) == {"listingStatus": "PUBLISHED"}

    # Test 3: Invalid product details
    assert publish_product({
        "productValid": False,
        "isOrganicCertified": False
    }) == {"listingStatus": "NOT_PUBLISHED"}

    # Test 4: Certification unavailable
    assert publish_product({
        "productValid": True,
        "isOrganicCertified": True,
        "certificationStatus": "UNAVAILABLE"
    }) == {"listingStatus": "NOT_PUBLISHED"}

    # Test 5: Invalid organic certification
    assert publish_product({
        "productValid": True,
        "isOrganicCertified": True,
        "certificationStatus": "INVALID"
    }) == {"listingStatus": "NOT_PUBLISHED"}

    # Test 6: Certification verification in progress
    assert publish_product({
        "productValid": True,
        "isOrganicCertified": True,
        "certificationStatus": "REQUESTED"
    }) == {"listingStatus": "NOT_PUBLISHED"}

    # Test 7: Certification timeout
    assert publish_product({
        "productValid": True,
        "isOrganicCertified": True,
        "certificationStatus": "TIMEOUT"
    }) == {"listingStatus": "NOT_PUBLISHED"}

    # Test 8: Missing certification result
    assert publish_product({
        "productValid": True,
        "isOrganicCertified": True
    }) == {"listingStatus": "NOT_PUBLISHED"}

    # Test 9: Missing organic declaration
    assert publish_product({
        "productValid": True
    }) == {"listingStatus": "NOT_PUBLISHED"}

    # Test 10: Invalid product with valid certification
    assert publish_product({
        "productValid": False,
        "isOrganicCertified": True,
        "certificationStatus": "VALID"
    }) == {"listingStatus": "NOT_PUBLISHED"}

    # Test 11: Missing product validation result
    assert publish_product({
        "isOrganicCertified": False
    }) == {"listingStatus": "NOT_PUBLISHED"}

    print("All 11 product publication tests passed.")
