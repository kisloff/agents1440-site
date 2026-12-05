#!/usr/bin/env python3
"""Generates the static site: English at /, Russian at /ru/.  Run: python3 build.py"""
import html, pathlib, shutil

OUT = pathlib.Path(__file__).parent / "dist"
DOMAIN = "https://agents1440.com"
EPUB_DOMAIN = "https://epub-read-aloud.agents1440.com"

# Fill these in when the files / checkout exist. Empty => button shows "Coming soon".
LINKS = {
    "epub_mac": "",       # DMG or checkout URL
    "epub_android": "",   # APK or checkout URL
    "cleaner_mac": "",    # DMG or checkout URL
    "epub_appstore": "",  # App Store URL (iPhone/Mac)
    "epub_play": "",      # Google Play URL
}

T = {
 "en": {
  "lang": "en", "prefix": "", "other": "ru", "other_name": "Русский",
  "brand": "Agents1440",
  "nav": ["Apps", "EPUB Read Aloud", "Desktop Cleaner", "Privacy"],
  "home_title": "Agents1440 — Mac and Android apps",
  "home_h": "Small, quiet apps that do one job well.",
  "home_p": "Listen to your own books. Free up disk space on your Mac. No accounts, no clutter.",
  "soon": "Coming soon", "learn": "Learn more",
  "epub_name": "EPUB Read Aloud",
  "epub_tag": "Listen to your own EPUB books — on a walk, on the train, between tasks.",
  "epub_card": "Listen to your own EPUB books while you commute, walk or work out.",
  "epub_plat": "macOS · Android",
  "cleaner_name": "Desktop Cleaner",
  "cleaner_tag": "See exactly what fills your Mac and free it up safely.",
  "cleaner_card": "See what fills your Mac, and clear caches and old versions safely.",
  "cleaner_plat": "macOS",
  "dl_mac": "Download for Mac", "dl_android": "Download APK for Android",
  "buy_mac": "Get for Mac", "buy_cleaner": "Get Desktop Cleaner",
  "stores_h": "Also in the stores",
  "stores_p": "The App Store and Google Play versions are on their way.",
  "appstore": "App Store", "play": "Google Play",
  "epub_h2": "Your books, read to you",
  "epub_body": [
    "Busy days push reading to the bottom of the list, and by evening you may not want another screen. EPUB Read Aloud lets you listen to your own EPUB books instead.",
    "A pause doesn't mean losing your place: the app remembers where you stopped. If you lose the thread, rewind a little and settle back into the story.",
    "Choose a voice and pace that feel right to you. Your book will be there whenever you're ready.",
  ],
  "epub_feats_h": "What it does",
  "epub_feats": [
    ("Your own books", "Open any DRM-free EPUB from your files. The app keeps its own copy and remembers your place."),
    ("Follow along", "The current word is highlighted in the read-along text, with the book's pictures and contents beside it."),
    ("Voice and pace", "Uses the system voices for the book's language. Speed from 0.8× to 2×, three pitch settings."),
    ("Many languages", "Reads in around 50 languages and dialects, depending on the voices installed on your device."),
  ],
  "shots_h": "Screenshots",
  "cleaner_h2": "Know what's using your disk",
  "cleaner_body": [
    "Desktop Cleaner scans your Mac and breaks used space into clear groups, so the numbers add up and you can see what is safe to remove.",
    "Nothing is deleted until you confirm it, and files go to the Trash first.",
  ],
  "cleaner_feats_h": "What it does",
  "cleaner_feats": [
    ("Honest totals", "Used space is split into categories that add up to what macOS reports."),
    ("Rebuildable data", "Caches and build files that apps recreate on their own, and out-of-date versions of apps and tools."),
    ("Smart Cleanup", "One place to review suggested clean-ups and see the total you can free."),
    ("Growth tracking", "Optional background tracking shows which folders grow over time."),
    ("Local AI models", "Finds locally stored AI models and compiled model caches."),
    ("You stay in control", "Review first, confirm, then move to Trash."),
  ],
  "cleaner_note": "Needs Full Disk Access to see every folder. Requires macOS 14 or later.",
  "privacy_h": "Privacy",
  "privacy_draft": "Draft — to be reviewed before publishing.",
  "privacy_body": [
    "Your books and your files stay on your device. The apps do not upload them.",
    "TODO: describe exactly what usage statistics are collected (Amplitude), whether they are optional, what the checkout provider receives, and how to contact us.",
  ],
  "contact": "Contact", "email": "TODO@example.com",
  "footer": "© 2026 Agents1440",
 },
 "ru": {
  "lang": "ru", "prefix": "ru/", "other": "en", "other_name": "English",
  "brand": "Agents1440",
  "nav": ["Приложения", "EPUB Read Aloud", "Desktop Cleaner", "Конфиденциальность"],
  "home_title": "Agents1440 — приложения для Mac и Android",
  "home_h": "Небольшие тихие приложения, которые хорошо делают одно дело.",
  "home_p": "Слушайте свои книги. Освобождайте место на Mac. Без аккаунтов и лишнего шума.",
  "soon": "Скоро", "learn": "Подробнее",
  "epub_name": "EPUB Read Aloud",
  "epub_tag": "Слушайте свои EPUB-книги — на прогулке, в дороге, между делами.",
  "epub_card": "Слушайте свои EPUB-книги в дороге, на прогулке и во время тренировки.",
  "epub_plat": "macOS · Android",
  "cleaner_name": "Desktop Cleaner",
  "cleaner_tag": "Поймите, что занимает место на Mac, и безопасно освободите его.",
  "cleaner_card": "Покажет, что занимает место на Mac, и безопасно очистит кэши и старые версии.",
  "cleaner_plat": "macOS",
  "dl_mac": "Скачать для Mac", "dl_android": "Скачать APK для Android",
  "buy_mac": "Получить для Mac", "buy_cleaner": "Получить Desktop Cleaner",
  "stores_h": "Скоро и в магазинах",
  "stores_p": "Версии для App Store и Google Play уже на подходе.",
  "appstore": "App Store", "play": "Google Play",
  "epub_h2": "Ваши книги — вслух",
  "epub_body": [
    "Когда день заполнен делами, чтение откладывается на потом, а вечером не всегда хочется смотреть в экран. EPUB Read Aloud читает ваши EPUB-книги вслух.",
    "Пауза не значит, что придётся искать место заново: приложение запоминает, где вы остановились. Потеряли нить — перемотайте немного назад.",
    "Подберите голос и темп под себя. Книга подождёт, пока вы будете готовы вернуться.",
  ],
  "epub_feats_h": "Что умеет",
  "epub_feats": [
    ("Ваши книги", "Открывайте любые EPUB без DRM из файлов. Приложение хранит свою копию и помнит место."),
    ("Читайте вместе", "Текущее слово подсвечивается в тексте, рядом — иллюстрации книги и оглавление."),
    ("Голос и темп", "Системные голоса для языка книги. Скорость от 0,8× до 2×, три варианта тона."),
    ("Много языков", "Около 50 языков и вариантов — по голосам, установленным на устройстве."),
  ],
  "shots_h": "Скриншоты",
  "cleaner_h2": "Знайте, что занимает диск",
  "cleaner_body": [
    "Desktop Cleaner сканирует Mac и делит занятое место на понятные группы: цифры сходятся, и видно, что можно удалить без риска.",
    "Ничего не удаляется без вашего подтверждения, а файлы сначала попадают в Корзину.",
  ],
  "cleaner_feats_h": "Что умеет",
  "cleaner_feats": [
    ("Честные итоги", "Занятое место делится на категории, которые в сумме дают то, что показывает macOS."),
    ("Восстанавливаемое", "Кэши и файлы сборки, которые приложения создадут заново, и устаревшие версии программ и инструментов."),
    ("Умная очистка", "Одно место, где видны рекомендации и общий объём, который можно освободить."),
    ("Рост папок", "Необязательное фоновое отслеживание показывает, какие папки растут."),
    ("Локальные ИИ-модели", "Находит локальные ИИ-модели и кэши скомпилированных моделей."),
    ("Вы за рулём", "Сначала просмотр, затем подтверждение, затем перенос в Корзину."),
  ],
  "cleaner_note": "Для просмотра всех папок нужен Полный доступ к диску. Требуется macOS 14 или новее.",
  "privacy_h": "Конфиденциальность",
  "privacy_draft": "Черновик — перед публикацией нужно проверить.",
  "privacy_body": [
    "Ваши книги и файлы остаются на вашем устройстве. Приложения их не загружают.",
    "TODO: описать, какая статистика использования собирается (Amplitude), необязательна ли она, что получает платёжный сервис и как с нами связаться.",
  ],
  "contact": "Связаться", "email": "TODO@example.com",
  "footer": "© 2026 Agents1440",
 },
}

CSS = """
:root{--bg:#f6f4ee;--fg:#1d1d1b;--mut:#5c5d57;--card:#fffdf8;--line:rgba(0,0,0,.12);--acc:#2f78ee;--accfg:#fff}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#1c1b19;--fg:#f1efe8;--mut:#a8a7a1;--card:#262522;--line:rgba(255,255,255,.14);--acc:#6aa2ff;--accfg:#10131a}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
.serif,h1,h2{font-family:"New York",ui-serif,Georgia,"Times New Roman",serif}
a{color:var(--acc)}
.wrap{max-width:960px;margin:0 auto;padding:0 20px}
header{border-bottom:1px solid var(--line)}
header .wrap{display:flex;gap:20px;align-items:center;flex-wrap:wrap;padding-top:14px;padding-bottom:14px}
.brand{font-weight:700;color:var(--fg);text-decoration:none;margin-right:auto}
nav a{color:var(--mut);text-decoration:none;margin-right:16px;font-size:15px}
nav a:hover{color:var(--fg)}
.lang{font-size:14px}
h1{font-size:clamp(32px,6vw,52px);line-height:1.1;margin:56px 0 16px;letter-spacing:-.01em}
h2{font-size:28px;margin:48px 0 12px}
.lead{font-size:20px;color:var(--mut);max-width:640px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;margin:32px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px;display:flex;flex-direction:column;gap:8px}
.card h3{margin:0;font-size:22px}.card p{margin:0;color:var(--mut)}
.plat{font-size:13px;color:var(--mut);text-transform:uppercase;letter-spacing:.06em}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin:20px 0}
.btn{display:inline-block;padding:12px 20px;border-radius:999px;background:var(--acc);color:var(--accfg);text-decoration:none;font-weight:600;font-size:16px}
.btn.off{background:transparent;color:var(--mut);border:1px dashed var(--line);cursor:default}
.btn.ghost{background:transparent;color:var(--acc);border:1px solid var(--acc)}
.hero{display:flex;gap:28px;align-items:center;flex-wrap:wrap}
.hero img.icon{width:112px;height:112px;border-radius:25px;box-shadow:0 6px 24px rgba(0,0,0,.18)}
.feats{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin:16px 0}
.feat{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px}
.feat b{display:block;margin-bottom:4px}.feat span{color:var(--mut);font-size:16px}
.shots{display:flex;gap:16px;overflow-x:auto;padding:8px 0 16px;scroll-snap-type:x mandatory}
.shots img{height:480px;width:auto;border-radius:22px;border:1px solid var(--line);scroll-snap-align:start}
.note{color:var(--mut);font-size:15px}
.stores{margin-top:40px;padding:20px;border:1px dashed var(--line);border-radius:14px}
footer{margin-top:72px;border-top:1px solid var(--line);padding:24px 0 40px;color:var(--mut);font-size:14px}
.draft{background:#fff3cd;color:#5c4400;padding:8px 12px;border-radius:8px;display:inline-block;font-size:14px}
"""

def e(s): return html.escape(s, quote=True)

def btn(label, url, cls=""):
    if url:
        return f'<a class="btn {cls}" href="{e(url)}">{e(label)}</a>'
    return f'<span class="btn off" aria-disabled="true">{e(label)} · {{soon}}</span>'

def page(lang, name, title, desc, body, site="main"):
    t = T[lang]
    pre = "" if lang == "en" else "../"       # path from this lang's root to site root
    own = t["prefix"]
    other = T[t["other"]]
    other_href = (("ru/" if t["other"] == "ru" else "../") + ("" if name == "index" else name + ".html")) if name != "index" else ("ru/" if t["other"] == "ru" else "../")
    if name != "index":
        other_href = ("ru/" if t["other"] == "ru" else "../") + name + ".html"
    sub = "" if lang == "en" else "ru/"
    if site == "main":
        items = [("index.html", 0), (EPUB_DOMAIN + "/" + sub, 1), ("desktop-cleaner.html", 2), ("privacy.html", 3)]
        base = DOMAIN; brand_href = "index.html"
    else:
        items = [(DOMAIN + "/" + sub, 0), ("index.html", 1), ("privacy.html", 3)]
        base = EPUB_DOMAIN; brand_href = DOMAIN + "/" + sub
    nav = "".join(f'<a href="{h}">{e(t["nav"][i])}</a>' for h, i in items)
    page_path = "" if name == "index" else f"{name}.html"
    alt_en = f"{base}/{page_path}"; alt_ru = f"{base}/ru/{page_path}"
    out = f"""<!doctype html>
<html lang="{t['lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{base}/{sub}{page_path}">
<link rel="alternate" hreflang="en" href="{alt_en}"><link rel="alternate" hreflang="ru" href="{alt_ru}">
<link rel="stylesheet" href="{pre}style.css">
<link rel="icon" href="{pre}assets/epub-icon.png">
</head><body>
<header><div class="wrap"><a class="brand" href="{brand_href}">{e(t['brand'])}</a><nav>{nav}</nav>
<a class="lang" href="{other_href}" hreflang="{t['other']}">{e(t['other_name'])}</a></div></header>
<main class="wrap">{body.replace('{pre}', pre)}</main>
<footer><div class="wrap">{e(t['footer'])} · <a href="privacy.html">{e(t['nav'][3])}</a> · {e(t['contact'])}: {e(t['email'])}</div></footer>
</body></html>"""
    return out.replace("{soon}", e(t["soon"]))

def feats(items):
    return '<div class="feats">' + "".join(f'<div class="feat"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in items) + "</div>"

def build(lang, site):
    t = T[lang]
    root = OUT / site
    d = root / ("" if lang == "en" else "ru"); d.mkdir(parents=True, exist_ok=True)
    sub = "" if lang == "en" else "ru/"
    title_sfx = " — Agents1440"
    pv = f"""<h1>{e(t['privacy_h'])}</h1><p><span class="draft">{e(t['privacy_draft'])}</span></p>
{''.join(f'<p>{e(p)}</p>' for p in t['privacy_body'])}"""
    (d / "privacy.html").write_text(page(lang, "privacy", t["privacy_h"] + title_sfx, t["privacy_h"], pv, site))
    if site == "main":
        home = f"""<h1>{e(t['home_h'])}</h1><p class="lead">{e(t['home_p'])}</p>
<div class="cards">
<div class="card"><span class="plat">{e(t['epub_plat'])}</span><h3>{e(t['epub_name'])}</h3><p>{e(t['epub_card'])}</p>
<div class="btns"><a class="btn" href="{EPUB_DOMAIN}/{sub}">{e(t['learn'])}</a></div></div>
<div class="card"><span class="plat">{e(t['cleaner_plat'])}</span><h3>{e(t['cleaner_name'])}</h3><p>{e(t['cleaner_card'])}</p>
<div class="btns"><a class="btn" href="desktop-cleaner.html">{e(t['learn'])}</a></div></div></div>"""
        (d / "index.html").write_text(page(lang, "index", t["home_title"], t["home_p"], home, site))
        cl = f"""<h1>{e(t['cleaner_name'])}</h1><p class="lead">{e(t['cleaner_tag'])}</p>
<div class="btns">{btn(t['buy_cleaner'], LINKS['cleaner_mac'])}</div>
<h2>{e(t['cleaner_h2'])}</h2>{''.join(f'<p>{e(p)}</p>' for p in t['cleaner_body'])}
<h2>{e(t['cleaner_feats_h'])}</h2>{feats(t['cleaner_feats'])}<p class="note">{e(t['cleaner_note'])}</p>"""
        (d / "desktop-cleaner.html").write_text(page(lang, "desktop-cleaner", t['cleaner_name'] + title_sfx, t["cleaner_tag"], cl, site))
    else:
        shots = "".join(f'<img src="{{pre}}assets/{f}" alt="" loading="lazy">' for f in
                        ["01-read-along-with-illustrations.jpg", "02-open-epub-from-files.jpg", "03-speech-settings.jpg"])
        epub = f"""<div class="hero"><img class="icon" src="{{pre}}assets/epub-icon.png" alt="">
<div><h1 style="margin-top:0">{e(t['epub_name'])}</h1><p class="lead">{e(t['epub_tag'])}</p></div></div>
<div class="btns">{btn(t['dl_mac'], LINKS['epub_mac'])}{btn(t['dl_android'], LINKS['epub_android'])}</div>
<h2>{e(t['epub_h2'])}</h2>{''.join(f'<p>{e(p)}</p>' for p in t['epub_body'])}
<h2>{e(t['epub_feats_h'])}</h2>{feats(t['epub_feats'])}
<h2>{e(t['shots_h'])}</h2><div class="shots">{shots}</div>
<div class="stores"><b>{e(t['stores_h'])}</b><p class="note">{e(t['stores_p'])}</p>
<div class="btns">{btn(t['appstore'], LINKS['epub_appstore'], 'ghost')}{btn(t['play'], LINKS['epub_play'], 'ghost')}</div></div>"""
        (d / "index.html").write_text(page(lang, "index", t['epub_name'] + title_sfx, t["epub_tag"], epub, site))

if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir()
for site in ("main", "epub"):
    shutil.copytree(pathlib.Path(__file__).parent / "assets", OUT / site / "assets")
    (OUT / site).mkdir(exist_ok=True)
    (OUT / site / "style.css").write_text(CSS)
    for l in T: build(l, site)
print("built", OUT)
