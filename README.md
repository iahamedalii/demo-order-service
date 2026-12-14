# demo-order-service

> **Intentional Benchmark Repository** for [**Cloud-Native AI Coding Harness**](https://github.com/iahamedalii/CloudNativeAIHarness).  
> This repository contains deliberately seeded defects across three independent Python modules to demonstrate **3x Planner Fan-Out**, parallel Docker sandbox execution, automated `pytest` verification, and unified patch merging.

## Seeded Problems

| Module | Test Suite | Seeded Defects |
| --- | --- | --- |
| `src/pricing.py` | `tests/test_pricing.py` | Calculates sales tax on the pre-discount subtotal instead of `(subtotal - discount)`, and omits subtracting the discount from the final total. |
| `src/inventory.py` | `tests/test_inventory.py` | Uses strict `>` so reserving the exact remaining stock fails; `release()` subtracts stock instead of restoring it to available inventory. |
| `src/webhooks.py` | `tests/test_webhooks.py` | Rejects timestamps on the exact replay tolerance boundary (`>=` instead of `>`), does not strip optional `sha256=` prefix, and uses `==` instead of constant-time `hmac.compare_digest`. |

## Try It in Cloud-Native AI Coding Harness

1. Open **New Task** → **GitHub URL / Sample**.
2. **Repository URL:** `https://github.com/iahamedalii/demo-order-service`
3. **Test Command:** *(leave blank — auto-detects `pytest -q`)*
4. **Planner Fan-Out:** Enable **`3`** subtasks.
5. **Agent Prompt:**
   ```text
   Fix tax/discount calculation in src/pricing.py, exact stock reservation and release in src/inventory.py, and sha256 prefix handling, constant-time comparison, and tolerance boundary in src/webhooks.py so all unit tests pass.
   ```

## Local Baseline Check
```bash
pytest -q
# Expected baseline: 6 failed, 3 passed (before autonomous agents patch all 3 modules)
```
