import json
import unittest

from web.middleware import RequestAdapter, WSGIBridgeMiddleware


class WebAdapterTest(unittest.TestCase):
    def test_request_adapter_extracts_context_and_token(self) -> None:
        ctx, tok = RequestAdapter.from_headers(
            {"Authorization": "Bearer tok_py", "X-Request-Id": "req-web-1"},
            environ={"KRW_ENV": "staging", "KRW_DEBUG": "1"},
        )
        self.assertEqual(ctx.env, "staging")
        self.assertTrue(ctx.debug)
        self.assertEqual(ctx.request_id, "req-web-1")
        self.assertEqual(tok, "tok_py")

    def test_wsgi_middleware_enforces_optional_auth(self) -> None:
        def ok_app(env, start_resp):
            start_resp("200 OK", [("Content-Type", "text/plain")])
            return [env["krewire.token"].encode("utf-8")]

        mw = WSGIBridgeMiddleware(ok_app, require_auth=True)
        captured = {}

        def start_resp(status, headers):
            captured["status"] = status

        resp = b"".join(mw({"HTTP_X_REQUEST_ID": "req-401"}, start_resp))
        self.assertEqual(captured["status"], "401 Unauthorized")
        self.assertEqual(json.loads(resp)["error"]["code"], "UNAUTHORIZED")

        resp_ok = b"".join(mw({"HTTP_AUTHORIZATION": "Bearer tok_ok"}, start_resp))
        self.assertEqual(captured["status"], "200 OK")
        self.assertEqual(resp_ok, b"tok_ok")


if __name__ == "__main__":
    unittest.main()
