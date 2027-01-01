"""Validate public guides offline. With --source DIR, compare or import guides-<lang>.json."""
import argparse
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

DATA = Path(__file__).resolve().parents[1] / "datasets"
GUIDES = DATA / "configurator-guides"
LANGS = "ru en de fr es it vi ar".split()
MODES = set("free frame chain ribbon jelly fixed archive individual catalog".split())
PRO = "https://pro.vargov.ru/"
SCENE_KEYS = set(("bd bdn col cord count density dio finishRev form h hw hwc l lang lay "
                  "metalRev mp orient scene sd sh sku step surfaceRev t0 t1 top v w").split())
MODEL_FIELDS = set(("code lang mode url steps tips alternatives sizes minPlanMm measurements "
                    "askIfMissing handoff authorExample productMm").split())
UNSAFE = re.compile(r"@|://|[a-z]:[\\/]|#d=|mailto:|tel:|(?:^|\s)//|[\x00-\x1f]", re.I)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def text(value):
    require(isinstance(value, str) and value.strip() and not UNSAFE.search(value),
            "expected public text without embedded links, addresses or control characters")


def texts(values):
    require(isinstance(values, list) and values, "expected a nonempty list")
    for value in values:
        text(value)


def check_scene(example, code, lang, base):
    require(set(example) == {"variants", "found", "photo", "scene", "url"}, "unexpected scene fields")
    require(type(example["variants"]) is int and example["variants"] > 0 and example["found"] is True,
            "expected a public author example")
    for key in ("photo", "scene"):
        require(re.fullmatch(r"[a-zA-Z0-9_-]+", example[key]), "invalid scene identifier")
    url = example["url"]
    require(url.startswith(base + "?") and "#" not in url and not re.search(r"\s", url),
            "unexpected author scene URL")
    params = unique(parse_qsl(urlsplit(url).query, strict_parsing=True, keep_blank_values=True))
    # LC0487 keeps the legacy no-secondary-model flag for the moved layout.
    if "sku2" in params:
        require(code == "LC0487" and example["scene"] == "10004" and params["sku2"] == "none",
                "unexpected second model")
    if "galleryPhoto" in params:
        require(re.fullmatch(r"/img/catalog/[a-f0-9]{16}\.jpg", params["galleryPhoto"]),
                "unexpected gallery path")
    ordinary = {k: v for k, v in params.items() if k not in {"sku2", "galleryPhoto"}}
    require(ordinary.keys() <= SCENE_KEYS and all(re.fullmatch(r"[a-zA-Z0-9:#,.-]+", v)
                                                  for v in ordinary.values()), "unexpected scene parameter")
    require(params.get("sku") == code and params.get("lang") == lang
            and params.get("scene") == example["scene"] and params.get("step") == "3d",
            "example must open this model, language and 3D scene")
    return {key: value for key, value in params.items() if key != "lang"}


def check_model(model, code, lang, site, base, brief):
    require(model.keys() <= MODEL_FIELDS, "unexpected model fields")
    mode = model["mode"]
    require(model["code"] == code and model["lang"] == lang and mode in MODES, "invalid code, lang or mode")
    if mode in ("catalog", "individual", "archive"):
        require(model.keys() <= {"code", "lang", "mode", "url", "steps", "handoff", "authorExample"},
                "this mode has no layout controls")
        require(("authorExample" in model) == (mode == "archive"), "unexpected scene availability")
    expected = (site + "/catalog/" + code.lower() if mode == "catalog"
                else f"{base}?sku={code}&lang={lang}")
    require(model["url"] == expected, "unexpected product destination")
    texts(model["steps"])
    for key in ("tips", "measurements"):
        if key in model:
            texts(model[key])
    if "askIfMissing" in model:
        text(model["askIfMissing"])
    if "minPlanMm" in model:
        require(type(model["minPlanMm"]) is int and model["minPlanMm"] > 0, "invalid plan size")
    handoff = model["handoff"]
    require(handoff.keys() <= {"next", "pasteInstead", "brief", "forDesigners", "pro"}
            and handoff["brief"] == brief and handoff["pro"] == PRO, "unexpected handoff")
    text(handoff["next"])
    text(handoff["forDesigners"])
    if "pasteInstead" in handoff:
        text(handoff["pasteInstead"])
    if mode == "free" or "alternatives" in model:
        options = model["alternatives"]
        require(mode == "free" and set(options) ==
                {"longTable", "roundZone", "staircase", "lighter", "fuller", "lighting"},
                "unexpected layout recommendations")
        for value in options.values():
            text(value)
    if mode == "free" or "sizes" in model:
        sizes = model["sizes"]
        require(set(sizes) == {"available", "suggested"}, "unexpected size fields")
        texts(sizes["available"])
        texts(sizes["suggested"])
        require(set(sizes["suggested"]) <= set(sizes["available"]), "unsupported size suggestion")
    if mode == "fixed" or "productMm" in model:
        dims = model["productMm"]
        require(mode == "fixed" and set(dims) == {"length", "width", "height"}
                and all(type(n) is int and n > 0 for n in dims.values()), "invalid fixed dimensions")
    scene = check_scene(model["authorExample"], code, lang, base) if "authorExample" in model else None
    # Only language-independent identifiers and settings should match across translations.
    return (mode, model.get("sizes"), model.get("productMm"), model.get("minPlanMm"), scene,
            {k: v for k, v in model.get("authorExample", {}).items() if k != "url"})


def validate(data, codes, lang):
    keys = {"models", "specifications", "pro"} if lang in ("ru", "en") else {"models"}
    require(set(data) == keys, "unexpected dataset fields")
    site = "https://vargov.ru" + ("" if lang == "ru" else "/" + lang)
    base = "https://configurator.vargov.ru/" if lang == "ru" else "https://vargov.design/"
    brief = "https://vargov.ru/" + ("" if lang == "ru" else "en/") + "specifications"
    models = data["models"]
    require(set(models) == codes, f"{lang}: catalogue and guide codes differ")
    settings = {}
    for code, model in models.items():
        try:
            settings[code] = check_model(model, code, lang, site, base, brief)
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError(f"{lang} {code}: {error}") from error
    for key in keys - {"models"}:
        guide = data[key]
        sources = {brief, PRO, site + "/warranty#certificate",
                   site + "/architects" if key == "pro" else base + "?lang=" + lang}
        require(set(guide) == {"lang", "title", "url", "sources", "steps", "checks"}
                and guide["lang"] == lang and guide["url"] == (PRO if key == "pro" else brief)
                and set(guide["sources"]) == sources, f"{key}: unexpected fields or links")
        text(guide["title"])
        texts(guide["steps"])
        texts(guide["checks"])
    return settings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="directory containing the approved public exports")
    parser.add_argument("--registry", type=Path, help="current public open-skus.json from the configurator")
    parser.add_argument("--write", action="store_true", help="replace snapshots after all checks pass")
    args = parser.parse_args()
    if args.write and args.source is None:
        parser.error("--write requires --source")
    products = read(DATA / "products.json")
    codes = {p["code"] for p in products}
    photos = {p["code"]: set(p["gallery"]) for p in products}
    require(codes and len(codes) == len(products)
            and all(re.fullmatch(r"LC[0-9]{4}(?:-[0-9]+)?", code) for code in codes),
            "invalid, empty or duplicate catalogue codes")
    snapshots = {}
    reference = None
    for lang in LANGS:
        path = GUIDES / f"{lang}.json"
        if args.source:
            src = read(args.source / f"guides-{lang}.json")
            data = {"models": src["models"]}
            if lang in ("ru", "en"):
                data.update(specifications=src["specifications"], pro=src["pro"])
        else:
            data = read(path)
        settings = validate(data, codes, lang)
        for code, values in settings.items():
            scene = values[4]
            if scene and "galleryPhoto" in scene:
                require("https://vargov.ru" + scene["galleryPhoto"] in photos[code],
                        f"{lang} {code}: gallery photo belongs to another product")
        if reference is None:
            reference = settings
        require(settings == reference, f"{lang}: settings differ between languages")
        if args.source and not args.write:
            require(read(path) == data, f"{lang}: snapshot differs from the approved export")
        snapshots[path] = data
    if args.registry:
        registry = read(args.registry)
        calculated = {code for code, settings in reference.items()
                      if settings[0] not in {"catalog", "individual", "archive"}}
        require(len(calculated) == registry["count"] == len(registry["skus"])
                and calculated == set(registry["skus"]), "calculation modes differ from open-skus.json")
        for code, (mode, sizes, *_) in reference.items():
            if mode != "free":
                continue
            # Public labels can differ from the configurator's internal sh keys.
            # Each label must select exactly one value by position.
            series = registry["series"][code]
            keys = series.get("sh") or series.get("sd") or []
            labels = sizes["available"]
            require(keys and len(keys) == len(set(keys)) == len(labels) == len(set(labels)),
                    f"{code}: size choices do not map to the current configurator")
    if args.write:
        GUIDES.mkdir(exist_ok=True)
        for path, data in snapshots.items():
            # Keep line endings stable when importing from different platforms.
            path.write_bytes((json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    print(f"OK: {len(codes)} models x {len(LANGS)} languages", dict(Counter(v[0] for v in reference.values())))


if __name__ == "__main__":
    main()
