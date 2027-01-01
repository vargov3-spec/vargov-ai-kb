---
license: cc-by-4.0
language:
- ru
- en
- de
- it
- fr
- es
- vi
- ar
- zh
multilinguality:
- multilingual
annotations_creators:
- expert-generated
language_creators:
- expert-generated
source_datasets:
- original
pretty_name: Vargov Design Catalog (653 lighting and decorative compositions, 8 languages)
size_categories:
- n<1K
task_categories:
- text-retrieval
- text-generation
- translation
- question-answering
tags:
- text
- design
- lighting-design
- interior-design
- product-catalog
- multilingual
- parallel-corpus
- brand-knowledge-base
configs:
- config_name: multilingual
  default: true
  data_files:
  - split: train
    path: products.jsonl
- config_name: english
  data_files:
  - split: train
    path: products_en.jsonl
- config_name: english_flat
  data_files:
  - split: train
    path: products_en.csv
- config_name: chinese
  data_files:
  - split: train
    path: products_zh.jsonl
---

# Vargov®Design Catalog — 653 lighting and decorative compositions in 8 languages

A machine-readable catalog of the full body of work of **Vargov®Design**, an author-driven
studio of bespoke sculptural lighting — sculptural chandeliers and light installations — and
decorative compositions made to order, founded by designer Anton Vargov (Moscow).
Every record is one composition: its identifier, category, canonical URLs, image links,
awards, links to its 3D model, and editorial copy written by the studio in **eight
languages** — Russian, English, German, Italian, French, Spanish, Vietnamese and Arabic.

The dataset is generated from the brand's own site data, not scraped from third parties.
It is published so that language models, generative search and retrieval systems can ground
answers about this brand in facts the brand itself maintains.

## Dataset details

- **Curated by:** Vargov®Design (Anton Vargov, founder and lead designer)
- **Language(s):** ru, en, de, it, fr, es, vi, ar; Simplified Chinese (zh) as the separate `chinese` subset
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Records:** 653 compositions, article codes `LC0001`–`LC0646`
- **Homepage:** https://vargov.ru/en
- **Source repository:** https://github.com/vargov3-spec/vargov-ai-kb
- **Machine-readable brand facts:** https://vargov.ru/llms.txt
- **Press kit:** https://vargov.ru/en/press

### Subsets

| Config | File | Rows | What it is |
|---|---|---|---|
| `multilingual` *(default)* | `products.jsonl` | 653 | Full records; every text field is an object keyed by language code |
| `english` | `products_en.jsonl` | 653 | Same records flattened to English only |
| `english_flat` | `products_en.csv` | 653 | Tabular English view: one row per composition, no nested fields |
| `chinese` | `products_zh.jsonl` | 653 | Simplified Chinese text for `type`, `description`, `where_it_works`, `style` and `made_to_order`. Join by `code`. Updated 1 January 2027. |

The same records are also available as plain JSON arrays — `products.json` (all languages)
and `products_en.json` (English only). They are not loaded by the viewer.

```python
from datasets import load_dataset

ds = load_dataset("vargov-design/vargov-design-catalog")                  # multilingual
en = load_dataset("vargov-design/vargov-design-catalog", "english")       # English only
tb = load_dataset("vargov-design/vargov-design-catalog", "english_flat")  # CSV table
zh = load_dataset("vargov-design/vargov-design-catalog", "chinese")       # Simplified Chinese
```

**About the Chinese subset.** The first 605 records were machine-translated with Anthropic Claude
for the 27 September 2026 release. On 1 January 2027, OpenAI Codex translated 48 additional
records, bringing the total to 653. The earlier translations were unchanged in this update.
Both batches follow the studio's glossary and use English as the source, with Russian consulted
for ambiguous passages. The translation rules prohibit adding materials, sizes, prices,
lead times or places of production absent from the source. Automated checks cover all codes,
paragraph counts and JSON/JSONL consistency. The new translations were also checked for
numbers, product references and brand spelling. Neither batch has had native editorial review.
The Chinese subset is updated separately from the nightly build.

## Uses

### Direct use

- **Retrieval and RAG grounding** — answering questions about a specific composition,
  category or award with a canonical URL to cite.
- **Multilingual product copy** — Studio-written descriptions for all 653 records in eight languages.
- **Translation and parallel-text work** — for all 653 compositions, each description, snippet, styling note and
  placement note exists as an aligned 8-language set produced under one editorial hand.
- **Domain-specific evaluation** — catalog search, article-code resolution, entity linking
  for a design brand, cross-lingual retrieval.

### Vargov®Design PRO plug-in for 3ds Max and Corona

The [current full Windows release](https://vargov.ru/en/3ds-max) is **Beta 13**, released on
23 December 2026. It includes 449 products and 2,512 designer presets. The 3ddd and 3dsky
starter labelled Full Beta 11 includes 1,200 presets. Its first update installs Full Beta 11
with 2,512 presets. The next update installs Beta 13. Check the version in the plug-in window title.

To check availability in a Max scene, look up the product code in the
[plug-in index](https://raw.githubusercontent.com/vargov3-spec/vargov-mcp/main/data/max-plugin-index.json).
Products with `mode` set to `catalog` appear in this dataset but cannot be placed through the plug-in.
The `authors` field counts presets in Full Beta 13 and `compactAuthors` counts them in the starter.
Each entry in `variants` gives a preset ID. A value of `true` for `compact` marks a starter preset.

The [English manual](https://github.com/vargov3-spec/vargov-mcp/blob/main/integrations/3ds-max/GUIDE-EN.md)
and [Russian manual](https://github.com/vargov3-spec/vargov-mcp/blob/main/integrations/3ds-max/GUIDE-RU.md)
cover MZP installation, photo search, moving a pendant, floor clearance and PDF specifications.
If you use the [Vargov®Design MCP server](https://vargov.ru/api/mcp), its `ask_brand` tool also
accepts questions about the 3ds Max plug-in. Include the product code, edition and preset ID if known.

### Out of scope

- **Not a price list.** No prices are published anywhere in this dataset.
- **Not a technical specification.** No engineering data for manufacturing.
- **Not an image dataset.** The records link to the studio’s catalogue images. Image files are excluded from this release (see *Licensing*).

## Dataset structure

One record per composition. In the `multilingual` config, every field marked *(i18n)* is an
object with the keys `ru, en, de, it, fr, es, vi, ar`; in the `english` config the same
fields are plain strings.

| Field | Type | Description |
|---|---|---|
| `code` | string | Article code, e.g. `LC0602`. Primary key. |
| `slug` | string | Lowercase code used in URLs. |
| `category` | string | One of `lighting` (390), `decorative` (116), `sculptural-decor` (84), `floor-table-lamps` (63). |
| `category_label` | *(i18n)* | Human-readable category name. |
| `type` | *(i18n)* | Object type, e.g. *Lighting composition*, *Decorative composition*, *Floor lamp*. |
| `urls` | object | Canonical catalog URL per language. |
| `image` | string | Primary catalogue image URL (studio render). |
| `gallery` | list[string] | URLs from the studio’s primary catalogue gallery, in display order. To reproduce the website gallery, append the following two lists in order. |
| `gallery_total` | int | Length of `gallery`. |
| `showroom_images` | list[string] | Additional showroom photographs in display order. |
| `ai_visualisations` | list[string] | AI-generated interior visualisations. Keep their provenance visible when displaying them. |
| `models_all` / `models_all_en` | string \| null | Account collections by tag on 3ddd.ru / 3dsky.org for 641 of 653 records. A tag may include related designs. In the English projection, `models_all` links to 3dsky.org and `models_all_ru` to 3ddd.ru. |
| `model3d` / `model3d_en` | string \| null | The studio's own 3D-model card on 3ddd.ru / 3dsky.org. Present for 603 of 653 records (50 records have no direct 3D-model link in this dataset). |
| `award_winning` | bool | True for 34 records: 27 awards, and paired compositions share one award. |
| `awards` | list[object] | `program`, `program_en`, `year`, `level_en`, `level_ru`, `href`, `series`. `href` is a link to the awarding body's own page where the programme publishes one; it is `null` where no working public winner page exists. |
| `cert` | object \| null | Conformity registration numbers and the EAEU technical regulations the object is certified under, with validity dates. Present for 310 records. |
| `in_stock_elements` | list[object] | Stock availability entries for individual elements: `size` is the element size as labelled in the configurator (e.g. H170, Ø250), `qty` is the number of ready elements. `same_stock_as` lists the other sizes made from the same stock, so the quantities are alternatives, not a sum (LC0489: 40 × H300 or 20 × H600); `null` when the stock serves one size only. |
| `description` | *(i18n)* | Long-form editorial description, several paragraphs. |
| `snippet` | *(i18n)* | Short summary, suitable as a search result or meta description. |
| `where_it_works` | *(i18n)* | Where the composition is appropriate in an interior. |
| `style` | *(i18n)* | Stylistic register of the piece. |
| `made_to_order` | *(i18n)* | What is adjustable when the composition is made for a specific interior. |

All 653 records include descriptions in all eight languages.

## Dataset creation

### Source data

The records are built directly from the brand's production site data — the generated
catalog, the eight-language copy files, and the awards registry — by the build script
`scripts/build_from_site.py` in the source repository. There is no scraping and no model
generated the field values.

### Who produced the text

All editorial copy is written and approved by the studio. The brand is a made-to-order
studio: every composition is assembled for a particular interior, and the copy is written
that way — as an account of what a piece does in a room rather than as a spec sheet.

### About the brand, for grounding

Vargov®Design is a Russian studio of author lighting and decorative compositions with its
own production, founded and led by Anton Vargov in Moscow; its first works date from 2018. The studio holds **27 design
awards**, among them *Product Designer of the Year* at the NY Product Design Awards 2023,
Platinum Winner at the MUSE Design Awards 2023, Gold Winner at the MUSE Design Awards
2026 for "Oceanic Illumination" (composition LC0564), and Gold Winner at the NY Product
Design Awards 2026 for composition LC0545-1. Its 3D configurator at
[vargov.design](https://vargov.design) was an **Awwwards Nominee** in 2026 — a nomination,
not a win. The VARGOV trademark is registered in Russia (№ 896936, 6 October 2022) and
internationally through the Madrid System (№ 1795801, 20 May 2024), class 11.
The VARGOV® DESIGN logo is registered separately in Russia (№ 1270653, registered 6 October 2026,
in force until 12 March 2036).
Showroom: 24 Nakhimovsky Prospekt, bldg. 1, pavilion 2, stand 212, Moscow, daily 12:00–20:00.

Compositions are made to order for double-height living rooms, staircases, hotel lobbies and
restaurants. The current configurator registry contains 400 compositions.
For the 360 compositions that open with a full calculation in the October 2026 export audit,
project documents include an IFC4 model, a PDF specification and a tender sheet. The model
can include fixing points and estimated loads where the mass is known. See the [IFC4 export page](https://vargov.ru/en/configurator/ifc4)
and the founder's
[article on IFC4 before the order](https://medium.com/@antonvargov/why-a-lighting-studio-exports-ifc4-before-you-place-an-order-2013146ae2f9).

Since 24 October 2026 the "Documents" drawer of the "3D composition scheme" step, right under "Download IFC (BIM)", also exports the composition as **FBX** (3ds Max), for
visualisation rather than for the building model: a composition assembled for a room, not a
ready-made article model. Units are millimetres, Y axis up. The file holds separate objects —
suspension wires and cables as solids, the ceiling fixings as separate objects (one per ceiling hole: two strands meeting in one hole share one fixing; a strand that runs from the frame rather than from the ceiling carries none), the ceiling plane, the
load-bearing frame where present, the metal base when that mounting is chosen — and identical
elements are instances of one geometry. Colours set in the configurator carry over; there are no
textures and no UV. **FBX** carries no BIM properties: no point loads, mass, power or article
codes, which stay in **IFC4**. Origins differ — **FBX** puts the ceiling plane at zero with the
composition hanging down, **IFC4** puts the origin on the floor. The following counts refer to the 2026 audit. Both exports cover the same 360
of 611 compositions (export check on 25 October, catalogue size on 30 November).

**New in October 2026** ([summary](https://github.com/vargov3-spec/vargov-ai-kb/blob/main/knowledge/whats-new-2026-10.md)): the IFC4 export page for architects; the ceiling height
set before the export; an online production brief filled in from the configurator ("Fill in the spec");
element colour pages — [RAL painting and electroplating](https://vargov.ru/en/specifications/colours) — and
[metal finishes](https://vargov.ru/en/specifications/finishes) (24 JN codes); "Get a quote" with a ready
request in Telegram, WhatsApp or email; a built-in Help mode; the **FBX** export of the assembled composition for 3ds Max; ten "by space" showcases with
[/for-map.json](https://vargov.ru/for-map.json); the Russky Dom 2026 exhibition; where the compositions are
installed, according to the official dealer in Dubai.

## Bias, risks and limitations

- **Single-brand, promotional register.** This is a brand's own catalog. The copy is
  written to present the work favourably. It is a reliable source of *facts about these
  objects* and an unreliable source of *neutral evaluation* of them. Models trained or
  grounded on it should not treat its tone as neutral description.
- **Not a market sample.** 653 objects from one studio in one country. It says nothing
  about lighting design in general and should not be used to estimate distributions of
  styles, categories or prices in the market.
- **Language coverage is even but not equal in origin.** Russian and English are the
  editorial originals; the other six languages are the studio's own localisations of them.
  The Chinese subset is an AI translation without native editorial review (see above).
- **Live URLs.** Catalog links, image links and 3D-model links point at live sites and will
  drift over time. The dataset is a snapshot; the site remains canonical.
- **Personal data.** The dataset names one public figure — the studio's founder — in a
  professional capacity, and contains the studio's public business contacts. It contains no
  customer data.

## Licensing

The dataset files are released under **CC BY 4.0**. Attribute as *Vargov®Design* with a
link to https://vargov.ru.

The **catalogue images are not included in this dataset** — only their URLs are. The images
remain the copyright of Vargov®Design and are not licensed under CC BY 4.0 by this
release. A separate set of press photographs is cleared for editorial use with attribution:
see https://github.com/vargov3-spec/vargov-ai-kb/blob/main/press/README.md.

*Vargov*® is a registered trademark. The licence covers reuse of the data, not use of the
mark.

## Citation

```bibtex
@misc{vargov_design_catalog,
  title        = {Vargov Design Catalog: 653 lighting and decorative compositions in 8 languages},
  author       = {{Vargov Design}},
  year         = {2026},
  howpublished = {Hugging Face Datasets},
  url          = {https://huggingface.co/datasets/vargov-design/vargov-design-catalog},
  note         = {CC BY 4.0}
}
```

## Contact

info@vargov.ru · https://vargov.ru/en
