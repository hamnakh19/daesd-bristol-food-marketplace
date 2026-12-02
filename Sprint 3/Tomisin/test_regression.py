"""Independent Sprint 3 regression checks. AI-assisted; offline business logic only."""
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

# Synthetic product data using the existing Camunda Form field identifiers.
PRODUCT = {
    'productName': 'Bristol Apple Juice',
    'productDescription': 'Locally produced apple juice',
    'productCategory': 'other',
    'productPrice': 3.5, 'stockQuantity': 50,
    'farmOrigin': 'Bristol',
    'availabilityStartDate': '2026-11-01',
    'availabilityEndDate': '2026-12-31',
    'allergenInformation': 'None declared',
    'isOrganicCertified': False,
}
DATES = {'availabilityStartDate': '2026-11-01', 'availabilityEndDate': '2026-12-31'}

class FixedDate(date):
    @classmethod
    def today(cls):
        return cls(2026, 12, 2)

class RegressionTests(unittest.TestCase):
    def availability(self, **changes):
        with patch.object(inventory, 'date', FixedDate):
            return inventory.update_availability({**DATES, 'stockQuantity': 50, **changes})

    def test_TC01_missing_allergen_service(self):
        # Required control: applicable missing allergen information must be rejected.
        self.assertTrue(validate_product(PRODUCT)['productValid'])
        missing = PRODUCT.copy()
        del missing['allergenInformation']
        self.assertFalse(validate_product(missing)['productValid'])
        for value in ('', '   ', None, 123, 'A' * 501):
            with self.subTest(allergens=value):
                self.assertFalse(validate_product({**PRODUCT, 'allergenInformation': value})['productValid'])
        for value in ('Milk', 'A' * 500):
            with self.subTest(allergens=value):
                self.assertTrue(validate_product({**PRODUCT, 'allergenInformation': value})['productValid'])

    def test_TC03_invalid_certification(self):
        result = verify_certification({'organicCertificationNumber': 'ORG-002'})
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
        # Inject the worker's simulated response; no live message delivery tested.
        result = {'certificationStatus': 'UNAVAILABLE'}
        product = {**result, 'productValid': True, 'isOrganicCertified': True}
        self.assertEqual(result['certificationStatus'], 'UNAVAILABLE')
        self.assertEqual(mark_pending_verification(product)['listingStatus'], 'PENDING_VERIFICATION')
        self.assertEqual(publish_product(product)['listingStatus'], 'NOT_PUBLISHED')

    def test_TC09_repeatable_validation(self):
        self.assertTrue(validate_product(PRODUCT)['productValid'])
        self.assertEqual(validate_product({**PRODUCT, 'producerId': 'A'}), validate_product({**PRODUCT, 'producerId': 'B'}))

    def test_TC12_nonorganic_publication_decision(self):
        result = validate_product(PRODUCT)
        self.assertTrue(result['productValid'])
        self.assertEqual(publish_product({**result, 'isOrganicCertified': False})['listingStatus'], 'PUBLISHED')

    def test_TC13_organic_publication_decision(self):
        result = verify_certification({'organicCertificationNumber': 'ORG-001'})
        self.assertEqual(result['certificationStatus'], 'VALID')
        self.assertEqual(publish_product({**validate_product(PRODUCT), **result, 'isOrganicCertified': True})['listingStatus'], 'PUBLISHED')

    def test_TC14_invalid_prices(self):
        for price in (-3.5, 0, None, True, '3.50', float('inf'), float('nan')):
            with self.subTest(price=price):
                self.assertFalse(validate_product({**PRODUCT, 'productPrice': price})['productValid'])

    def test_TC15_corrected_input(self):
        self.assertFalse(validate_product({**PRODUCT, 'productPrice': -1})['productValid'])
        self.assertTrue(validate_product(PRODUCT)['productValid'])

    def test_TC16_timeout_decision_only(self):
        # This checks the downstream decision, not the Camunda timer.
        product = {**validate_product(PRODUCT), 'isOrganicCertified': True,
                   'certificationStatus': 'TIMEOUT'}
        self.assertEqual(mark_pending_verification(product)['listingStatus'], 'PENDING_VERIFICATION')
        self.assertEqual(publish_product(product)['listingStatus'], 'NOT_PUBLISHED')

    def test_TC05_season_boundaries(self):
        for changes in ({'availabilityStartDate': '2026-12-02'},
                        {'availabilityEndDate': '2026-12-02'}):
            with self.subTest(changes=changes):
                self.assertEqual(self.availability(**changes)['availabilityStatus'], 'AVAILABLE')

if __name__ == '__main__':
    unittest.main(argv=[sys.argv[0]], verbosity=2)
