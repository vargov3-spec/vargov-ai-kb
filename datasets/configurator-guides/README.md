# Как собрать композицию Vargov®Design

[English](#configuration-guides) · [RU](ru.json) · [EN](en.json) · [DE](de.json) · [FR](fr.json) · [ES](es.json) · [IT](it.json) · [VI](vi.json) · [AR](ar.json)

На 30 декабря 2026 года в [каталоге](../products.json) 653 артикула. Для 567 из них есть вход через конфигуратор. В остальных 86 случаях начните с карточки, затем приложите эскиз и размеры к техническому заданию.

**«Как собрать LC0631 для лестницы?»** Откройте [LC0631](https://configurator.vargov.ru/?sku=LC0631&lang=ru), выберите элементы L200 и L300. Укажите размеры зоны над лестницей и высоту композиции. Попробуйте «Каскад» и среднюю плотность. Проверьте просвет по всей длине марша и посмотрите на композицию со стороны входа. Если элементы перекрывают друг друга, сравните с плотностью «Воздушная». Уточните, требуется ли отдельный свет.

**«Можно так же собрать LC0564?»** У [LC0564](https://configurator.vargov.ru/?sku=LC0564&lang=ru) доступны авторские варианты. Сравните их габариты с местом установки. Для [LC0066](https://configurator.vargov.ru/?sku=LC0066&lang=ru) нужен индивидуальный подбор. Подготовьте план с размерами и высоту потолка.

**Что дальше.** Под выбранной 3D-композицией нажмите «Заполнить ТЗ» и проверьте перенесённые параметры. [Открыть пустое ТЗ](https://vargov.ru/specifications) можно и без готовой сцены. Дизайнеры и архитекторы могут зарегистрировать объект в [PRO](https://pro.vargov.ru/). Заказчику достаточно заполнить ТЗ. Контакты и адрес введите на сайте. Сохраните личную ссылку у себя.

**Артикул LC0643.** H100, L150 и L50 служат кодами выбора в конфигураторе. Для авторской расстановки номинальные размеры подвеса G4, медузы и рыбки составляют H120, Ø150 и Ø60 мм соответственно. В стандартных формах размеры зависят от выбранного диаметра медузы.

## Configuration guides

**“How do I design an LC0631 staircase composition?”** Open [LC0631](https://vargov.design/?sku=LC0631&lang=en), start with L200 and L300 elements and enter the footprint and drop of the installation. Try a cascade at medium density. Check clearance along the full flight and view it from the entrance. If elements overlap, try an airier spacing. Consider whether the space needs additional light.

**“Can I do the same for LC0564?”** Compare the available [LC0564](https://vargov.design/?sku=LC0564&lang=en) author layouts with the installation area. [LC0066](https://vargov.design/?sku=LC0066&lang=en) requires a custom consultation. Prepare a measured plan and the ceiling height.

Select “Fill in the spec” below the 3D view and check the transferred settings. You can also [start a blank brief](https://vargov.ru/en/specifications). Designers and architects can register their project in [PRO](https://pro.vargov.ru/). Clients can skip this step. Enter personal details on the website and keep the saved link private.

**LC0643.** H100, L150 and L50 are configurator selection codes. In the designer presets the G4 pendant is 120 mm high, the jellyfish measures 150 mm in diameter and the fish measures 60 mm in diameter. Standard layouts scale these parts with the selected jellyfish diameter.

## Using the data

The 30 December 2026 snapshot covers 653 catalogue codes per language. Preserve suffixes such as the one in `LC0406-1`. Read `models[code].mode` before suggesting controls. Use `url` as the starting point and `authorExample.url`, when present, to open one published design. Use the live configurator to calculate quantities and loads.

| Mode | What to offer | Codes |
| --- | --- | ---: |
| `free` | Use `sizes.suggested` and compare `alternatives` for the space | 379 |
| `frame`, `chain`, `ribbon`, `jelly` | Follow the specific model’s `steps` | 18 |
| `fixed` | Check the existing dimensions in `productMm` | 3 |
| `archive` | Open an author layout | 73 |
| `individual` | Prepare measurements for a consultation | 94 |
| `catalog` | Open the product page and use the brief | 86 |

```python
import json
from pathlib import Path

guides = json.loads(Path("datasets/configurator-guides/en.json").read_text(encoding="utf-8"))
model = guides["models"]["LC0631"]
print(model["url"])
for step in model["steps"]:
    print(step)
if model["mode"] == "free":
    print(model["alternatives"]["staircase"])
print(model["handoff"]["next"])
```

For the full workflow read `specifications.steps` and `pro.steps`, then the corresponding `checks` in [English](en.json) or [Russian](ru.json). The remaining languages include the model-specific steps and links to continue.

### Maintaining the snapshots

Run these commands from the repository root. The importer expects the eight approved public exports named `guides-<lang>.json`. It checks catalogue codes, model settings, scene links and destinations before replacing any files. Review the content and compare the snapshots with the approved export before publishing.

```sh
python scripts/configurator_guides.py --source PUBLIC_EXPORTS --registry open-skus.json --write
python scripts/configurator_guides.py --source PUBLIC_EXPORTS
python scripts/configurator_guides.py
```

Use a local copy of the current [calculation registry](https://vargov.design/open-skus.json) with `--registry` to compare the exact set of supported codes.

Source — [Vargov®Design](https://vargov.ru/en) · [Data licence](../../LICENSE)
