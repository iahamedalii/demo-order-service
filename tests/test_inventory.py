"""Unit tests for inventory reservation ledger."""

import unittest

from src.inventory import InventoryLedger


class TestInventoryLedger(unittest.TestCase):
    def test_reserve_exact_remaining_stock(self) -> None:
        ledger = InventoryLedger({"GPU-4090": 3})
        self.assertTrue(ledger.reserve("ord-1", "GPU-4090", 3))
        self.assertEqual(ledger.available("GPU-4090"), 0)
        self.assertFalse(ledger.reserve("ord-2", "GPU-4090", 1))

    def test_release_restores_reserved_stock(self) -> None:
        ledger = InventoryLedger({"SSD-2TB": 5})
        self.assertTrue(ledger.reserve("ord-10", "SSD-2TB", 2))
        self.assertEqual(ledger.available("SSD-2TB"), 3)
        self.assertTrue(ledger.release("ord-10"))
        self.assertEqual(ledger.available("SSD-2TB"), 5)
        self.assertFalse(ledger.release("ord-10"))

    def test_commit_keeps_stock_deducted(self) -> None:
        ledger = InventoryLedger({"RAM-32G": 4})
        self.assertTrue(ledger.reserve("ord-20", "RAM-32G", 2))
        self.assertTrue(ledger.commit("ord-20"))
        self.assertEqual(ledger.available("RAM-32G"), 2)
        self.assertFalse(ledger.release("ord-20"))


if __name__ == "__main__":
    unittest.main()
