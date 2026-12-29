#!/usr/bin/env python3
"""
Сборка машиночитаемого слоя базы знаний из данных репозитория сайта.

ЗАЧЕМ ЛОКАЛЬНО, А НЕ В GITHUB ACTIONS. Репозиторий сайта приватный —
Actions его не видит. Прежний сканер ходил по живому сайту и 27.07.2026
обнулил все датасеты: после переезда с Tilda `sitemap-store.xml` отдал 404,
парсер получил ноль товаров и молча закоммитил пустые файлы, отчитавшись
«success» три недели подряд. Сканировать сайт нельзя и по другой причине:
сервер ограничивает частоту запросов, а массовый обход задевает живых
посетителей.

Поэтому источник — файлы репозитория сайта, только на чтение:
  catalog.generated.json          артикул, тип, раздел, основная галерея и адрес подборки
  showroom.generated.json, showroom-sold.json, ai-shots.generated.json — дополнительные изображения
  gallery-excluded.json           проверка снятых кадров
  product-copy/products.<lang>.json  описания на 8 языках, согласованы владельцем
  awards.ts                       число наград из awardsCount() через node --experimental-strip-types
  element-specs.generated.json    параметры ЭЛЕМЕНТА у 336 артикулов: габариты, вес, мощность (см. product_node)
  (наличие — НЕ из сайта, а из stock-sizes.json конфигуратора, см. STOCK_SIZES ниже)

ПРАВИЛА ВЛАДЕЛЬЦА, зашитые в вывод: не называть материалы и размеры
конкретных изделий, не публиковать цены. Поэтому в Product-узлах нет
material, size и offers, а в карточках — таблиц характеристик.

Запуск:  python scripts/build_from_site.py [--site "V:/new site Vargov Design/web"]
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

if __package__:
    from .catalog_media import catalog_media, image_nodes, listing_node
else:
    from catalog_media import catalog_media, image_nodes, listing_node

KB = Path(__file__).resolve().parent.parent
DEFAULT_SITE = Path("V:/new site Vargov Design/web")

# Элементы в наличии. Размер — ТОЛЬКО подписью конфигуратора (H170, Ø250), не записью
# склада (L170, D250): владелец 24.11.2026 — «размеры всегда должны соответствовать
# размерам указанным в конфигураторе и быть такими на сайте, в ТЗ, запросы»; склад
# «заполняет менеджер и может допускать ошибки, главные и верные значения в
# конфигураторе». Перевод склад → ряд конфигуратора делает сам конфигуратор и кладёт
# в public/stock-sizes.json (items[].sizes[].label — верная подпись, items[].stock —
# запись менеджера, её не печатаем). Прежний instock.generated.json сайта (28.08) —
# со складскими подписями, его не читаем.
STOCK_SIZES = Path("V:/защита контента/configurator/public/stock-sizes.json")

LOCALES = ["ru", "en", "de", "it", "fr", "es", "vi", "ar"]
SITE_URL = "https://vargov.ru"
ORG_ID = f"{SITE_URL}#organization"
PERSON_ID = f"{SITE_URL}#person"
SHOWROOM_ID = f"{SITE_URL}#showroom"
GOOGLE_MAPS = "https://www.google.com/maps?cid=2970420474499935128"
YANDEX_MAPS = "https://yandex.ru/maps/org/vargov_design/102611426185/"
REPO_URL = "https://github.com/vargov3-spec/vargov-ai-kb"
REPO_RAW = "https://raw.githubusercontent.com/vargov3-spec/vargov-ai-kb/main"
DATASET_ID = f"{REPO_URL}#dataset"

# 3D-модели. Запрещён общий поиск 3ddd.ru/3dmodels?tag=lcXXXX: по тегу выдаются
# и чужие карточки с тем же артикулом (правило владельца, 01.09.2026).
# Аккаунтный список 3ddd.ru/users/vargov/models?tag= разрешён (уточнение 05.09.2026):
# он показывает только свои карточки — и, в отличие от прямой ссылки, ВСЕ модели
# артикула. По переписи агента сайта 06.09.2026 у 605 артикулов 4152 модели, больше
# одной — у 517 (85 %), максимум 51 у LC0023. Поэтому в графе рядом с прямой
# карточкой-представителем стоит CollectionPage со списком всех.
# Источник своих карточек — выгрузка конфигуратора через API 3ddd
# (POST /api/models {user_slug, tag}); её слепок хранится в репозитории.
MODELS_3D = KB / "references" / "3ddd-models.json"
# Поправки к выгрузке (references/3ddd-corrections.json). Выгрузка собирается ПО
# ТЕГУ, и когда тег пуст, в неё попадает слаг соседнего артикула: так LC0406-1
# получал карточку LC0406. Плюс список артикулов с пустым тегом — им не ставится
# CollectionPage, иначе читатель уходит на пустую страницу.
MODELS_FIX = KB / "references" / "3ddd-corrections.json"
# Перепись «слаг → артикулы, под чьими тегами карточка найдена» (агент сайта).
# Нужна, чтобы выбор представителя не зависел от порядка чужой выгрузки.
TAGS_INDEX = KB / "references" / "3ddd-slug-tags.json"
# Полная перепись аккаунта: слаг → живость и артикулы из тегов. Кандидатов в
# представители берём отсюда, а не из переписи по тегам: карточка может быть
# названа кодом артикула и при этом не нести его тега (LC0337, LC0049).
CARDS = KB / "references" / "3ddd-cards.json"
# Второй канал моделей: Sketchfab. В отличие от 3ddd открыт отовсюду, даёт встраивание
# и AR-просмотр. Карта — от сессии Pinterest, артикул в ней взят из текстов модели.
SKETCHFAB = KB / "references" / "sketchfab-models.json"
CONFIGURATOR_OWN = Path("V:/защита контента/configurator/data-sources/3ddd-own.json")
DDD_RU, DDD_EN = "https://3ddd.ru/3dmodels/show/", "https://3dsky.org/3dmodels/show/"

# Публичные каналы бренда — только подтверждённые владельцем или его сайтом.
# 15.10.2026: как на сайте и в том же порядке (seo.ts sameAs + EXTERNAL_PROFILES в orgGraph.ts); Sketchfab — когда его добавит сайт — без vargov.design (это узел
# приложения, не организации) и без t.me/AntonVargov (личный канал, он в sameAs узла Person); сайт снял оба 03.10.
ORG_SAME_AS = [
    "https://t.me/vargov_design",
    "https://www.youtube.com/channel/UCKvjqNdKMn4fk95wNc765MA",
    "https://rutube.ru/channel/38329605/",
    GOOGLE_MAPS,
    YANDEX_MAPS,
    "https://www.instagram.com/vargov_design/",
    "https://www.facebook.com/vargovdesign",
    "https://www.pinterest.com/Vargov_Design/",
    "https://3ddd.ru/users/vargov",
    "https://3dsky.org/users/vargov",
    REPO_URL,
    "https://www.wikidata.org/wiki/Q141301076",
    "https://huggingface.co/vargov-design",
    # Sketchfab — аккаунт владельца; сайт добавил его в sameAs в октябре 2026 (сверено 19.10.2026).
    "https://sketchfab.com/vargov",
]
# Страница жюри addawards.ru/jury/293063/ отдаёт 404 (проверено агентом по сайту 05.09.2026) — снята.
PERSON_SAME_AS = ["https://t.me/AntonVargov", "https://www.wikidata.org/wiki/Q141300942",
                  "https://medium.com/@antonvargov", "https://www.linkedin.com/in/anton-vargov-95938643a"]

# Страницы премий, где организатор назвал страну производства (проверено curl 14–15.10.2026).
# Убрать отсюда адрес, когда страница исправлена, — тогда она вернётся в subjectOf.
# 15.10.2026 вернулись: ad-c.org ×2 (LC0303, LC0323) и architecture-collection.com (LC0335) —
# организаторы исправили био и страну по нашему письму; проверено curl 15.10 (страны производства нет).
AWARD_PAGES_COUNTRY_LEAK = {
    # 24.10.2026 обе страницы IDA вернулись: био в профиле заявителя заменено на текст без
    # страны (профиль idesignawards.com/submit/profile.php, вход владельца), и страницы
    # победителей подтянули его сразу — проверено curl: «china» 0 вхождений, стоит новое
    # описание с «26 awards from international juries».
    "https://www.sitaward.com/winners/sit/2025/571/0/",
    "https://www.sitaward.com/winners/sit/2023/301/0/",
}

# Ключ раздела -> (подпись RU, подпись EN, адрес RU, адрес EN)
CATEGORIES = {
    "lighting": ("Световые композиции", "Lighting compositions", "/lighting", "/en/lighting"),
    "decorative": ("Декоративные композиции", "Decorative compositions", "/decorative", "/en/decorative"),
    "floor-table-lamps": ("Торшеры и арт-объекты", "Floor lamps, sconces, table art objects", "/floor-table-lamps", "/en/floor-table-lamps"),
    "sculptural-decor": ("Скульптурные композиции", "Sculptural compositions & décor", "/sculptural-decor", "/en/sculptural-decor"),
}

# Суффикс варианта берём целиком: у LC0543-2 он один знак, но правило
# «-\d» молча отрезало бы второй, а на паре LC0543 / LC0543-2 это уже
# стоило сайту ссылки не на тот артикул (22.09.2026).
CODE_RE = re.compile(r"LC\d{4}(?:-\d+)?")
SENTENCE_END = re.compile(r"[.!?…؟](?=\s|$)", re.UNICODE)
SNIPPET_MAX, SNIPPET_MIN = 165, 100


def die(msg: str) -> None:
    sys.exit(f"ОСТАНОВ: {msg}")


# --------------------------------------------------------------------------- чтение


def load_site(site: Path) -> dict:
    data_dir = site / "src" / "lib" / "data"
    if not data_dir.is_dir():
        die(f"нет каталога данных сайта: {data_dir}")

    catalog = json.loads((data_dir / "catalog.generated.json").read_text(encoding="utf-8"))
    global ELEMENT_SPECS, SKETCHFAB_MAP
    SKETCHFAB_MAP = (json.loads(SKETCHFAB.read_text(encoding="utf-8"))["items"]
                     if SKETCHFAB.is_file() else {})
    specs_file = data_dir / "element-specs.generated.json"
    ELEMENT_SPECS = json.loads(specs_file.read_text(encoding="utf-8")) if specs_file.exists() else {}
    if not isinstance(catalog, list) or len(catalog) < 500:
        die(f"catalog.generated.json пуст или подозрительно мал: {len(catalog) if isinstance(catalog, list) else '?'}")

    copy: dict[str, dict] = {}
    for lang in LOCALES:
        f = data_dir / "product-copy" / f"products.{lang}.json"
        if not f.is_file():
            die(f"нет файла описаний: {f}")
        copy[lang] = json.loads(f.read_text(encoding="utf-8")).get("items", {})
        if len(copy[lang]) < 500:
            die(f"описаний на {lang} слишком мало: {len(copy[lang])}")

    instock = load_stock(STOCK_SIZES)

    return {"catalog": catalog, "copy": copy, "instock": instock,
            "media": catalog_media(data_dir, catalog),
            "awards": dump_awards(site), "models": load_models_3d(),
            "cert": dump_certification(site)}


EMPTY_TAGS: set[str] = set()
# Артикулы, где карточку выбрали руками (реестр владельца или разбор спора).
# Правило выбора их не трогает: решение человека главнее любой сортировки.
MANUAL: set[str] = set()
# Артикулы, которым представителя не назначаем: кандидатки неразличимы (см.
# no_representative в файле поправок). Список моделей по тегу у них остаётся.
NO_REPRESENTATIVE: set[str] = set()


def apply_model_fixes(models: dict[str, str]) -> dict[str, str]:
    """Слаги из фактических ссылок реестра владельца вместо слагов выгрузки.

    Выгрузка аккаунта собирается по тегу артикула. У восьми артикулов тег пуст
    (проверка API аккаунта с VPS конфигуратора 06.09.2026: POST /api/models,
    608 тегов), и на их место в выгрузку попадал слаг соседа — LC0406-1 вёл на
    карточку LC0406. Правильные слаги проверены агентом конфигуратора, все 200.

    no_own_card — артикулы, у которых своей карточки нет вовсе (проверено по
    списку 5047 слагов аккаунта): ссылку снимаем совсем, лучше промолчать, чем
    отправить читателя на карточку соседнего артикула.

    Побочно заполняет EMPTY_TAGS: у этих артикулов аккаунтный список пуст.
    Обходом ссылок это не ловится — список отвечает 200 всегда.""" 
    if not MODELS_FIX.is_file():
        return models
    fix = json.loads(MODELS_FIX.read_text(encoding="utf-8"))
    changed = 0
    gone = [c for c in (fix.get("no_own_card") or {}) if models.pop(c, None)]
    gone += [c for c in (fix.get("dead_slugs") or {}) if models.pop(c, None)]
    for code, slug in (fix.get("slug_overrides") or {}).items():
        if code in models and models[code] != slug:
            models[code] = slug
            changed += 1
    NO_REPRESENTATIVE.clear()
    NO_REPRESENTATIVE.update(fix.get("no_representative") or {})
    MANUAL.clear()
    MANUAL.update(fix.get("slug_overrides") or {})
    MANUAL.update(fix.get("tag_wins") or [])
    EMPTY_TAGS.clear()
    EMPTY_TAGS.update(fix.get("empty_tags") or [])
    print(f"  поправки: слагов исправлено {changed}, ссылок снято {len(gone)}, "
          f"без представителя {len(NO_REPRESENTATIVE)}, пустых тегов {len(EMPTY_TAGS)}")
    return models


def pick_representative(models: dict[str, str]) -> dict[str, str]:
    """Из карточек с тегом артикула выбираем представителя ВОСПРОИЗВОДИМО.

    Зачем. Выгрузка аккаунта отдаёт карточки в своём порядке, и «первая
    подходящая» менялась при каждой пересборке выгрузки: у агента конфигуратора
    07.09.2026 обновление списка молча переставило шесть артикулов на другие
    карточки, хотя на площадке ничего не менялось. Ссылка не должна зависеть от
    порядка строк в чужом файле.

    Правило (то же, что у конфигуратора): берём карточки, помеченные тегом этого
    артикула и оканчивающиеся его кодом; предпочитаем новый описательный адрес —
    через дефис и с названием вещи (владелец переименовывает карточки именно
    так), затем более подробный, затем по алфавиту. Ручные решения не трогаем.
    """
    cards = (json.loads(CARDS.read_text(encoding="utf-8"))["items"]
             if CARDS.is_file() else {})
    idx = (json.loads(TAGS_INDEX.read_text(encoding="utf-8"))["items"]
           if TAGS_INDEX.is_file() else {})
    if not cards and not idx:
        return models
    # Кандидаты: все живые карточки аккаунта. Перепись по тегам — запасной
    # источник, если полной переписи ещё нет.
    pool = ([s for s, v in cards.items() if v.get("status") == 200]
            if cards else list(idx))

    def ends_with_code(slug: str, code: str) -> bool:
        return re.search(r"[-_]" + code.lower().replace("-", "[-_]") + r"$", slug.lower()) is not None

    def rank(slug: str) -> tuple:
        # старые карточки названы через подчёркивание и без описания вещи
        return (0 if "_" not in slug else 1, -len(slug.split("-")), slug)

    changed = 0
    for code, cur in list(models.items()):
        if code in MANUAL:
            continue
        cands = [s for s in pool if ends_with_code(s, code)]
        if cands and (best := sorted(cands, key=rank)[0]) != cur:
            models[code] = best
            changed += 1
    if changed:
        print(f"  представитель выбран заново у {changed} артикулов (описательный адрес)")
    return models


def load_models_3d() -> dict[str, str]:
    """Артикул -> слаг своей карточки на 3ddd. Свежая выгрузка конфигуратора,
    если она есть на этой машине, обновляет слепок в репозитории; иначе слепок."""
    if CONFIGURATOR_OWN.is_file():
        raw = json.loads(CONFIGURATOR_OWN.read_text(encoding="utf-8")).get("items", {})
        models = {code: rec["slug"] for code, rec in raw.items()
                  if rec.get("slug") and rec.get("own")}
        models = pick_representative(apply_model_fixes(models))
        MODELS_3D.parent.mkdir(exist_ok=True)
        MODELS_3D.write_text(json.dumps({
            "source": "конфигуратор, data-sources/3ddd-own.json — свои карточки аккаунта vargov по API 3ddd",
            "url_ru": DDD_RU + "<slug>", "url_en": DDD_EN + "<slug>",
            "items": dict(sorted(models.items())),
        }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(f"  3D-модели: {len(models)} своих карточек (выгрузка конфигуратора)")
        return models
    if MODELS_3D.is_file():
        models = json.loads(MODELS_3D.read_text(encoding="utf-8"))["items"]
        models = pick_representative(apply_model_fixes(models))
        print(f"  3D-модели: {len(models)} своих карточек (слепок в репозитории)")
        return models
    print("  3D-модели: источника нет, ссылки не проставлены")
    return {}


def dump_certification(site: Path) -> dict:
    """Артикул -> его сертификат. Источник — certifiedCodes.ts репозитория сайта.

    Раньше общая фраза о сертификации стояла бы у всех артикулов; так нельзя:
    в перечнях 310 из 605, и утверждение делается о конкретной вещи, а не о
    бренде. Артикулов вне перечня узел не получает вовсе.
    """
    out = KB / "scan" / "cert.dump.json"
    out.parent.mkdir(exist_ok=True)
    script = (
        "import('./src/lib/data/certifiedCodes.ts').then(m=>{"
        "const o={};for(const c of new Set([...m.CERTIFIED_EMC,...m.CERTIFIED_LVD]))"
        "o[c]=m.certScope(c);"
        "require('fs').writeFileSync(process.argv[1],JSON.stringify(o));});"
    )
    r = subprocess.run(
        ["node", "--experimental-strip-types", "-e", script, str(out)],
        cwd=site, capture_output=True, text=True, timeout=120,
    )
    if r.returncode != 0 or not out.is_file():
        die(f"не удалось выгрузить certifiedCodes.ts: {r.stderr[:400]}")
    data = json.loads(out.read_text(encoding="utf-8"))
    print(f"  сертификация: {len(data)} артикулов в области действия")
    return data


def dump_awards(site: Path) -> list:
    """awards.ts — TypeScript; исполняем его самим Node вместо разбора текста."""
    out = KB / "scan" / "awards.dump.json"
    out.parent.mkdir(exist_ok=True)
    script = (
        "import('./src/lib/data/awards.ts').then(m=>{"
        "require('fs').writeFileSync(process.argv[1],"
        "JSON.stringify({count:m.awardsCount(),awards:m.AWARDS_DETAILED}));});"
    )
    r = subprocess.run(
        ["node", "--experimental-strip-types", "-e", script, str(out)],
        cwd=site, capture_output=True, text=True, timeout=120,
    )
    if r.returncode != 0 or not out.is_file():
        die(f"не удалось выгрузить awards.ts: {r.stderr[:400]}")
    dump = json.loads(out.read_text(encoding="utf-8"))
    print(f"  награды: {dump['count']} в {len(dump['awards'])} программах")
    return dump["awards"]


# --------------------------------------------------------------------------- сборка


def snippet(text: str) -> str:
    """Короткое описание — та же логика, что у copySnippet на сайте."""
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= SNIPPET_MAX:
        return text
    cut = 0
    for m in SENTENCE_END.finditer(text):
        end = m.start() + 1
        if end > SNIPPET_MAX:
            break
        cut = end
    if cut >= SNIPPET_MIN:
        return text[:cut].strip()
    head = text[: SNIPPET_MAX - 1]
    space = head.rfind(" ")
    return (head[:space] if space > SNIPPET_MIN else head).strip() + "…"


SERIES_SEG = re.compile(r"[^·]*LC\d{4}[^·]*")


def series_label(text: str, label: str) -> str:
    """Приз всей серии лент назван артикулом, с которым подавались (LC0217).
    На карточке другой ленты этот номер читается как чужой, поэтому сайт
    подменяет сегмент пометкой «награда серии» (ProductAwards.tsx, фид) —
    база обязана говорить то же самое."""
    return SERIES_SEG.sub(label, text, count=1)


def awards_for(code: str, awards: list) -> list[dict]:
    """Награды артикула: код назван в строке достижения либо перечислен в codes.
    Поздравления жюри (commendation) — документы, а не призы: пропускаем."""
    out = []
    for program in awards:
        for item in program["items"]:
            if item.get("commendation"):
                continue
            named = code in CODE_RE.findall(item.get("ru", ""))
            in_series = code in (item.get("codes") or [])
            if named or in_series:
                series = not named and in_series
                name_t = program.get("nameT") or {}
                out.append({
                    # awardName на сайте: nameT[locale] ?? name. Без этого
                    # «Interlight Russia · Российский светодизайн» уезжало
                    # кириллицей в английский граф и английские карточки.
                    "program": name_t.get("ru") or program["name"],
                    "program_en": name_t.get("en") or program["name"],
                    "year": item["year"],
                    "level_en": series_label(item["en"], " series award") if series else item["en"],
                    "level_ru": series_label(item["ru"], " награда серии") if series else item["ru"],
                    "href": item.get("href"),
                    "series": series,
                })
    return out


def urls_for(slug: str) -> dict[str, str]:
    return {
        lang: f"{SITE_URL}/catalog/{slug}" if lang == "ru" else f"{SITE_URL}/{lang}/catalog/{slug}"
        for lang in LOCALES
    }


def build_records(site_data: dict) -> list[dict]:
    catalog, copy, instock, awards, models = (
        site_data["catalog"], site_data["copy"], site_data["instock"],
        site_data["awards"], site_data["models"],
    )
    cert = site_data.get("cert") or {}
    records = []
    for p in catalog:
        code, slug = p["code"], p["slug"]
        cat = p["category"]
        if cat not in CATEGORIES:
            die(f"неизвестный раздел {cat!r} у {code} — добавьте его в CATEGORIES")
        ru_label, en_label, _, _ = CATEGORIES[cat]

        per_lang = {lang: copy[lang].get(code) for lang in LOCALES}
        media = site_data["media"][code]

        rec = {
            "code": code,
            "slug": slug,
            "category": cat,
            "category_label": {"ru": ru_label, "en": en_label},
            "type": {l: (c or {}).get("type") for l, c in per_lang.items()},
            "urls": urls_for(slug),
            "image": media["image"],
            "gallery": media["gallery"],
            "gallery_total": media["gallery_total"],
            # В model3d попадает только проверенная карточка аккаунта.
            "model3d": (f"{DDD_RU}{models[code]}"
                        if code in models and code not in NO_REPRESENTATIVE else None),
            "model3d_en": (f"{DDD_EN}{models[code]}"
                           if code in models and code not in NO_REPRESENTATIVE else None),
            # Подборка по тегу и прямая ссылка на модель проверяются независимо.
            "models_all": media["models_all"],
            "models_all_en": media["models_all_en"],
            "showroom_images": media["showroom_images"],
            "ai_visualisations": media["ai_visualisations"],
            "award_winning": bool((per_lang["ru"] or {}).get("awardWinning")),
            "cert": cert.get(code),
            "awards": awards_for(code, awards),
            "in_stock_elements": stock_dataset(instock, code),
            "description": {}, "where_it_works": {}, "style": {},
            "made_to_order": {}, "snippet": {},
        }
        for lang, c in per_lang.items():
            if not c:
                continue
            body = "\n\n".join(c.get("paragraphs") or [])
            rec["description"][lang] = body
            rec["where_it_works"][lang] = c.get("whereItWorks")
            rec["style"][lang] = c.get("style")
            rec["made_to_order"][lang] = c.get("madeToOrder")
            if body:
                rec["snippet"][lang] = snippet(body)
        records.append(rec)
    return records


# --------------------------------------------------------------------------- запись


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def product_page(rec: dict, lang: str) -> str:
    ru = lang == "ru"
    label = rec["category_label"]["ru" if ru else "en"]
    kind = rec["type"].get(lang) or rec["type"].get("en") or ""
    L = {
        "cat": "Раздел" if ru else "Category",
        "art": "Артикул" if ru else "Article code",
        "page": "Карточка" if ru else "Product page",
        "desc": "Описание" if ru else "Description",
        "where": "Где уместна" if ru else "Where it works",
        "style": "Стилистика" if ru else "Style",
        "order": "Изготовление" if ru else "Made to order",
        "aw": "Награды" if ru else "Awards",
        "img": "Снимки" if ru else "Images",
        "m3d": "3D-модель" if ru else "3D model",
        "stock": "Элементы в наличии" if ru else "Elements in stock",
        "series": "за серию" if ru else "for the series",
    }
    out = [f"# {kind} {rec['code']}".strip(), ""]
    out += [
        f"- {L['cat']}: {label}",
        f"- {L['art']}: {rec['code']}",
        f"- {L['page']}: {rec['urls'][lang]}",
    ]
    m3d = rec["model3d"] if ru else rec["model3d_en"]
    if m3d:
        out.append(f"- {L['m3d']}: {m3d}")
    elif rec.get("models_all"):
        label = "Подборка 3D-моделей по тегу" if ru else "3D models by tag"
        out.append(f"- {label} {rec['code']} — {rec['models_all'] if ru else rec['models_all_en']}")
    out.append("")

    if rec["description"].get(lang):
        out += [f"## {L['desc']}", "", rec["description"][lang], ""]
    if rec["where_it_works"].get(lang):
        out += [f"## {L['where']}", "", rec["where_it_works"][lang], ""]
    if rec["style"].get(lang):
        out += [f"## {L['style']}", "", rec["style"][lang], ""]
    if rec["made_to_order"].get(lang):
        out += [f"## {L['order']}", "", rec["made_to_order"][lang], ""]

    if rec["awards"]:
        out += [f"## {L['aw']}", ""]
        for a in rec["awards"]:
            line = f"- {a['program'] if ru else a['program_en']} {a['year']} — {a['level_ru'] if ru else a['level_en']}"
            if a["series"]:
                line += f" ({L['series']})"
            if a["href"]:
                line += f" — {a['href']}"
            out.append(line)
        out.append("")

    out += stock_section(STOCK, rec["code"], lang)

    if rec["gallery"]:
        out += [f"## {L['img']}", ""]
        out += [f"{i}. {u}" for i, u in enumerate(rec["gallery"], 1)]
        out.append("")
    for key, title in (
        ("showroom_images", "Фотографии из шоурума" if ru else "Showroom photographs"),
        ("ai_visualisations", "Интерьерные визуализации, созданные ИИ" if ru else "AI-generated interior visualisations"),
    ):
        if rec.get(key):
            out += [f"## {title}", ""]
            out += [f"{i}. {u}" for i, u in enumerate(rec[key], 1)]
            out.append("")
    return "\n".join(out).rstrip() + "\n"


ELEMENT_SPECS: dict = {}
SKETCHFAB_MAP: dict = {}
STOCK: dict = {}


def _tidy(s: str | None) -> str:
    """Запись менеджера как есть, только без разнобоя: «Gold,Clear» → «gold, clear»."""
    s = re.sub(r"\s*,\s*", ", ", (s or "").strip())
    s = re.sub(r"\s*/\s*", "/", s)
    return s.lower()


def load_stock(path: Path) -> dict[str, list]:
    """Наличие по stock-sizes.json конфигуратора: размер — подпись ряда конфигуратора."""
    global STOCK
    if not path.is_file():
        die(f"нет файла наличия конфигуратора: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    items = data.get("items")
    if data.get("v") != 1 or not isinstance(items, list) or not items:
        die(f"stock-sizes.json не того вида (v={data.get('v')}, items={type(items).__name__})")
    out: dict[str, list] = {}
    for it in items:
        labels = [s.get("label") for s in (it.get("sizes") or []) if s.get("label")]
        if not labels:
            # Конфигуратор не нашёл ряд — складскую подпись не печатаем, позицию пропускаем.
            print(f"  ! {it.get('sku')}: «{it.get('stock')}» без ряда конфигуратора — не печатаю")
            continue
        col, mat = it.get("color") or {}, it.get("material") or {}
        sku, ready = it.get("sku"), int(it.get("ready") or 0)
        sizes = [s for s in (it.get("sizes") or []) if s.get("label")]

        def whole(s: dict) -> str:
            # ready — штуки склада; sizes[].perElement — сколько их в одном элементе
            # этого размера (LC0489: склад ведёт «150+150», в H600 их два). Печатаем
            # целые элементы, как bySku конфигуратора.
            per = int(s.get("perElement") or 1)
            if per < 1:
                die(f"{sku}: perElement={s.get('perElement')!r}")
            if ready % per:
                print(f"  ! {sku}: {ready} шт. склада не делится на perElement={per} у "
                      f"{s['label']} — печатаю {ready // per} целых")
            return str(ready // per)

        if it.get("alt"):
            # alt: true — из одного запаса собирается любой из размеров, числа не
            # складываются (LC0489: 40 × H300 или 20 × H600; владелец 24.11 «Да, оба»).
            variants = [{"size": s["label"], "qty": whole(s)} for s in sizes]
        else:
            # Несколько размеров без alt — как прежде, одной строкой через « / »;
            # perElement к такой строке не отнести — молча не делим.
            if len(sizes) > 1 and any(int(s.get("perElement") or 1) != 1 for s in sizes):
                die(f"{sku}: несколько размеров без alt и с perElement — неясно, что печатать")
            variants = [{"size": " / ".join(labels), "qty": whole(sizes[0])}]
        out.setdefault(sku, []).append({
            "variants": variants,
            "color": {"ru": _tidy(col.get("ru")), "en": _tidy(col.get("en"))},
            "material": {"ru": _tidy(mat.get("ru")), "en": _tidy(mat.get("en"))},
        })
    STOCK = out
    return out


def stock_dataset(stock: dict, code: str) -> list[dict]:
    """Поле in_stock_elements датасетов: строка на размер, размер — подпись конфигуратора.
    same_stock_as — другие размеры из того же запаса (числа не складываются), иначе null."""
    rows = []
    for e in stock.get(code, []):
        vs = e["variants"]
        for v in vs:
            rows.append({"size": v["size"], "material_en": e["material"]["en"] or None,
                         "color_en": e["color"]["en"] or None, "qty": v["qty"],
                         "same_stock_as": [o["size"] for o in vs if o is not v] or None})
    return rows


def stock_section(stock: dict, code: str, lang: str) -> list[str]:
    """Раздел «Элементы в наличии» карточки; пусто, если на складе артикула нет."""
    rows = stock.get(code) or []
    if not rows:
        return []
    ru = lang == "ru"
    out = [f"## {'Элементы в наличии' if ru else 'Elements in stock'}", ""]
    for e in rows:
        first, *rest = e["variants"]
        bits = [b for b in (first["size"], e["color"][lang], e["material"][lang]) if b]
        line = f"- {', '.join(bits)} — {first['qty']}"
        if rest:  # alt: размеры из одного запаса — «или», не сумма
            alt = (" или " if ru else " or ").join(f"{v['size']} — {v['qty']}" for v in rest)
            line += f" {'или' if ru else 'or'} {alt} ({'из одного запаса' if ru else 'from the same stock'})"
        out.append(line)
    out.append("")
    return out


def _range(a, b) -> str:
    return f"{a}–{b}" if b is not None and b != a else f"{a}"


_POWER_SCOPE: dict | None = None
_WEIGHT_WITHHELD: set | None = None


def _site_power_rules() -> tuple[dict, set]:
    """power-scope.json и weightWithheld.ts сайта — те же источники, что у
    src/app/catalog.jsonld/route.ts. Читаются лениво из DEFAULT_SITE: сборщик и
    так работает только против локального репозитория сайта."""
    global _POWER_SCOPE, _WEIGHT_WITHHELD
    if _POWER_SCOPE is None:
        _POWER_SCOPE = json.loads((DEFAULT_SITE / "src/lib/data/power-scope.json").read_text(encoding="utf-8"))
        ts = (DEFAULT_SITE / "src/lib/data/weightWithheld.ts").read_text(encoding="utf-8")
        m = re.search(r"new Set\(\[(.*?)\]\)", ts, re.S)
        _WEIGHT_WITHHELD = set(re.findall(r'"([^"]+)"', m.group(1))) if m else set()
    return _POWER_SCOPE, _WEIGHT_WITHHELD


def _carrier_size(rec: dict) -> str:
    own = (rec.get("powerPerSize") or "").strip()
    if own:
        return own
    tail = " ".join((rec.get("powerPerLabel") or "").strip().split()[1:])
    return tail if re.match(r"^[A-Za-zØ]?\d", tail) else ""


def _power_carrier(code: str, rec: dict, scope_file: dict) -> str | None:
    """Зеркало powerCarrier(code, 'en') из src/components/catalog/ElementSpecs.tsx:
    носитель мощности — по коду powerPerKind, запасной путь по первому слову
    русской подписи; без носителя и без подписи — carrierGeneric только если
    power-scope говорит carrier."""
    if rec.get("powerW") is None:
        return None
    raw = (rec.get("powerPerLabel") or "").strip()
    kind = (rec.get("powerPerKind") or "").strip().lower() or None
    if not kind and raw:
        kind = scope_file.get("carrierByRuWord", {}).get(raw.split()[0].lower())
    if not kind and not raw:
        return scope_file["carrierGeneric"]["en"] if scope_file["items"].get(code) == "carrier" else None
    word = scope_file.get("carriers", {}).get(kind, {}).get("en") if kind else None
    return " ".join(x for x in [word or scope_file["carrierGeneric"]["en"], _carrier_size(rec)] if x)


def element_props(code: str) -> list[dict]:
    """Параметры ЭЛЕМЕНТА, из которого набрана композиция, — зеркало фида сайта
    (src/app/catalog.jsonld/route.ts, elementProps). Габариты строкой с «mm»
    (у круглых — «Ø… × H…», признак dimsDH ставит конфигуратор), вес и мощность
    числами с кодами UN/CEFACT (KGM, WTT); округление веса — как Math.round в JS.
    Мощность подписывается тем же тремя случаями, что у сайта: «Power per diode»,
    «Power per element», «Power per <носитель>», плюс «(D80 elements only)», когда
    диод стоит не в каждом размере ряда. Свойства отдаются только при наличии ряда
    размеров — как у сайта; вес удержан у артикулов из weightWithheld.ts.
    Это additionalProperty, а НЕ width/height/size/weight у Product: размер
    композиции считается под помещение и не публикуется. material не берём."""
    rec = ELEMENT_SPECS.get(code) or {}
    rows = rec.get("sizes") or []
    if not rows:
        return []
    scope_file, withheld = _site_power_rules()
    out: list[dict] = []
    for row in rows:
        if rec.get("dimsDH"):
            value = (f"Ø{_range(row['l'], row.get('lMax'))} × "
                     f"H{_range(row['h'], row.get('hMax'))} mm")
        else:
            value = (f"L{_range(row['l'], row.get('lMax'))} × "
                     f"W{_range(row['w'], row.get('wMax'))} × "
                     f"H{_range(row['h'], row.get('hMax'))} mm")
        out.append({"@type": "PropertyValue", "name": f"Element size {row['size']}", "value": value})
        if row.get("kg") is not None and code not in withheld:
            kg = math.floor(row["kg"] * 100 + 0.5) / 100
            out.append({"@type": "PropertyValue", "name": f"Element weight {row['size']}",
                        "value": int(kg) if kg == int(kg) else kg, "unitCode": "KGM"})
    if rec.get("powerW") is not None:
        carrier = _power_carrier(code, rec, scope_file)
        only = f" ({rec['powerOnlySize']} elements only)" if rec.get("powerOnlySize") else ""
        name = (f"Power per {carrier}" if carrier
                else "Power per diode" if scope_file["items"].get(code) == "diode"
                else "Power per element") + only
        out.append({"@type": "PropertyValue", "name": name, "value": rec["powerW"], "unitCode": "WTT"})
    return out


def product_node(rec: dict) -> dict:
    """Product для schema.org. Без offers, material и размеров изделия — правила владельца; параметры элемента — в additionalProperty."""
    node = {
        "@type": "Product",
        "@id": f"{SITE_URL}/catalog/{rec['slug']}#product",
        "name": f"{rec['type'].get('en') or ''} {rec['code']}".strip(),
        "sku": rec["code"],
        "url": rec["urls"]["en"],
        "sameAs": [u for l, u in rec["urls"].items() if l != "en"],
        "image": image_nodes(rec),
        "category": rec["category_label"]["en"],
        "brand": {"@id": ORG_ID},
        "manufacturer": {"@id": ORG_ID},
        "inLanguage": "en",
    }
    if rec["snippet"].get("en"):
        node["description"] = rec["snippet"]["en"]
    if rec["awards"]:
        node["award"] = [f"{a['program_en']} {a['year']} — {a['level_en']}" for a in rec["awards"]]
    props = element_props(rec["code"])
    if props:
        node["additionalProperty"] = props
    # Сертификат — только у артикулов из перечня (310 из 605). Общей фразы «бренд
    # сертифицирован» в карточке изделия быть не должно: это утверждение о
    # конкретной вещи, а не о бренде. Форма узла — как в фиде сайта.
    c = rec.get("cert")
    if c:
        # Документов два и они не заменяют друг друга: сертификат — про безопасность
        # (ТР ТС 004/2011, у части артикулов ещё 020/2011), декларация — про состав
        # (ТР ЕАЭС 037/2016). У декларации нет issuedBy: её регистрирует заявитель,
        # а не орган. Форма узлов — как в фиде сайта (сверено 19.10.2026).
        docs = [{
            "@type": "Certification",
            "name": f"EAC — {c['certificate']}",
            "certificationIdentification": c["certificate"],
            "certificationStatus": "https://schema.org/CertificationStatusActive",
            "issuedBy": {"@type": "Organization", "name": "Test-St. Petersburg LLC",
                         "identifier": "ROSS RU.0001.10SP28"},
            "validIn": {"@type": "AdministrativeArea", "name": "Eurasian Economic Union"},
            "datePublished": c["fromIso"],
            "expires": c["untilIso"],
            "about": ", ".join(c["regulationsEn"]),
        }]
        d = c.get("declaration")
        if d:
            docs.append({
                "@type": "Certification",
                "name": f"EAC declaration — {d['number']}",
                "certificationIdentification": d["number"],
                "certificationStatus": "https://schema.org/CertificationStatusActive",
                "validIn": {"@type": "AdministrativeArea", "name": "Eurasian Economic Union"},
                "datePublished": d["fromIso"],
                "expires": d["untilIso"],
                "about": d["regulationEn"],
            })
        node["hasCertification"] = docs
    subject = []
    if rec["model3d_en"]:
        # Одна карточка как представитель: у неё есть имя, автор и превью.
        subject.append({"@type": "3DModel", "name": f"3D model — {rec['code']}",
                        "url": rec["model3d_en"], "sameAs": rec["model3d"]})
    if rec["models_all_en"]:
        # И страница со всеми моделями артикула — их обычно несколько. Она
        # остаётся и там, где представителя назначить не из чего.
        # Не «все модели артикула», а «модели с этим тегом»: у 55 артикулов из
        # 597 список содержит и карточки соседей (замер агента сайта 07.09.2026;
        # у 36 таких больше половины, у LC0023 — три четверти из 51). Тег
        # означает, что владелец СВЯЗАЛ карточку с артикулом — по составу, серии
        # или общему элементу, — поэтому обещать «полный перечень изделия» нельзя.
        subject.append(listing_node(rec))
    sk = SKETCHFAB_MAP.get(rec["code"])
    if sk:
        # Вторая площадка: та же вещь, другой канал. Держим и uid — адрес
        # собран из имени модели и меняется при переименовании, uid не меняется.
        subject.append({"@type": "3DModel", "name": f"3D model on Sketchfab — {rec['code']}",
                        "url": sk["url"], "identifier": sk["uid"]})
    if subject:
        node["subjectOf"] = subject
    return node


def award_strings(awards: list) -> list[str]:
    """Награды дословно из awards.ts (23 на 05.09.2026): «Программа Год — уровень».
    Имя программы — английское (nameT.en, как awardName на сайте): граф англоязычный.
    Поздравления жюри не считаются."""
    return [f"{(p.get('nameT') or {}).get('en') or p['name']} {it['year']} — {it['en']}"
            for p in awards for it in p["items"] if not it.get("commendation")]


def organization_node(awards: list) -> dict:
    """Узел бренда: без него 605 Product ссылаются на пустоту. Материалы и цены — не указываем
    (правила владельца). foundingDate 2018 — «год появления первых дизайнов» (владелец 02.10.2026);
    адрес — как на сайте (seo.ts) и в store_node, по-русски."""
    hrefs = [it["href"] for p in awards for it in p["items"]
             if it.get("href") and not it.get("commendation")]
    return {
        "@type": "Organization",
        "@id": ORG_ID,
        "name": "Vargov®Design",
        "alternateName": ["Vargov Design", "VARGOV"],
        "url": SITE_URL,
        "description": (
            "Russian brand of author's lighting and decorative compositions — collectible "
            "light sculptures made to order, each assembled for a specific interior. "
            "Founded and led by designer Anton Vargov."
        ),
        "founder": {"@id": PERSON_ID},
        "email": "info@vargov.ru",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Нахимовский проспект, 24, стр. 1, павильон 2, стенд 212",
            "addressLocality": "Москва",
            "postalCode": "117218",
            "addressCountry": "RU",
        },
        "foundingDate": "2018",
        # Как на сайте с 03.10.2026 (src/lib/seo.ts, аудит A351): RU/AE/VN — страны дилеров,
        # читались как «работаем только там»; где стоят дилеры, говорит /official-dealers.
        "areaServed": {"@type": "Place", "name": "Worldwide"},
        "location": {"@id": SHOWROOM_ID},
        "knowsAbout": ["lighting design", "sculptural chandeliers", "light art installations",
                       "decorative compositions", "made-to-order lighting"],
        "identifier": [
            {"@type": "PropertyValue", "propertyID": "Rospatent trademark registration",
             "value": "896936", "url": "https://fips.ru/EGD/48e090a1-18da-4368-8a30-775b99bcb814"},
            {"@type": "PropertyValue", "propertyID": "WIPO Madrid international trademark registration",
             "value": "1795801", "url": "https://www3.wipo.int/madrid/monitor/en/showData.jsp?ID=ROM.1795801"},
        ],
        "award": award_strings(awards),
        "logo": {"@type": "ImageObject", "url": f"{REPO_URL}/raw/main/press/vargov-design-logo-512.png", "width": 512, "height": 512},
        # Страницы премий — не sameAs (это не «та же сущность»), а subjectOf. Страницы, где организатор
        # назвал страну производства, не ссылаем, пока их не исправят (knowledge/award-profiles-fix-2026-09.md).
        "sameAs": list(ORG_SAME_AS),
        "subjectOf": [{"@type": "WebPage", "url": u} for u in dict.fromkeys(hrefs) if u not in AWARD_PAGES_COUNTRY_LEAK],
    }


def person_node(awards: list) -> dict:
    # Персональные награды основателя — как в узле Person на сайте (ADD Awards 2024 жюри + NY 2023).
    personal = [s for s in award_strings(awards) if "Designer of the Year" in s or "Anton Vargov" in s]
    return {
        "@type": "Person",
        "@id": PERSON_ID,
        "name": "Anton Vargov",
        "alternateName": "Антон Варгов",
        "jobTitle": "Founder & Lead Designer",
        "worksFor": {"@id": ORG_ID},
        "url": f"{SITE_URL}/en/designer",
        "nationality": {"@type": "Country", "name": "Russia"},
        "award": personal,
        "sameAs": PERSON_SAME_AS,
    }


def store_node() -> dict:
    """Шоурум — зеркало узла Store с vargov.ru/showroom (часы и карточки карт подтверждены 05.09.2026)."""
    return {
        "@type": "Store",
        "@id": SHOWROOM_ID,
        "name": "Vargov®Design Showroom",
        "url": f"{SITE_URL}/en/showroom",
        "image": f"{REPO_RAW}/press/vargov-design-showroom-cover.jpg",
        "parentOrganization": {"@id": ORG_ID},
        "telephone": "+7 925 888-77-44",
        "email": "info@vargov.ru",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Нахимовский проспект, 24, стр. 1, павильон 2, стенд 212",
            "addressLocality": "Москва",
            "postalCode": "117218",
            "addressCountry": "RU",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": 55.67266, "longitude": 37.58210},
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "12:00",
            "closes": "20:00",
        }],
        "hasMap": [GOOGLE_MAPS, YANDEX_MAPS],
        "sameAs": [GOOGLE_MAPS, YANDEX_MAPS],
    }


def dataset_node(n_products: int, today: str) -> dict:
    """Описание самого датасета — без него открытые данные не попадают в Google Dataset Search."""
    def dl(path: str, fmt: str) -> dict:
        return {"@type": "DataDownload", "contentUrl": f"{REPO_RAW}/{path}", "encodingFormat": fmt}
    return {
        "@type": "Dataset",
        "@id": DATASET_ID,
        "name": "Vargov®Design — catalogue of lighting and decorative compositions",
        "description": (
            f"Open dataset of {n_products} author-designed lighting and decorative compositions by "
            "Vargov®Design: article codes, categories, descriptions in eight languages (plus a "
            "Simplified Chinese text snapshot of 27 September 2026 in datasets/products-zh.json), images, "
            "awards and links to the brand's own 3D models. Materials and prices are intentionally "
            "not included; composition dimensions are not published — element parameters "
            "(size, weight, power) are given where the brand publishes them."
        ),
        "url": REPO_URL,
        "isBasedOn": SITE_URL,
        "creator": {"@id": ORG_ID},
        "publisher": {"@id": ORG_ID},
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "isAccessibleForFree": True,
        "inLanguage": LOCALES + ["zh"],
        "keywords": ["lighting design", "chandeliers", "light sculptures", "decorative compositions",
                     "Vargov Design", "Anton Vargov", "Russian design", "made to order"],
        "dateModified": today,
        "distribution": [
            dl("datasets/products.json", "application/json"),
            dl("datasets/products.jsonl", "application/x-ndjson"),
            dl("datasets/products.csv", "text/csv"),
            dl("en/datasets/products.json", "application/json"),
            dl("references/catalog.jsonld", "application/ld+json"),
            dl("datasets/products-zh.json", "application/json"),
            dl("datasets/products-zh.jsonl", "application/x-ndjson"),
        ],
    }


def en_view(rec: dict) -> dict:
    """Тот же товар, но одноязычно: английские тексты вместо словарей."""
    return {
        "code": rec["code"], "slug": rec["slug"], "category": rec["category"],
        "category_label": rec["category_label"]["en"], "type": rec["type"].get("en"),
        "url": rec["urls"]["en"], "urls": rec["urls"], "image": rec["image"],
        "gallery": rec["gallery"], "gallery_total": rec["gallery_total"],
        "showroom_images": rec.get("showroom_images", []),
        "ai_visualisations": rec.get("ai_visualisations", []),
        "model3d": rec["model3d_en"], "model3d_ru": rec["model3d"],
        "models_all": rec.get("models_all_en"), "models_all_ru": rec.get("models_all"),
        "award_winning": rec["award_winning"],
        "awards": [{"program": a["program_en"], "year": a["year"], "level": a["level_en"],
                    "href": a["href"], "series": a["series"]} for a in rec["awards"]],
        "in_stock_elements": rec["in_stock_elements"],
        "description": rec["description"].get("en"),
        "where_it_works": rec["where_it_works"].get("en"),
        "style": rec["style"].get("en"),
        "made_to_order": rec["made_to_order"].get("en"),
        "snippet": rec["snippet"].get("en"),
    }


def write_datasets(recs: list[dict], base: Path, english: bool) -> None:
    rows = [en_view(r) for r in recs] if english else recs
    write(base / "products.json", json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
    write(base / "products.jsonl",
          "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))

    # CSV один на репозиторий (колонки и так английские): en/datasets/products.csv
    # был побайтовой копией и только путал, какой файл канонический.
    if english:
        (base / "products.csv").unlink(missing_ok=True)
    with (KB / "datasets" / "products.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["code", "category", "type_en", "url_en", "url_ru", "image",
                    "gallery_count", "award_winning", "awards", "snippet_en", "description_en"])
        for r in recs:
            w.writerow([
                r["code"], r["category"], r["type"].get("en") or "",
                r["urls"]["en"], r["urls"]["ru"], r["image"] or "",
                len(r["gallery"]), "yes" if r["award_winning"] else "",
                "; ".join(f"{a['program_en']} {a['year']} — {a['level_en']}" for a in r["awards"]),
                r["snippet"].get("en") or "", (r["description"].get("en") or "").replace("\n", " "),
            ])

    ru = not english
    by_cat: dict[str, list] = {}
    for r in recs:
        by_cat.setdefault(r["category"], []).append(r)
    head = "# Vargov Design — каталог\n" if ru else "# Vargov Design — catalogue\n"
    lines = [head, f"{'Всего композиций' if ru else 'Compositions'}: {len(recs)}\n",
             f"| {'Раздел' if ru else 'Section'} | {'Позиций' if ru else 'Items'} |", "|---|---|"]
    for cat, items in sorted(by_cat.items(), key=lambda kv: -len(kv[1])):
        lines.append(f"| {CATEGORIES[cat][0 if ru else 1]} | {len(items)} |")
    lines += ["", f"## {'Полный список' if ru else 'Full list'}", "",
              f"| {'Артикул' if ru else 'Code'} | {'Тип' if ru else 'Type'} | URL | {'Награды' if ru else 'Awards'} |",
              "|---|---|---|---|"]
    for r in sorted(recs, key=lambda x: x["code"]):
        lines.append(
            f"| {r['code']} | {r['type'].get('ru' if ru else 'en') or ''} "
            f"| {r['urls']['ru' if ru else 'en']} | {len(r['awards']) or ''} |"
        )
    write(base / "products.md", "\n".join(lines) + "\n")


def write_collections(recs: list[dict], base: Path, english: bool) -> None:
    ru = not english
    by_cat: dict[str, list] = {}
    for r in recs:
        by_cat.setdefault(r["category"], []).append(r)
    for cat, items in by_cat.items():
        ru_label, en_label, ru_href, en_href = CATEGORIES[cat]
        label = ru_label if ru else en_label
        href = SITE_URL + (ru_href if ru else en_href)
        lines = [f"# {label}", "", f"{'Раздел на сайте' if ru else 'Section'}: {href}", "",
                 f"{'Позиций' if ru else 'Items'}: {len(items)}", "",
                 f"## {'Состав' if ru else 'Contents'}", ""]
        for r in sorted(items, key=lambda x: x["code"]):
            rel = f"../products/{cat}/{r['code']}.md"
            lines.append(f"- [{r['code']}]({rel}) — {r['type'].get('ru' if ru else 'en') or ''} — {r['urls']['ru' if ru else 'en']}")
        write(base / f"{cat}.md", "\n".join(lines) + "\n")


def prune_stale(recs: list[dict]) -> list[str]:
    """Удаляем карточки эпохи Tilda: чужие разделы и артикулы вне 605."""
    live = {r["code"] for r in recs}
    removed = []
    for root in (KB / "products", KB / "en" / "products"):
        if not root.is_dir():
            continue
        for cat_dir in sorted(root.iterdir()):
            if not cat_dir.is_dir():
                continue
            if cat_dir.name not in CATEGORIES:
                removed.append(str(cat_dir.relative_to(KB)) + "/ (раздел эпохи Tilda)")
                shutil.rmtree(cat_dir)
                continue
            for md in sorted(cat_dir.glob("*.md")):
                if md.stem not in live:
                    removed.append(str(md.relative_to(KB)))
                    md.unlink()
    for dead in (KB / "vargov-schema-by-path.json", KB / "scan" / "products.jsonl",
                 KB / "scan" / "product_urls.txt", KB / "scan" / "failed_urls.txt"):
        if dead.exists():
            removed.append(str(dead.relative_to(KB)) + " (артефакт старого сканера)")
            dead.unlink()
    # Дубли: один канонический файл на каждую сущность. Оставлены catalog.jsonld,
    # datasets/products.csv и en/datasets/products.json; их копии под другими
    # именами только путали, какой из файлов актуален.
    for dup in (KB / "references" / "schema-products.jsonld",
                KB / "en" / "references" / "schema-products.jsonld",
                KB / "vargov-products.json", KB / "publish" / "llms.txt",
                KB / "en" / "datasets" / "products.csv"):
        if dup.exists():
            removed.append(str(dup.relative_to(KB)) + " (побайтовый дубль)")
            dup.unlink()
    for empty_dir in (KB / "publish", KB / "en" / "references"):
        if empty_dir.is_dir() and not any(empty_dir.iterdir()):
            empty_dir.rmdir()
    return removed


# --------------------------------------------------------------------------- main


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--site", type=Path, default=DEFAULT_SITE)
    args = ap.parse_args()

    print(f"Источник: {args.site}")
    site_data = load_site(args.site)
    recs = build_records(site_data)
    print(f"  композиций: {len(recs)}")

    for base, english in ((KB / "datasets", False), (KB / "en" / "datasets", True)):
        write_datasets(recs, base, english)
    for base, english in ((KB / "collections", False), (KB / "en" / "collections", True)):
        write_collections(recs, base, english)

    for r in recs:
        write(KB / "products" / r["category"] / f"{r['code']}.md", product_page(r, "ru"))
        write(KB / "en" / "products" / r["category"] / f"{r['code']}.md", product_page(r, "en"))

    # Граф самодостаточен: бренд, основатель, шоурум и описание датасета идут первыми,
    # затем 605 Product, ссылающихся на #organization. Один канонический файл.
    today = date.today().isoformat()
    org, person, store, dataset = (organization_node(site_data["awards"]), person_node(site_data["awards"]),
                                   store_node(), dataset_node(len(recs), today))
    products = [product_node(r) for r in recs]
    graph = {"@context": "https://schema.org", "@graph": [org, person, store, dataset, *products]}
    write(KB / "references" / "catalog.jsonld", json.dumps(graph, ensure_ascii=False, indent=2) + "\n")
    write(KB / "references" / "organization.jsonld",
          json.dumps({"@context": "https://schema.org", "@graph": [org, person, store]}, ensure_ascii=False, indent=2) + "\n")
    write(KB / "references" / "dataset.jsonld",
          json.dumps({"@context": "https://schema.org", **dataset}, ensure_ascii=False, indent=2) + "\n")

    removed = prune_stale(recs)
    write(KB / "scan" / "removed-stale.txt",
          "Удалено при пересборке (карточки и артефакты эпохи Tilda):\n\n" + "\n".join(removed) + "\n")

    # --- самопроверка -------------------------------------------------------
    problems = []
    if len(recs) < 500:
        problems.append(f"композиций всего {len(recs)}")
    facts = json.loads((KB / "references" / "brand-facts.json").read_text(encoding="utf-8"))["facts"]
    bilingual = set(facts["product_copy_ru_en"]["value"])
    for r in recs:
        expected = {"ru", "en"} if r["code"] in bilingual else set(LOCALES)
        present = {lang for lang, body in r["description"].items() if body and body.strip()}
        if present != expected:
            problems.append(f"{r['code']}: языки описаний {sorted(present)}, ожидаются {sorted(expected)}")
    for cat in CATEGORIES:
        n_ru = len(list((KB / "products" / cat).glob("*.md")))
        n_en = len(list((KB / "en" / "products" / cat).glob("*.md")))
        if n_ru != n_en:
            problems.append(f"{cat}: карточек RU {n_ru} против EN {n_en}")
    bad = [k for n in graph["@graph"] for k in ("offers", "price", "material", "size") if k in n]
    if bad:
        problems.append(f"в JSON-LD запрещённые поля: {sorted(set(bad))}")
    types = [n["@type"] for n in graph["@graph"]]
    if types.count("Product") != len(recs) or "Organization" not in types or "Person" not in types:
        problems.append(f"состав графа: {types.count('Product')} Product, "
                        f"Organization {'есть' if 'Organization' in types else 'НЕТ'}, "
                        f"Person {'есть' if 'Person' in types else 'НЕТ'}")
    stale = subprocess.run(
        ["grep", "-rl", "--exclude=vargov-elements-*", "-e", "tildacdn", "-e", "_vargovdesign_ru",
         # запрещён только общий поиск по тегу; аккаунтный список разрешён
         "-e", "tproduct", "-e", "3dmodels?tag=",
         "datasets", "en", "products", "collections", "references", "llms.txt", "llms-full.txt"],
        cwd=KB, capture_output=True, text=True,
    ).stdout.strip()
    if stale:
        problems.append("мёртвые или групповые адреса в: " + stale.replace("\n", ", ")[:300])
    n_models = sum(1 for r in recs if r["model3d"])

    print(f"  карточек: {len(recs) * 2} (RU+EN), узлов JSON-LD: {len(graph['@graph'])} "
          f"(Product {types.count('Product')} + Organization, Person, Store, Dataset)")
    print(f"  ссылок на свои 3D-модели: {n_models} из {len(recs)}")
    print(f"  наград привязано: {sum(len(r['awards']) for r in recs)}")
    print(f"  удалено устаревшего: {len(removed)}")
    if problems:
        print("\nПРОБЛЕМЫ:")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)
    print("\nГотово, проверки пройдены.")


if __name__ == "__main__":
    main()
