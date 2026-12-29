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
    from .catalog_media import collection_for, catalog_media
else:
    import sync_from_feed as sync
    from catalog_media import collection_for, catalog_media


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


class MediaParity(unittest.TestCase):
    def setUp(self):
        code = "LC0631"
        gallery = ["https://vargov.ru/img/catalog/cover.jpg"]
        visual = "https://vargov.ru/img/ai/render.jpg"
        ru = "https://3ddd.ru/users/vargov/models?tag=lc0631"
        en = "https://3dsky.org/users/vargov/models?tag=lc0631"
        group = {"@type": "CollectionPage", "url": en, "sameAs": ru}
        images = gallery + [{"@type": "ImageObject", "contentUrl": visual,
                              "description": "AI-generated interior visualisation"}]
        self.rec = {"code": code, "gallery": gallery, "ai_visualisations": [visual],
                    "models_all": ru, "models_all_en": en}
        self.kb = {"sku": code, "image": images, "subjectOf": [group, {"@type": "3DModel"}]}
        self.site = {"sku": code, "image": list(images), "subjectOf": group.copy()}

    def drift(self):
        return sync.protected_media_drift([self.site], [self.kb], [self.rec])

    def test_account_tag_without_representative(self):
        product = {"code": self.rec["code"], "model3d": self.rec["models_all"]}
        self.assertEqual(collection_for(product, set())["models_all_en"], self.rec["models_all_en"])
        self.assertIsNone(collection_for(product, {product["code"]})["models_all"])
        for wrong in ("https://3ddd.ru/3dmodels?tag=lc0631",
                      "https://3ddd.ru/users/vargov/models?tag=lc0631-1",
                      "https://3ddd.ru/3dmodels/show/lc0631"):
            with self.assertRaises(ValueError):
                collection_for({**product, "model3d": wrong}, set())

    def test_excluded_cover_or_showroom_image_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            code, cover, removed = "LC0236", "/img/catalog/ok.jpg", "/img/catalog/removed.jpg"
            product = {"code": code, "image": cover, "gallery": [cover], "galleryTotal": 1}
            for name, data in (
                ("gallery-excluded", {"dropByCode": {code: {"paths": [removed]}}, "replace": {}}),
                ("showroom.generated", [{"code": code, "image": removed}]),
                ("showroom-sold", []), ("ai-shots.generated", {}),
            ):
                (root / (name + ".json")).write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ValueError):
                catalog_media(root, [product])
            (root / "showroom-sold.json").write_text(json.dumps([removed]), encoding="utf-8")
            self.assertFalse(catalog_media(root, [product])[code]["showroom_images"])
            with self.assertRaises(ValueError):
                catalog_media(root, [{**product, "gallery": [removed], "image": removed}])

    def test_extra_direct_model_is_preserved(self):
        self.assertEqual(self.drift(), [])

    def test_image_removal_order_and_provenance(self):
        self.site["image"].reverse()
        self.assertTrue(self.drift())
        self.site["image"].reverse()
        self.site["image"][-1] = self.rec["ai_visualisations"][0]
        self.assertTrue(self.drift())
        self.site["image"].pop()
        self.assertTrue(self.drift())
        self.assertEqual(len(self.kb["image"]), 2)

    def test_mismatched_sku_and_missing_listing(self):
        self.site["subjectOf"]["url"] += "-1"
        self.assertTrue(self.drift())
        self.site.pop("subjectOf")
        self.assertTrue(self.drift())

    def test_projected_dataset_must_match_graph(self):
        self.rec["ai_visualisations"] = []
        self.rec["models_all_en"] += "-1"
        self.assertEqual(len(self.drift()), 2)


if __name__ == "__main__":
    unittest.main()
