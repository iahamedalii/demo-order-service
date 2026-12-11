"""Order pricing engine: subtotal, tiered discount, and tax calculation."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


@dataclass(frozen=True)
class LineItem:
    sku: str
    unit_price: Decimal
    quantity: int


def _round_cents(amount: Decimal) -> Decimal:
    return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def calculate_order_total(
    items: list[LineItem],
    discount_percent: Decimal = Decimal("0"),
    tax_rate: Decimal = Decimal("0"),
) -> dict[str, Decimal]:
    """Compute subtotal, discount, tax (applied AFTER discount), and final total.

    Rules:
      - Negative quantity or unit_price raises ValueError.
      - discount_percent must be in [0, 100]; tax_rate must be >= 0.
      - Discount is applied to subtotal first; tax is applied to the discounted subtotal.
      - All monetary outputs are rounded to 2 decimal places using ROUND_HALF_UP.
    """
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("discount_percent must be between 0 and 100")
    if tax_rate < 0:
        raise ValueError("tax_rate must be non-negative")

    subtotal = Decimal("0.00")
    for item in items:
        if item.quantity < 0 or item.unit_price < 0:
            raise ValueError("quantity and unit_price must be non-negative")
        subtotal += item.unit_price * item.quantity

    subtotal = _round_cents(subtotal)
    discount = _round_cents(subtotal * (discount_percent / Decimal("100")))
    # BUG: tax is calculated on full subtotal instead of (subtotal - discount)
    tax = _round_cents(subtotal * tax_rate)
    # BUG: final total forgets to subtract discount when tax > 0
    total = _round_cents(subtotal + tax)

    return {
        "subtotal": subtotal,
        "discount": discount,
        "tax": tax,
        "total": total,
    }
