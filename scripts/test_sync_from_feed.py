"""Офлайн-проверки ночной сверки. Запуск из корня: python scripts/test_sync_from_feed.py"""

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError, URLError

if __package__:
    from . import sync_from_feed as sync
else:
    import sync_from_feed as sync


def response(data):
    stream = io.BytesIO(data)
    stream.status = 200
    stream.headers = {}
    return stream


class SyncTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        codes = [f"LC{i:04d}" for i in range(sync.MIN_PRODUCTS)]
        graph = [{"@type": "Organization", "@id": "#brand"}]
        graph.extend({"@type": "Product", "@id": "#" + c, "sku": c} for c in codes)
        cls.sources = {
            sync.FEED_URL: json.dumps({"@graph": graph}).encode(),
            sync.LLMS_URL: b"Vargov Design\n" * 100,
            sync.PRODUCTS_URL: b"\n".join(
                json.dumps({"code": c, "text": {"en": {"type": "Lamp"}}}).encode()
                for c in codes
            ),
        }

    def assert_failure(self, url, error, expected, attempts=1):
        def open_mock(request, **kwargs):
            if request.full_url == url:
                if isinstance(error, Exception):
                    raise error
                return response(error)
            return response(self.sources[request.full_url])

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            # Успешная обработка первых двух файлов изменила бы это содержимое.
            original = {
                "references/catalog.jsonld": b'{"@graph":[]}',
                "references/organization.jsonld": b'{"@graph":[]}',
                "references/vargov.ru-llms.txt": b"old mirror",
                "datasets/products.json": b"[]",
            }
            for name, data in original.items():
                (root / name).parent.mkdir(exist_ok=True)
                (root / name).write_bytes(data)
            with (
                patch.object(sync, "KB", root),
                patch.object(sys, "argv", ["sync_from_feed.py"]),
                patch("urllib.request.urlopen", side_effect=open_mock) as get,
                patch("time.sleep") as sleep,
                redirect_stderr(io.StringIO()),
                redirect_stdout(io.StringIO()),
            ):
                result = sync.main()
            actual = {
                p.relative_to(root).as_posix(): p.read_bytes()
                for p in root.rglob("*") if p.is_file()
            }
            self.assertEqual(actual, original)
            self.assertEqual(result, expected)
            self.assertEqual(sum(c.args[0].full_url == url for c in get.call_args_list), attempts)
            self.assertEqual(sleep.call_count, attempts - 1)

    def test_timeout_at_each_source(self):
        for url in self.sources:
            with self.subTest(url=url):
                self.assert_failure(url, URLError(TimeoutError("timed out")), 75, 2)

    def test_http_errors(self):
        for status, expected, attempts in [(403, 1, 1), (429, 1, 1), (503, 75, 2)]:
            with self.subTest(status=status):
                error = HTTPError(sync.FEED_URL, status, "error", {}, None)
                self.assert_failure(sync.FEED_URL, error, expected, attempts)

    def test_bad_data_never_triggers_network_retry(self):
        for url in self.sources:
            for data in (b"", b"invalid"):
                with self.subTest(url=url, data=data):
                    self.assert_failure(url, data, 1)

    def test_incomplete_json(self):
        self.assert_failure(sync.FEED_URL, b'{"@graph":[]}', 1)
        self.assert_failure(sync.PRODUCTS_URL, b'{"code":"LC0001","text":{}}', 1)

    def test_retry_recovers(self):
        replies = [URLError(TimeoutError()), response(b"complete")]
        with (
            patch("urllib.request.urlopen", side_effect=replies) as get,
            patch("time.sleep") as sleep,
            redirect_stderr(io.StringIO()),
        ):
            self.assertEqual(sync.fetch(sync.FEED_URL, pause=7), b"complete")
        self.assertEqual(get.call_count, 2)
        sleep.assert_called_once_with(7)


if __name__ == "__main__":
    unittest.main()
