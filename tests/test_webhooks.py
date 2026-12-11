"""Unit tests for HMAC webhook verification."""

import unittest

from src.webhooks import sign_payload, verify_webhook


class TestWebhooks(unittest.TestCase):
    def test_accepts_prefixed_and_unprefixed_signatures(self) -> None:
        secret = "whsec_live_12345"
        payload = b'{"event":"order.paid","id":"ord_99"}'
        ts = 1700000000
        sig = sign_payload(secret, ts, payload)
        raw_hex = sig.removeprefix("sha256=")

        self.assertTrue(verify_webhook(secret, sig, ts, payload, now=ts + 10))
        self.assertTrue(verify_webhook(secret, raw_hex, ts, payload, now=ts + 10))

    def test_exact_tolerance_boundary_is_accepted(self) -> None:
        secret = "whsec_boundary"
        payload = b'{"ok":true}'
        ts = 1700000000
        sig = sign_payload(secret, ts, payload)

        self.assertTrue(verify_webhook(secret, sig, ts, payload, now=ts + 300, tolerance_seconds=300))
        self.assertFalse(verify_webhook(secret, sig, ts, payload, now=ts + 301, tolerance_seconds=300))

    def test_rejects_tampered_payload(self) -> None:
        secret = "whsec_tamper"
        ts = 1700000000
        sig = sign_payload(secret, ts, b'{"amount":100}')
        self.assertFalse(verify_webhook(secret, sig, ts, b'{"amount":999}', now=ts + 5))


if __name__ == "__main__":
    unittest.main()
