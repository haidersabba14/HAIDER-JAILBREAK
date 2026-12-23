import importlib.util
import json
import pathlib
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen

MODULE_PATH = pathlib.Path(__file__).parents[1] / "bridge" / "haider_bridge.py"
SPEC = importlib.util.spec_from_file_location("haider_bridge", MODULE_PATH)
bridge = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bridge)


class BridgeApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), bridge.BridgeHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def test_health(self):
        with urlopen(self.base + "/health") as response:
            data = json.load(response)
        self.assertTrue(data["ok"])
        self.assertEqual(data["service"], "haider-ps4-bridge")

    def test_status_is_explicitly_disconnected_and_read_only(self):
        with urlopen(self.base + "/api/v1/status") as response:
            data = json.load(response)
        self.assertEqual(data["connection_state"], "not_connected")
        self.assertIsNone(data["device"])
        self.assertTrue(data["capabilities"]["read_only_status"])
        self.assertFalse(data["capabilities"]["file_transfer"])
        self.assertFalse(data["capabilities"]["exploit_execution"])

    def test_unknown_route_is_404(self):
        with self.assertRaises(HTTPError) as caught:
            urlopen(self.base + "/unknown")
        self.assertEqual(caught.exception.code, 404)

    def test_mutating_method_is_rejected(self):
        request = Request(self.base + "/api/v1/status", data=b"{}", method="POST")
        with self.assertRaises(HTTPError) as caught:
            urlopen(request)
        self.assertEqual(caught.exception.code, 405)


if __name__ == "__main__":
    unittest.main()
