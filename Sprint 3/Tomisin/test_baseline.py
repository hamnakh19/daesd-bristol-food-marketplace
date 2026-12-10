
import argparse
import sys
import unittest
from pathlib import Path
from datetime import date
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

parser = argparse.ArgumentParser()
parser.add_argument('source', type=Path, help='Folder containing the five business logic modules')
args = parser.parse_args()
sys.path.insert(0, str(args.source.resolve()))
# Existing modules print demonstration outputs when imported.
with redirect_stdout(StringIO()):
    from validateProduct import validate_product
    from verify_certification import verify_certification
    from publishProduct import publish_product
    from pending_verification import mark_pending_verification
    import inventory_management as inventory

PRODUCT = {'productName': 'Bristol Apple Juice', 'productPrice': 3.5, 'stockQuantity': 50}
DATES = {'availabilityStartDate': '2026-11-01', 'availabilityEndDate': '2026-12-31'}

class FixedDate(date):
    @classmethod
    def today(cls):
        return cls(2026, 12, 2)

class BaselineTests(unittest.TestCase):
    def availability(self, **changes):
        with patch.object(inventory, 'date', FixedDate):
            return inventory.update_availability({**DATES, 'stockQuantity': 50, **changes})

    def test_TC01_missing_allergen_service(self):
        # Required control: applicable missing allergen information must be rejected.
        self.assertFalse(
            validate_product(PRODUCT)['productValid']
            ) # checks whether the validation decision is false, indicating that the product should not pass validation.

    def test_TC03_invalid_certification(self):
        result = verify_certification({'verificationResult': 'INVALID'})
        self.assertEqual(result['certificationStatus'], 'INVALID')
        self.assertEqual(publish_product({**result, 'productValid': True, 'isOrganicCertified': True})['listingStatus'], 'NOT_PUBLISHED')

    def test_TC04_zero_stock(self):
        self.assertEqual(self.availability(stockQuantity=0), {'inventoryValid': True, 'availabilityStatus': 'OUT_OF_STOCK'})

    def test_TC05_positive_stock_in_season(self):
        self.assertEqual(self.availability(), {'inventoryValid': True, 'availabilityStatus': 'AVAILABLE'})

    def test_TC06_positive_stock_outside_season(self):
        self.assertEqual(self.availability(availabilityStartDate='2026-09-01', availabilityEndDate='2026-11-30'), {'inventoryValid': True, 'availabilityStatus': 'OUT_OF_SEASON'})

    def test_TC07_invalid_inventory(self):
        for changes, status in [({'stockQuantity': -1}, 'INVALID_STOCK'), ({'availabilityStartDate': '2027-01-01'}, 'INVALID_DATES'), ({'availabilityEndDate': None}, 'INVALID_DATES')]:
            with self.subTest(changes=changes):
                self.assertEqual(self.availability(**changes), {'inventoryValid': False, 'availabilityStatus': status})

    def test_TC08_unavailable_certification(self):
        result = verify_certification({'verificationResult': 'UNAVAILABLE'})
        product = {**result, 'productValid': True, 'isOrganicCertified': True}
        self.assertEqual(result['certificationStatus'], 'UNAVAILABLE')
        self.assertEqual(mark_pending_verification(product)['listingStatus'], 'PENDING_VERIFICATION')
        self.assertEqual(publish_product(product)['listingStatus'], 'NOT_PUBLISHED')

    def test_TC09_repeatable_validation(self):
        self.assertEqual(validate_product({**PRODUCT, 'producerId': 'A'}), validate_product({**PRODUCT, 'producerId': 'B'}))

    def test_TC12_nonorganic_publication_decision(self):
        result = validate_product(PRODUCT)
        self.assertTrue(result['productValid'])
        self.assertEqual(publish_product({**result, 'isOrganicCertified': False})['listingStatus'], 'PUBLISHED')

    def test_TC13_organic_publication_decision(self):
        result = verify_certification({'verificationResult': 'VALID'})
        self.assertEqual(result['certificationStatus'], 'VALID')
        self.assertEqual(publish_product({**validate_product(PRODUCT), **result, 'isOrganicCertified': True})['listingStatus'], 'PUBLISHED')

    def test_TC14_invalid_prices(self):
        for price in (-3.5, 0, None):
            with self.subTest(price=price):
                self.assertFalse(validate_product({**PRODUCT, 'productPrice': price})['productValid'])

    def test_TC15_corrected_input(self):
        self.assertFalse(validate_product({**PRODUCT, 'productPrice': -1})['productValid'])
        self.assertTrue(validate_product(PRODUCT)['productValid'])

if __name__ == '__main__':
    unittest.main(argv=[sys.argv[0]], verbosity=2)
