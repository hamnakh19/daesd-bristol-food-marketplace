
from datetime import date, timedelta


def update_availability(product):

    stock = product.get("stockQuantity")
    start = product.get("availabilityStartDate")
    end = product.get("availabilityEndDate")

    # Validate stock quantity
    stock_valid = type(stock) is int and stock >= 0

    # Validate seasonal dates
    try:
        start_date = date.fromisoformat(start)
        end_date = date.fromisoformat(end)
        dates_valid = start_date <= end_date
    except (ValueError, TypeError):
        dates_valid = False

    inventory_valid = stock_valid and dates_valid

    # Determine product availability
    if not stock_valid:
        status = "INVALID_STOCK"

    elif not dates_valid:
        status = "INVALID_DATES"

    elif stock == 0:
        status = "OUT_OF_STOCK"

    elif start_date <= date.today() <= end_date:
        status = "AVAILABLE"

    else:
        status = "OUT_OF_SEASON"

    return {
        "inventoryValid": inventory_valid,
        "availabilityStatus": status
    }


# Automated inventory tests
if __name__ == "__main__":

    today = date.today()
    yesterday = today - timedelta(days=1)
    tomorrow = today + timedelta(days=1)
    next_week = today + timedelta(days=7)
    last_week = today - timedelta(days=7)

    valid_inventory = {
        "stockQuantity": 20,
        "availabilityStartDate": yesterday.isoformat(),
        "availabilityEndDate": next_week.isoformat()
    }

    # Test 1: Available product
    assert update_availability(valid_inventory) == {
        "inventoryValid": True,
        "availabilityStatus": "AVAILABLE"
    }

    # Test 2: Out of stock
    assert update_availability({
        **valid_inventory,
        "stockQuantity": 0
    }) == {
        "inventoryValid": True,
        "availabilityStatus": "OUT_OF_STOCK"
    }

    # Test 3: Season has ended
    assert update_availability({
        **valid_inventory,
        "availabilityStartDate": last_week.isoformat(),
        "availabilityEndDate": yesterday.isoformat()
    }) == {
        "inventoryValid": True,
        "availabilityStatus": "OUT_OF_SEASON"
    }

    # Test 4: Negative stock
    assert update_availability({
        **valid_inventory,
        "stockQuantity": -5
    }) == {
        "inventoryValid": False,
        "availabilityStatus": "INVALID_STOCK"
    }

    # Test 5: Reversed seasonal dates
    assert update_availability({
        **valid_inventory,
        "availabilityStartDate": next_week.isoformat(),
        "availabilityEndDate": yesterday.isoformat()
    }) == {
        "inventoryValid": False,
        "availabilityStatus": "INVALID_DATES"
    }

    # Test 6: Season has not started
    assert update_availability({
        **valid_inventory,
        "availabilityStartDate": tomorrow.isoformat()
    }) == {
        "inventoryValid": True,
        "availabilityStatus": "OUT_OF_SEASON"
    }

    # Test 7: Missing stock quantity
    missing_stock = valid_inventory.copy()
    del missing_stock["stockQuantity"]

    assert update_availability(missing_stock) == {
        "inventoryValid": False,
        "availabilityStatus": "INVALID_STOCK"
    }

    # Test 8: Fractional stock quantity
    assert update_availability({
        **valid_inventory,
        "stockQuantity": 2.5
    }) == {
        "inventoryValid": False,
        "availabilityStatus": "INVALID_STOCK"
    }

    # Test 9: Invalid date format
    assert update_availability({
        **valid_inventory,
        "availabilityStartDate": "invalid-date"
    }) == {
        "inventoryValid": False,
        "availabilityStatus": "INVALID_DATES"
    }

    # Test 10: Missing availability date
    missing_date = valid_inventory.copy()
    del missing_date["availabilityEndDate"]

    assert update_availability(missing_date) == {
        "inventoryValid": False,
        "availabilityStatus": "INVALID_DATES"
    }

    # Test 11: Availability starts today
    assert update_availability({
        **valid_inventory,
        "availabilityStartDate": today.isoformat()
    }) == {
        "inventoryValid": True,
        "availabilityStatus": "AVAILABLE"
    }

    # Test 12: Availability ends today
    assert update_availability({
        **valid_inventory,
        "availabilityEndDate": today.isoformat()
    }) == {
        "inventoryValid": True,
        "availabilityStatus": "AVAILABLE"
    }

    print("All 12 inventory management tests passed.")
