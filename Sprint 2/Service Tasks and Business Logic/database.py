
import sqlite3
from pathlib import Path
from contextlib import closing

from validateProduct import validate_product
from publishProduct import publish_product
from inventory_management import update_availability


# Store the database alongside the Python implementation
DB_PATH = Path(__file__).resolve().parent / "marketplace.db"


def initialise_database():
    """Create the products table if it does not exist."""

    with closing(sqlite3.connect(DB_PATH)) as connection:
        with connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    product_name TEXT NOT NULL UNIQUE COLLATE NOCASE,
                    product_description TEXT,
                    category TEXT,
                    price REAL NOT NULL CHECK (price > 0),
                    stock_quantity INTEGER NOT NULL CHECK (stock_quantity >= 0),
                    farm_origin TEXT,
                    allergen_information TEXT NOT NULL,
                    is_organic_certified INTEGER NOT NULL,
                    certification_status TEXT,
                    listing_status TEXT NOT NULL,
                    availability_start TEXT,
                    availability_end TEXT,
                    availability_status TEXT,
                    updated_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """)


def save_product(product):
    """Persist a successfully validated and published product."""

    if not validate_product(product)["productValid"]:
        raise ValueError("Invalid product")

    if publish_product(product)["listingStatus"] != "PUBLISHED":
        raise ValueError("Product cannot be published")

    initialise_database()

    availability = update_availability(product)

    with closing(sqlite3.connect(DB_PATH)) as connection:
        with connection:
            connection.execute("""
                INSERT INTO products (
                    product_name,
                    product_description,
                    category,
                    price,
                    stock_quantity,
                    farm_origin,
                    allergen_information,
                    is_organic_certified,
                    certification_status,
                    listing_status,
                    availability_start,
                    availability_end,
                    availability_status
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(product_name) DO NOTHING
            """, (
                product["productName"].strip(),
                product.get("productDescription"),
                product.get("category"),
                product["productPrice"],
                product["stockQuantity"],
                product.get("farmOrigin"),
                product["allergenInformation"],
                int(product["isOrganicCertified"]),
                product.get("certificationStatus"),
                "PUBLISHED",
                product.get("availabilityStartDate"),
                product.get("availabilityEndDate"),
                availability["availabilityStatus"]
                if availability["inventoryValid"] else None
            ))

    return get_product(product["productName"])["product_id"]


def get_product(product_name):
    """Retrieve a stored product by its name."""

    initialise_database()

    with closing(sqlite3.connect(DB_PATH)) as connection:
        connection.row_factory = sqlite3.Row

        product = connection.execute("""
            SELECT * FROM products
            WHERE product_name = ?
        """, (product_name.strip(),)).fetchone()

        return dict(product) if product else None


def update_inventory(product):
    """Update inventory for an existing published product."""

    availability = update_availability(product)

    if not availability["inventoryValid"]:
        raise ValueError("Invalid inventory update")

    product_name = product.get("productName")

    if not isinstance(product_name, str) or not product_name.strip():
        raise ValueError("Product name is required")

    initialise_database()

    with closing(sqlite3.connect(DB_PATH)) as connection:
        with connection:
            cursor = connection.execute("""
                UPDATE products
                SET stock_quantity = ?,
                    availability_start = ?,
                    availability_end = ?,
                    availability_status = ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE product_name = ?
            """, (
                product["stockQuantity"],
                product["availabilityStartDate"],
                product["availabilityEndDate"],
                availability["availabilityStatus"],
                product_name.strip()
            ))

            if cursor.rowcount == 0:
                raise ValueError("Published product not found")

    return get_product(product_name)


if __name__ == "__main__":
    initialise_database()
    print("Database initialised successfully.")
    print("Database location:", DB_PATH)
