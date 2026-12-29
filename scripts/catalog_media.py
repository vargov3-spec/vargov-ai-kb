"""Read public gallery paths and account links from the same local site build."""
from __future__ import annotations

import json
import re
from pathlib import Path

BASE = "https://vargov.ru"
REF = Path(__file__).resolve().parents[1] / "references"
# The site uses a family keyword search for these ribbons. The KB has verified
# per-tag records in references/3ddd-listing-counts.json (8 September 2026).
RIBBONS = frozenset(("LC0104", "LC0217", "LC0217-1", "LC0228", "LC0279",
                     "LC0280", "LC0326", "LC0327", "LC0328", "LC0329"))


def read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def collection_for(p: dict, empty: set[str]) -> dict:
    code, link = p["code"], p.get("model3d")
    if not re.fullmatch(r"LC\d{4}(?:-\d+)?", code):
        raise ValueError(f"Unexpected SKU: {code}")
    if not link or code in empty:
        return {"models_all": None, "models_all_en": None}
    tag = f"/users/vargov/models?tag={code.lower()}"
    if link != "https://3ddd.ru" + tag and not (
        code in RIBBONS and link.startswith("https://3ddd.ru/users/vargov/models?order=relevance&subquery=")
    ):
        raise ValueError(f"{code}: verify account listing before export: {link}")
    return {"models_all": "https://3ddd.ru" + tag, "models_all_en": "https://3dsky.org" + tag}


def catalog_media(data: Path, catalog: list) -> dict:
    """Public URLs only. Never import order details, pricing or source file paths."""
    rules = read(data / "gallery-excluded.json")
    sold = set(read(data / "showroom-sold.json"))
    showroom: dict[str, list] = {}
    for item in read(data / "showroom.generated.json"):
        path = item["image"]
        if path not in sold:
            showroom.setdefault(item["code"], []).append(path)
    ai = read(data / "ai-shots.generated.json")
    empty = set(read(REF / "3ddd-corrections.json")["empty_tags"])
    result = {}
    for p in catalog:
        code = p["code"]
        if code in result:
            raise ValueError(f"Duplicate SKU: {code}")
        core = list(dict.fromkeys([p["image"], *p["gallery"]]))
        if not core or len(core) != p["galleryTotal"] or core != p["gallery"]:
            raise ValueError(f"{code}: expected a complete, cover-first catalogue gallery")
        extra = [s for s in dict.fromkeys(showroom.get(code, [])) if s not in core]
        renders = [s for s in dict.fromkeys(ai.get(code, [])) if s not in core + extra]
        forbidden = set(rules["dropByCode"].get(code, {}).get("paths", [])) | set(rules["replace"])
        for path in core + extra + renders:
            if path in forbidden or not re.fullmatch(r"/img/(?:catalog|ai)/[a-zA-Z0-9_.-]+\.(?:jpe?g|png|webp)", path):
                raise ValueError(f"{code}: excluded or unexpected image {path}")
            if path.startswith("/img/ai/") != (path in renders):
                raise ValueError(f"{code}: ambiguous image provenance {path}")
        result[code] = {
            "image": BASE + core[0],
            "gallery": [BASE + s for s in core],
            "gallery_total": len(core),
            "showroom_images": [BASE + s for s in extra],
            "ai_visualisations": [BASE + s for s in renders],
            **collection_for(p, empty),
        }
    return result


def image_nodes(rec: dict) -> list:
    visualisations = [{"@type": "ImageObject", "contentUrl": url,
                       "description": "AI-generated interior visualisation"}
                      for url in rec.get("ai_visualisations", [])]
    return [*rec["gallery"], *rec.get("showroom_images", []), *visualisations]


def listing_node(rec: dict) -> dict:
    return {
        "@type": "CollectionPage", "name": f"3D models tagged {rec['code']}",
        "description": ("Account listing by tag. May also include models of related items "
                        "from the same series."),
        "url": rec["models_all_en"], "sameAs": rec["models_all"],
    }


def listing_pair(code: str, link: str, english: str) -> tuple[str, str]:
    prefix = "https://3ddd.ru/users/vargov/models?order=relevance&subquery="
    if (code in RIBBONS and isinstance(link, str) and link.startswith(prefix)
            and english == link.replace("https://3ddd.ru/", "https://3dsky.org/", 1)):
        tag = "/users/vargov/models?tag=" + code.lower()
        return "https://3ddd.ru" + tag, "https://3dsky.org" + tag
    return link, english


def listings(code: str, node: dict, from_site: bool) -> list:
    subjects = node.get("subjectOf") or []
    if not isinstance(subjects, list):
        subjects = [subjects]
    pairs = []
    for obj in subjects:
        if obj.get("@type") != "CollectionPage":
            continue
        ru, en = obj.get("sameAs"), obj.get("url")
        pairs.append(listing_pair(code, ru, en) if from_site else (ru, en))
    return pairs


def protected_media_drift(products: list, kb_nodes: list, records: list) -> list[str]:
    """Report changed media without copying over manually verified links or images."""
    graph = {n["sku"]: n for n in kb_nodes}
    data = {r["code"]: r for r in records}
    galleries, groups = [], []
    for product in products:
        code = product["sku"]
        if code not in data or code not in graph:
            continue  # Added/removed records have a separate safety check.
        rec, node = data[code], graph[code]
        if not product.get("image") or not (
            product["image"] == node.get("image") == image_nodes(rec)
        ):
            galleries.append(code)
        expected = [(rec["models_all"], rec["models_all_en"])] if rec.get("models_all") else []
        if not (listings(code, product, True) == listings(code, node, False) == expected):
            groups.append(code)
    return [f"{name} — {len(codes)}. Первые артикулы {sorted(codes)[:10]}. "
            "Проверить локально scripts/sync_catalog_media.py --site <site>"
            for name, codes in (("Различия в галереях", galleries), ("Различия в подборках 3D", groups))
            if codes]
