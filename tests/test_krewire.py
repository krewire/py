import unittest

from krewire.config import expand_config_secrets
from krewire.env import require_env, resolve_secret_refs
from krewire.errors import ErrorCode, KrewireError
from krewire.log import Logger
from krewire.security import safe_path, safe_url
from krewire.validation import email, in_range, max_length, min_length, require_non_empty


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


if __name__ == "__main__":
    unittest.main()
