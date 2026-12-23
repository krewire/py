import unittest

from krewire.bridge import error_envelope, extract_bearer_token, read_bridge_context


class BridgeTest(unittest.TestCase):
    def test_read_bridge_context(self) -> None:
        ctx = read_bridge_context(
            {"KRW_ENV": "production", "KRW_DEBUG": "1", "KRW_AUTH_URL": "https://auth.krewire.com"},
            request_id="req-42",
        )
        self.assertEqual(ctx.env, "production")
        self.assertTrue(ctx.debug)
        self.assertEqual(ctx.auth_url, "https://auth.krewire.com")
        self.assertEqual(ctx.request_id, "req-42")

    def test_extract_bearer_token(self) -> None:
        self.assertEqual(extract_bearer_token("Bearer tok_123"), "tok_123")
        self.assertEqual(extract_bearer_token("bearer   tok_abc "), "tok_abc")
        self.assertEqual(extract_bearer_token("Basic abc"), "")
        self.assertEqual(extract_bearer_token(None), "")

    def test_error_envelope(self) -> None:
        self.assertEqual(
            error_envelope("UNAUTHORIZED", "missing token", "req-1"),
            {"error": {"code": "UNAUTHORIZED", "message": "missing token", "request_id": "req-1"}},
        )


if __name__ == "__main__":
    unittest.main()
