import importlib
import unittest

from app import Application
from cache import MemoryCache
from config import load_config
from data import MemoryRepository
from infra import diff_state
from messaging import EventBus
from observability import HealthRegistry, MetricCounter
from runtime import topo_sort
from testing import FakeClock
from tui import strip_ansi
from ui import render_element
from util import Money, paginate, slugify


class PolyglotModulesTest(unittest.TestCase):
    def test_util_config_cache(self) -> None:
        self.assertEqual(slugify("Hello Krewire! "), "hello-krewire")
        self.assertEqual(paginate([1, 2, 3], 2, 2)["items"], [3])
        self.assertEqual(Money(10, "USD").add(Money(5, "USD")).amount_minor, 15)
        cfg = load_config({"port": 8080, "debug": False}, env={"KRW_PORT": "9090", "KRW_DEBUG": "true"})
        self.assertEqual(cfg, {"port": 9090, "debug": True})
        clk = FakeClock(10.0)
        cache = MemoryCache(clock=clk.now)
        cache.set("k", "v", ttl=5.0)
        self.assertEqual(cache.get("k"), "v")
        clk.advance(5.0)
        self.assertIsNone(cache.get("k"))

    def test_async_data_messaging_obs(self) -> None:
        async_mod = importlib.import_module("async")
        attempts = {"n": 0}
        def flaky():
            attempts["n"] += 1
            if attempts["n"] < 2:
                raise RuntimeError("transient")
            return "ok"
        self.assertEqual(async_mod.retry(2, flaky), "ok")
        repo = MemoryRepository()
        repo.put("1", "alpha")
        self.assertEqual(repo.get("1"), "alpha")
        seen: list[object] = []
        bus = EventBus()
        bus.subscribe("x", seen.append)
        bus.publish("x", 1)
        self.assertEqual(seen, [1])
        h = HealthRegistry()
        h.record("db", True)
        self.assertTrue(h.report()["ok"])
        self.assertEqual(MetricCounter().inc("req"), 1)

    def test_infra_runtime_tui_ui_app(self) -> None:
        self.assertEqual(diff_state(["a", "b"], ["b", "c"]), [("a", "create"), ("b", "noop"), ("c", "delete")])
        self.assertEqual(topo_sort({"app": ["core"], "core": []}), ["core", "app"])
        self.assertEqual(strip_ansi("\x1b[32mok\x1b[0m"), "ok")
        self.assertEqual(render_element("span", "<a>"), "<span>&lt;a&gt;</span>")
        app = Application("demo")
        app.register("http")
        app.boot()
        self.assertEqual(app.state, "booted")
        app.shutdown()
        self.assertEqual(app.state, "stopped")


if __name__ == "__main__":
    unittest.main()
