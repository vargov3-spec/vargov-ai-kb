"""
Мониторинг целостности vargov.ru, configurator.vargov.ru и vargov.design.

Скачивает страницы сайта (из sitemap.xml) и их JS-бандлы, извлекает все
внешние домены и сверяет с белым списком. Появление нового домена — признак
внедрения чужого кода (пиксель, «ловец номеров», подменённый счётчик).

Два уровня строгости:
  - script/iframe/preconnect (исполняемое/загружаемое) — строгий список SCRIPT_ALLOWLIST;
  - обычные ссылки (href) — более широкий DOMAIN_ALLOWLIST.

Дополнительно сверяет ID счётчиков Яндекс.Метрики с ожидаемыми: чужой или
подменённый счётчик отдаёт поведение посетителей (вебвизор) постороннему аккаунту.

Output: scan/security_report.md. Exit code 1 при любом нарушении — чтобы
GitHub Action упал и владелец получил уведомление.
"""
import re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCAN_DIR = ROOT / "scan"
SCAN_DIR.mkdir(exist_ok=True)
REPORT = SCAN_DIR / "security_report.md"

SITEMAP_URL = "https://vargov.ru/sitemap.xml"
# vargov.design (конфигуратор на Netlify) добавлен 04.10.2026 по аудиту 03.10 (A302): до этого
# его главная и бандлы не сверялись. Обход — одна страница и её JS раз в неделю.
EXTRA_PAGES = ["https://configurator.vargov.ru/", "https://vargov.design/"]
MAX_PAGES = 8   # было 40: вместе с 8 потоками такой обход упирался в ограничение частоты запросов сервера
MAX_JS_PER_HOST = 10

# Домены, которым разрешено отдавать скрипты/фреймы/preconnect.
SCRIPT_ALLOWLIST = {
    "vargov.ru", "www.vargov.ru", "configurator.vargov.ru",
    "vargov.design",                     # свой конфигуратор (Netlify), страница в EXTRA_PAGES
    "mc.yandex.ru",                      # Яндекс.Метрика
    "static.tildacdn.com", "thumb.tildacdn.com",  # фото товаров конфигуратора
}

# Домены, на которые разрешены обычные ссылки (href) и упоминания в JS.
#
# Список пополнен 08.09.2026. Проверка падала не на взломе: 05.09 на сайте
# появились страница наград со ссылками на первоисточники и расширенный узел
# sameAs, и два десятка законных доменов оказались «новыми». Еженедельная ложная
# тревога хуже отсутствия тревоги — к ней привыкают и перестают читать.
# Все домены ниже проверены одиночными запросами к живым страницам 08.09.2026.
DOMAIN_ALLOWLIST = SCRIPT_ALLOWLIST | {
    "vargov.design",
    "t.me", "wa.me", "www.youtube.com", "rutube.ru", "i.ytimg.com",
    "schema.org", "www.w3.org", "nextjs.org", "react.dev", "reactjs.org", "github.com",
    # Свои площадки 3D-моделей: 3ddd и 3dsky — аккаунты владельца (подтверждено 08.09.2026).
    "3ddd.ru", "3dsky.org",
    # Страницы премий, на которые ссылается /awards как на первоисточник.
    "design.museaward.com", "nydesignawards.com", "thelondondesignawards.com",
    "www.idesignawards.com", "litawards.com", "loopdesignawards.com",
    "bltawards.com", "www.sitaward.com", "www.productdesignaward.eu",
    "luxurylifestyleawards.com", "ad-c.org", "architecture-collection.com",
    "www.awwwards.com",
    # Реестры и справочники, которыми подтверждаются факты о бренде.
    "fips.ru", "www3.wipo.int", "www.wikidata.org", "vnisi.ru",
    # Соцсети бренда из sameAs.
    "www.facebook.com", "www.instagram.com", "www.pinterest.com",
    # Свои публикации и профили, добавлены сайтом в октябре 2026: Medium (@antonvargov и статья
    # про IFC4), LinkedIn (профиль Антона Варгова и та же статья), Hugging Face (набор данных
    # vargov-design). Тревога 12.10.2026 была на них; ссылки сверены с живыми страницами 13.10.2026.
    "medium.com", "www.linkedin.com", "huggingface.co",
    # Sketchfab — аккаунт владельца, сайт добавил ссылку в sameAs в октябре 2026.
    # Тревога 19.10.2026 была на ней; на главной стоит https://sketchfab.com/vargov (проверено 19.10.2026).
    "sketchfab.com",
    # Карточки на картах (hasMap на /showroom).
    "www.google.com", "yandex.ru",
    # MAX — мессенджер бренда (подвал и контакты, 20.11.2026); реестр MCP и npm — ссылки на свой
    # MCP-сервер со страницы /ai-agents (19.11.2026). Тревога 23.11.2026 была на них; ссылки есть
    # в коде сайта (seo.ts, aiAgentsPage.ts), внесены по слову владельца 23.11.2026.
    "max.ru", "registry.modelcontextprotocol.io", "www.npmjs.com",
}

# Ожидаемый счётчик Метрики: 111091941 — vargov.ru. Больше никаких.
#
# 11.10.2026 Метрика из конфигуратора снята целиком (решение владельца: «не будем
# собирать метрику в конфигураторе чтобы не делать баннер cookie»; коммит b1eac99b
# в конфигураторе). Номер 110741646 отсюда убран: если счётчик вернётся на
# configurator.vargov.ru или vargov.design, проверка должна поднять тревогу, а не
# пропустить его молча. mc.yandex.ru остаётся в SCRIPT_ALLOWLIST ради vargov.ru.
#
# История ниже — до 11.10.2026.
# Номер конфигуратора обновлён 08.09.2026 после проверки у владельца счётчика.
# Здесь стоял 89943818 с подписью «счётчик владельца» — и подпись была неверной:
# по списку Метрики его завёл служебный аккаунт Яндекс.Бизнеса под карточку
# организации. Своих целей там не создать, а доступ на просмотр Бизнес раздаёт
# всем, кого привязали к карточке. То есть тревога «чужой аккаунт видит поведение
# посетителей» была справедлива как раз для старого номера, а не для нового.
# Собственный счётчик конфигуратора при этом показывал ноль визитов за квартал:
# на него никто не ссылался, хотя переходов с сайта было 207.
# Смена штатная: коммит 38ac9ee4 в конфигураторе от 30.08.2026, номер лежит в
# одном месте — YM_ID в src/metrika.ts, оттуда подставляется в index.html и в
# статические страницы /sku/. История до 30.08 осталась в 89943818.
EXPECTED_METRIKA_IDS = {"111091941"}

URL_RE = re.compile(r'https?:(?:\\/\\/|//)([a-zA-Z0-9.-]+\.[a-z]{2,})')
SCRIPT_SRC_RE = re.compile(r'<script[^>]+src="(https?://[^"]+)"', re.I)
IFRAME_SRC_RE = re.compile(r'<iframe[^>]+src="(https?://[^"]+)"', re.I)
PRECONNECT_RE = re.compile(r'<link[^>]+rel="(?:preconnect|dns-prefetch)"[^>]+href="(https?://[^"]+)"', re.I)
LOCAL_JS_RE = re.compile(r'(?:src="|href=")(/(?:_next/static|assets)/[^"]+\.js)"')
METRIKA_ID_RE = re.compile(r'(?:tag\.js\?id=|ym\(\s*)(\d{6,})')

# В шейдере PMREM из Three.js это библиографическая ссылка (отчёт 07.12.2026).
THREE_BUNDLE_RE = re.compile(r"https://(?:configurator\.vargov\.ru|vargov\.design)/assets/three-[A-Za-z0-9_-]+\.js")
GGX_CITATION = (
    '\n\t\t\t// "Sampling the GGX Distribution of Visible Normals"'
    '\n\t\t\t// https://jcgt.org/published/0007/04/01/\n'
)


def js_hosts(js_url, source):
    if THREE_BUNDLE_RE.fullmatch(js_url):
        source = source.replace(GGX_CITATION, "\n", 1)
    return URL_RE.findall(source)


def curl(url, max_time=30):
    time.sleep(1.5)  # пауза между обращениями: сервер ограничивает частоту запросов
    r = subprocess.run(
        ["curl", "-sS", "-L", "--max-time", str(max_time), "-A", "Mozilla/5.0", url],
        capture_output=True, timeout=max_time + 10)
    return r.stdout.decode("utf-8", errors="ignore") if r.returncode == 0 else ""


def host_of(url):
    m = re.match(r'https?://([^/]+)', url)
    return m.group(1).lower() if m else ""


def main():
    sitemap = curl(SITEMAP_URL)
    pages = re.findall(r'<loc>([^<]+)</loc>', sitemap)[:MAX_PAGES] + EXTRA_PAGES
    if len(pages) <= len(EXTRA_PAGES):
        print("WARN: sitemap пуст или недоступен", file=sys.stderr)

    script_hosts, all_hosts, metrika_ids = {}, {}, {}
    fetched_pages = 0

    with ThreadPoolExecutor(max_workers=1) as pool:  # последовательно: сервер ограничивает частоту запросов
        page_bodies = list(zip(pages, pool.map(curl, pages)))

        js_urls = set()
        for page, html in page_bodies:
            if not html:
                print(f"WARN: не скачалась {page}", file=sys.stderr)
                continue
            fetched_pages += 1
            origin = "https://" + host_of(page)
            for rx in (SCRIPT_SRC_RE, IFRAME_SRC_RE, PRECONNECT_RE):
                for u in rx.findall(html):
                    script_hosts.setdefault(host_of(u), set()).add(page)
            for h in URL_RE.findall(html):
                all_hosts.setdefault(h.lower(), set()).add(page)
            for mid in METRIKA_ID_RE.findall(html):
                metrika_ids.setdefault(mid, set()).add(page)
            # Свои JS-бандлы тоже проверяем на зашитые внешние адреса.
            for jp in LOCAL_JS_RE.findall(html)[:MAX_JS_PER_HOST]:
                js_urls.add(origin + jp)

        seen_js = sorted(js_urls)
        for js_url, js in zip(seen_js, pool.map(curl, seen_js)):
            for h in js_hosts(js_url, js):
                all_hosts.setdefault(h.lower(), set()).add(js_url)
            for mid in METRIKA_ID_RE.findall(js):
                metrika_ids.setdefault(mid, set()).add(js_url)

    # Защита от ложного «всё чисто»: если сайт не отвечает, это тоже тревога.
    if fetched_pages < 5 or not seen_js:
        REPORT.write_text(
            f"# Отчёт мониторинга целостности сайта\n\n"
            f"ОШИБКА: сайт недоступен для проверки (страниц: {fetched_pages}, "
            f"JS: {len(seen_js)}) — результат недостоверен.\n", encoding="utf-8")
        print(REPORT.read_text(encoding="utf-8"))
        sys.exit(1)

    def own(h):
        return h == "vargov.ru" or h.endswith(".vargov.ru")

    bad_scripts = {h: p for h, p in script_hosts.items()
                   if h and not own(h) and h not in SCRIPT_ALLOWLIST}
    bad_domains = {h: p for h, p in all_hosts.items()
                   if h and not own(h) and h not in DOMAIN_ALLOWLIST}
    bad_metrika = {i: p for i, p in metrika_ids.items()
                   if i not in EXPECTED_METRIKA_IDS}

    lines = ["# Отчёт мониторинга целостности сайта", "",
             f"Страниц проверено: {len(pages)}, JS-файлов: {len(seen_js)}", ""]
    ok = True
    if bad_scripts:
        ok = False
        lines.append("## ТРЕВОГА: скрипты/фреймы с неизвестных доменов")
        for h, p in sorted(bad_scripts.items()):
            lines.append(f"- `{h}` — {', '.join(sorted(p)[:3])}")
        lines.append("")
    if bad_metrika:
        ok = False
        lines.append("## ТРЕВОГА: неожиданный счётчик Яндекс.Метрики")
        for i, p in sorted(bad_metrika.items()):
            lines.append(f"- id `{i}` — {', '.join(sorted(p)[:3])}")
        lines.append("")
    if bad_domains:
        ok = False
        lines.append("## Внимание: новые внешние домены (ссылки/упоминания)")
        for h, p in sorted(bad_domains.items()):
            lines.append(f"- `{h}` — {', '.join(sorted(p)[:3])}")
        lines.append("")
    if ok:
        lines.append("Нарушений нет: все внешние домены и счётчики Метрики соответствуют белому списку.")
        lines.append("")
        lines.append("Найденные внешние домены: " + ", ".join(sorted(h for h in all_hosts if not own(h))))

    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
