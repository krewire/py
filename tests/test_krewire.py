import unittest

from krewire.config import expand_config_secrets
from krewire.env import require_env, resolve_secret_refs
from krewire.errors import ErrorCode, KrewireError
from krewire.log import Logger
from krewire.mcp import McpClient
from krewire.security import safe_path, safe_url
from krewire.validation import email, in_range, max_length, min_length, require_non_empty
from krewire.web import HttpClient


class KrewirePyTests(unittest.TestCase):
    def test_errors_and_env(self) -> None:
        err = KrewireError(ErrorCode.NOT_FOUND, "missing", metadata={"id": "1"})
        self.assertEqual(err.to_dict()["code"], "NOT_FOUND")
        self.assertEqual(resolve_secret_refs("Bearer ${env:TOK}", {"TOK": "xyz"}), "Bearer xyz")
        with self.assertRaises(KrewireError):
            require_env("MISSING", {})

    def test_logger(self) -> None:
        lines: list[str] = []
        log = Logger(level="info", service="worker", sink=lines.append)
        log.debug("skip")
        log.info("ready", port=8000)
        self.assertEqual(len(lines), 1)
        self.assertIn('"service": "worker"', lines[0])

    def test_security(self) -> None:
        p = safe_path("/tmp/ws", "sub/a.txt")
        self.assertTrue(str(p).endswith("sub/a.txt"))
        with self.assertRaises(KrewireError):
            safe_path("/tmp/ws", "../etc/passwd")
        with self.assertRaises(KrewireError):
            safe_url("http://127.0.0.1:8080")
        self.assertEqual(safe_url("https://pkg.krewire.com/core/errors"), "https://pkg.krewire.com/core/errors")

    def test_config_and_validation(self) -> None:
        expanded = expand_config_secrets(
            {"auth": {"token": "Bearer ${env:TOK}"}, "hosts": ["${env:HOST}"], "retries": 3},
            {"TOK": "xyz", "HOST": "api.example.com"},
        )
        self.assertEqual(expanded["auth"]["token"], "Bearer xyz")
        self.assertEqual(expanded["hosts"], ["api.example.com"])
        self.assertEqual(expanded["retries"], 3)

        self.assertEqual(require_non_empty("name", "  ada  "), "ada")
        min_length("pw", "secret", 4)
        max_length("code", "abc", 3)
        email("email", "ada@example.com")
        in_range("port", 8080, 1, 65535)
        with self.assertRaises(KrewireError):
            require_non_empty("name", "   ")
        with self.assertRaises(KrewireError):
            email("email", "bad-email")
        with self.assertRaises(KrewireError):
            in_range("port", 0, 1, 65535)

    def test_http_and_mcp_client(self) -> None:
        import json
        import threading
        from http.server import BaseHTTPRequestHandler, HTTPServer

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self) -> None:
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"ok": True}).encode("utf-8"))

            def do_POST(self) -> None:
                length = int(self.headers.get("Content-Length", "0"))
                req = json.loads(self.rfile.read(length).decode("utf-8"))
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                body = {"jsonrpc": "2.0", "id": req["id"], "result": {"tools": [{"name": "ping"}]}}
                self.wfile.write(json.dumps(body).encode("utf-8"))

            def log_message(self, format: str, *args: object) -> None:
                pass

        server = HTTPServer(("127.0.0.1", 0), Handler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            strict = HttpClient()
            with self.assertRaises(KrewireError):
                strict.get_json(f"http://127.0.0.1:{port}/health")

            local = HttpClient(allow_private=True)
            self.assertEqual(local.get_json(f"http://127.0.0.1:{port}/health"), {"ok": True})

            mcp = McpClient(f"http://127.0.0.1:{port}/mcp", client=local)
            self.assertEqual(mcp.list_tools(), [{"name": "ping"}])
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
