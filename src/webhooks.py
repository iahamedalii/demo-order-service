"""HMAC-SHA256 webhook signature and replay-window verification."""

from __future__ import annotations

import hashlib
import hmac


def sign_payload(secret: str, timestamp: int, payload: bytes) -> str:
    """Compute canonical `sha256=<hex>` signature over `<timestamp>.<payload>`."""
    message = f"{timestamp}.".encode("utf-8") + payload
    digest = hmac.new(secret.encode("utf-8"), message, hashlib.sha256).hexdigest()
    return f"sha256={digest}"


def verify_webhook(
    secret: str,
    signature_header: str,
    timestamp: int,
    payload: bytes,
    now: int,
    tolerance_seconds: int = 300,
) -> bool:
    """Verify webhook HMAC-SHA256 signature and replay tolerance window.

    Rules:
      - Reject if abs(now - timestamp) > tolerance_seconds.
      - Accept signature_header with or without leading 'sha256=' prefix.
      - Use constant-time comparison (hmac.compare_digest).
    """
    # BUG: rejects exact boundary (abs == tolerance_seconds) instead of strictly '>'
    if abs(now - timestamp) >= tolerance_seconds:
        return False

    expected_full = sign_payload(secret, timestamp, payload)
    expected_hex = expected_full.removeprefix("sha256=")

    # BUG: does not strip optional 'sha256=' prefix and compares against raw hex directly
    return signature_header.strip() == expected_hex
