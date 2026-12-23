import unittest

from ai.client import AgentBridge


class AiBridgeTest(unittest.TestCase):
    def test_payload_builders(self) -> None:
        bridge = AgentBridge()
        guard = bridge.build_guard_payload("apps/api", strict=True)
        self.assertEqual(guard["name"], "krew_guard")
        self.assertTrue(guard["arguments"]["strict"])

        docs = bridge.build_search_docs_payload("polyglot", locale="id")
        self.assertEqual(docs["name"], "search_docs")
        self.assertEqual(docs["arguments"]["locale"], "id")


if __name__ == "__main__":
    unittest.main()
