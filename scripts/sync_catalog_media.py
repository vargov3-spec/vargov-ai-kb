"""Reconcile galleries, listing URLs and award links from one trusted local site build.

python scripts/sync_catalog_media.py --site ../site
python scripts/sync_catalog_media.py --site ../site --write

Run where the approved local source and Node are available. Review the dry run
first. No network, publication, representative selection or product deletion.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import build_from_site as build
from catalog_media import catalog_media, image_nodes, listing_node, read


def reconcile(rec: dict, node: dict, media: dict, awards: list) -> None:
    code = rec["code"]
    if node.get("sku") != code or node.get("@type") != "Product":
        raise ValueError(f"{code}: invalid Product")
    for key in ("models_all", "models_all_en"):
        if rec.get(key) and rec[key] != media[key]:
            raise ValueError(f"{code}: listing removed or changed, review required")
    old_awards = rec["awards"]
    new_awards = build.awards_for(code, awards)
    if [{**a, "href": None} for a in old_awards] != [{**a, "href": None} for a in new_awards]:
        raise ValueError(f"{code}: award details changed, run a full reviewed build")
    rec.update(media)
    rec["awards"] = new_awards
    node["image"] = image_nodes(rec)
    subjects = node.get("subjectOf", [])
    if not isinstance(subjects, list):
        subjects = [subjects]
    listed = [s for s in subjects if s.get("@type") == "CollectionPage"]
    if listed:
        if len(listed) != 1 or not rec["models_all"] or (
            listed[0].get("url"), listed[0].get("sameAs")
        ) != (rec["models_all_en"], rec["models_all"]):
            raise ValueError(f"{code}: inconsistent CollectionPage")
    elif rec["models_all"]:
        node["subjectOf"] = [*subjects, listing_node(rec)]


def run(site: Path, write: bool) -> None:
    data = site / "src" / "lib" / "data"
    records = read(build.KB / "datasets" / "products.json")
    catalog = read(data / "catalog.generated.json")
    media = catalog_media(data, catalog)
    base = build.KB / "references"
    graphs = {p: read(p) for p in (base / "catalog.jsonld", base / "organization.jsonld")}
    nodes = [p for p in graphs[base / "catalog.jsonld"]["@graph"] if p.get("@type") == "Product"]
    by_code = {p["sku"]: p for p in nodes}
    if not (len(nodes) == len(records) == len(media) >= 500
            and by_code.keys() == media.keys() == {p["code"] for p in records}):
        raise ValueError("SKU drift or duplicates. Review a complete build first")
    awards = build.dump_awards(site)
    org = build.organization_node(awards)
    for doc in graphs.values():
        for node in doc["@graph"]:
            if node.get("@type") == "Organization":
                if node.get("award") != org["award"]:
                    raise ValueError("Award count or wording changed. Review a complete build first")
                old = node.get("subjectOf", [])
                if not isinstance(old, list):
                    raise ValueError("Unexpected Organization.subjectOf, review first")
                # Change only old award links that are also attached to products.
                # Keep every other reference even when it is absent from awards.ts.
                linked = {a["href"] for r in records for a in r["awards"] if a.get("href")}
                retained = [s for s in old if s.get("url") not in linked]
                node["subjectOf"] = org["subjectOf"] + [s for s in retained if s not in org["subjectOf"]]
    changes = []
    for rec in records:
        code = rec["code"]
        old = rec.copy()
        node = by_code[code]
        before = node.copy()
        reconcile(rec, node, media[code], awards)
        if rec != old or node != before:
            changes.append(code)
    print(f"{len(records)} records, {len(changes)} changed products, "
          f"{sum(len(p['image']) for p in nodes)} image entries, "
          f"{sum(bool(r['models_all']) for r in records)} account listings, "
          f"{sum(bool(r['model3d']) for r in records)} direct cards")
    if not write:
        return
    for path, doc in graphs.items():
        build.write(path, json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
    for lang, root in (("ru", build.KB), ("en", build.KB / "en")):
        build.write_datasets(records, root / "datasets", english=lang == "en")
        for rec in records:
            path = root / "products" / rec["category"] / (rec["code"] + ".md")
            text = build.product_page(rec, lang)
            if not path.is_file() or text != path.read_text(encoding="utf-8"):
                build.write(path, text)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.site.resolve(), args.write)
