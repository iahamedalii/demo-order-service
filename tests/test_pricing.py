"""Unit tests for order pricing engine."""

import unittest
from decimal import Decimal

from src.pricing import LineItem, calculate_order_total


class TestPricing(unittest.TestCase):
    def test_tax_applied_after_discount(self) -> None:
        items = [
            LineItem(sku="WIDGET", unit_price=Decimal("50.00"), quantity=2),
            LineItem(sku="CABLE", unit_price=Decimal("25.00"), quantity=2),
        ]
        # subtotal = 150.00, 20% discount = 30.00, taxable = 120.00, 10% tax = 12.00, total = 132.00
        result = calculate_order_total(
            items, discount_percent=Decimal("20"), tax_rate=Decimal("0.10")
        )
        self.assertEqual(result["subtotal"], Decimal("150.00"))
        self.assertEqual(result["discount"], Decimal("30.00"))
        self.assertEqual(result["tax"], Decimal("12.00"))
        self.assertEqual(result["total"], Decimal("132.00"))

    def test_zero_tax_still_applies_discount(self) -> None:
        items = [LineItem(sku="BOOK", unit_price=Decimal("19.99"), quantity=1)]
        result = calculate_order_total(
            items, discount_percent=Decimal("10"), tax_rate=Decimal("0")
        )
        self.assertEqual(result["discount"], Decimal("2.00"))
        self.assertEqual(result["total"], Decimal("17.99"))

    def test_rejects_invalid_inputs(self) -> None:
        with self.assertRaises(ValueError):
            calculate_order_total(
                [LineItem(sku="BAD", unit_price=Decimal("10.00"), quantity=-1)]
            )


if __name__ == "__main__":
    unittest.main()
