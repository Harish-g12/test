import unittest
from pathlib import Path
from threading import Thread
from urllib.request import urlopen

from app import create_server


class HomepageTest(unittest.TestCase):
    def test_root_serves_homepage(self):
        with create_server(("127.0.0.1", 0)) as server:
            worker = Thread(target=server.serve_forever)
            worker.start()
            try:
                with urlopen(f"http://127.0.0.1:{server.server_port}/", timeout=5) as response:
                    self.assertEqual(response.status, 200)
                    self.assertEqual(response.headers.get_content_type(), "text/html")
                    self.assertEqual(response.read(), Path("index.html").read_bytes())
            finally:
                server.shutdown()
                worker.join()
