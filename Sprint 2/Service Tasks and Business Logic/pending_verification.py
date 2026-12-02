
def mark_pending_verification(product):

    if (
        product.get("productValid") is True
        and product.get("isOrganicCertified") is True
        and product.get("certificationStatus") in (
            "UNAVAILABLE", "TIMEOUT"
        )
    ):
        return {"listingStatus": "PENDING_VERIFICATION"}

    return {"listingStatus": "NOT_PUBLISHED"}


if __name__ == "__main__":

    for status in ("UNAVAILABLE", "TIMEOUT"):
        assert mark_pending_verification({
            "productValid": True,
            "isOrganicCertified": True,
            "certificationStatus": status
        }) == {"listingStatus": "PENDING_VERIFICATION"}

    for status in ("INVALID", "VALID"):
        assert mark_pending_verification({
            "productValid": True,
            "isOrganicCertified": True,
            "certificationStatus": status
        }) == {"listingStatus": "NOT_PUBLISHED"}

    print("All 4 pending verification tests passed.")
