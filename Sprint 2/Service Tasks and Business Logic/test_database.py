
from datetime import date, timedelta
from tempfile import TemporaryDirectory
from pathlib import Path

import database


with TemporaryDirectory() as folder:
    database.DB_PATH = Path(folder) / "test_marketplace.db"

    today = date.today()

    product = {
        "productName": "Fresh Tomatoes",
        "productDescription": "Locally grown fresh tomatoes",
        "category": "Vegetables",
        "productPrice": 2.50,
        "stockQuantity": 35,
        "farmOrigin": "Bristol",
        "allergenInformation": "None",
        "isOrganicCertified": False,
        "productValid": True,
        "availabilityStartDate": today.isoformat(),
        "availabilityEndDate": (
            today + timedelta(days=30)
        ).isoformat()
    }

    # Test 1: Store a published product
    product_id = database.save_product(product)
    assert product_id > 0
    print("PASS: Product stored successfully")

    # Test 2: Retrieve the stored product
    saved = database.get_product("Fresh Tomatoes")
    assert saved["stock_quantity"] == 35
    assert saved["listing_status"] == "PUBLISHED"
    print("PASS: Product retrieved successfully")

    # Test 3: Update existing inventory
    updated = database.update_inventory({
        **product,
        "stockQuantity": 15
    })
    assert updated["stock_quantity"] == 15
    print("PASS: Inventory updated successfully")

    # Test 4: Verify persistent data
    saved = database.get_product("Fresh Tomatoes")
    assert saved["stock_quantity"] == 15
    print("PASS: Updated data persisted successfully")

    # Test 5: Reject invalid inventory
    try:
        database.update_inventory({
            **product,
            "stockQuantity": -5
        })
    except ValueError:
        print("PASS: Invalid inventory rejected")
    else:
        raise AssertionError("Invalid inventory accepted")

    # Test 6: Reject unknown products
    try:
        database.update_inventory({
            **product,
            "productName": "Unknown Product"
        })
    except ValueError:
        print("PASS: Unknown product rejected")
    else:
        raise AssertionError("Unknown product accepted")

    print("\nAll 6 database tests passed.")
