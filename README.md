# demo-order-service

Lightweight Python order-processing microservice built to showcase **3x Planner Fan-Out** on the Cloud-Native AI Coding Harness.

## Modules
- `src/pricing.py` — Order subtotal, tiered discount, and sales tax calculation.
- `src/inventory.py` — SKU stock reservation, fulfillment, and cancellation release.
- `src/webhooks.py` — HMAC-SHA256 webhook signature and replay-window verification.

## Run Tests
```bash
pytest -q
```
