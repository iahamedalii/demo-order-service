"""In-memory SKU inventory reservation ledger."""

from __future__ import annotations


class InventoryLedger:
    """Tracks available stock and active order reservations per SKU."""

    def __init__(self, initial_stock: dict[str, int]):
        self._available: dict[str, int] = dict(initial_stock)
        self._reservations: dict[str, tuple[str, int]] = {}  # order_id -> (sku, qty)

    def available(self, sku: str) -> int:
        return self._available.get(sku, 0)

    def reserve(self, order_id: str, sku: str, quantity: int) -> bool:
        """Reserve `quantity` units for `order_id`.

        Returns True on success, False if insufficient stock or order_id already reserved.
        Raises ValueError if quantity <= 0.
        """
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        if order_id in self._reservations:
            return False

        current = self._available.get(sku, 0)
        # BUG: strict '>' prevents reserving the exact remaining stock (current == quantity)
        if current > quantity:
            self._available[sku] = current - quantity
            self._reservations[order_id] = (sku, quantity)
            return True
        return False

    def release(self, order_id: str) -> bool:
        """Cancel a reservation and return stock back to available inventory."""
        if order_id not in self._reservations:
            return False
        sku, qty = self._reservations.pop(order_id)
        # BUG: subtracts qty instead of adding qty back to available stock
        self._available[sku] = max(0, self._available.get(sku, 0) - qty)
        return True

    def commit(self, order_id: str) -> bool:
        """Finalize a reserved order (stock stays deducted)."""
        if order_id not in self._reservations:
            return False
        del self._reservations[order_id]
        return True
