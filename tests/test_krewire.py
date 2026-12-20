import unittest

from krewire.env import require_env, resolve_secret_refs
from krewire.errors import ErrorCode, KrewireError
from krewire.log import Logger
from krewire.security import safe_path, safe_url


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


if __name__ == "__main__":
    unittest.main()
