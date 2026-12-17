#!/usr/bin/env python3
"""Generates the static site: English at /, Russian at /ru/.  Run: python3 build.py

Two sites share one design (mockups/shared.css):
  main  -> agents1440.com                 brand page + legal pages
  epub  -> epub-read-aloud.agents1440.com product page, price, legal pages
"""
import html, pathlib, shutil

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "dist"
DOMAIN = "https://agents1440.com"
EPUB_DOMAIN = "https://epub-read-aloud.agents1440.com"
EMAIL = "support@agents1440.com"   # must match Support Email in the Creem profile
PRICE = "$4.99"
UPDATED = {"en": "Last updated: December 5, 2026", "ru": "Обновлено: 5 декабря 2026 г."}

# No download / store buttons: nothing can be downloaded yet.
LANGS = ("en",)   # Russian is temporarily off; add "ru" back to publish it

T = {
 "en": {
  "lang": "en", "other": "ru", "other_name": "RU", "sub": "",
  "nav_features": "Features", "nav_pricing": "Pricing", "nav_support": "Support", "nav_apps": "Apps",
  "legal": [("Support", "support.html"), ("Privacy Policy", "privacy.html"), ("Terms of Service", "terms.html"), ("Refund Policy", "refund.html")],
  "contact": "Contact",
  "home_title": "Agents1440 — PDF & EPUB Read Aloud for iPhone",
  "home_h": "Small, quiet apps that do one job well.",
  "home_p": "Listen to your own books. No accounts, no subscriptions, no clutter.",
  "card_name": "PDF & EPUB Read Aloud",
  "card_p": "An iOS app that reads your own EPUB books aloud with text-to-speech, showing the page text and the book's illustrations in sync with the voice.",
  "card_price": f"{PRICE} · One-time payment · Lifetime access",
  "learn": "Learn more",
  "epub_title": "PDF & EPUB Read Aloud — iPhone EPUB reader with text-to-speech",
  "epub_desc": f"PDF & EPUB Read Aloud is an iOS app that reads your own EPUB books aloud with text-to-speech, with page text and illustrations shown in sync. {PRICE}, one-time payment.",
  "h1": "Your EPUB books,<br>read aloud.",
  "lead": "<b>PDF &amp; EPUB Read Aloud</b> is an iOS app that reads your own EPUB books out loud with text-to-speech, while showing the matching page text and the book's own illustrations in sync with the voice.",
  "price_line": "One-time payment · Lifetime access",
  "fine": "For iPhone · No subscription · No account",
  "shot_alts": ["Opening an EPUB from Files, with recent books",
                "Reading Alice's Adventures in Wonderland: the illustration and the highlighted word follow the voice",
                "Speech settings: voice, speed and pitch"],
  "eyebrow": "What it does", "feat_h": "Listen, and see the page you are hearing.",
  "t1": ("Pages and pictures stay in sync", "As the voice reads, the app shows the current page text with the word being spoken highlighted, and the illustrations embedded in the book appear when you reach them."),
  "t2": ("Your voice, your pace", "Built-in iOS voices. Speed from 0.8× to 2×, three pitch settings."),
  "t3": ("It remembers your place", "Pause, close the app, come back tomorrow. The book opens where you stopped."),
  "t4": ("About 50 languages", "Reads in the language of the book, using the voices installed on your iPhone."),
  "t5": ("Your books stay on your device", "Open EPUB files you already own from the Files app. The app keeps its own copy on your iPhone and does not upload your books."),
  "p_eyebrow": "Pricing", "p_h": "Pay once. Keep it for good.",
  "p_li": ["All features, no subscription, no ads", "Future updates of the app included"],
  "p_refund": "Not satisfied? See the", "p_refund_link": "Refund Policy",
  "p_note": "Payments are processed by Creem, our merchant of record. Taxes may be added at checkout.",
  "footer": "© 2026 Agents1440",
  "pages": {
   "privacy": ("Privacy Policy", [
     ("Your books", "EPUB files you open in PDF & EPUB Read Aloud are stored on your iPhone. The app does not upload your books, your library or your reading position to our servers."),
     ("Usage statistics", "The app may collect anonymous usage statistics (for example, which screens are opened) to help us improve it. This never includes the content of your books, and we do not sell this data."),
     ("Purchases", f"The {PRICE} purchase is processed by Creem, our merchant of record. Creem collects your name, email address and payment details to take payment and send you a receipt. We do not see or store your card details."),
     ("This website", "This website does not use advertising trackers and does not ask you to create an account."),
     ("Contact", f"Questions about your data? Write to {EMAIL}."),
   ]),
   "terms": ("Terms of Service", [
     ("The product", f"PDF & EPUB Read Aloud (\"the App\") is an iOS app that reads EPUB books aloud using text-to-speech. It is sold by Agents1440 for {PRICE} as a one-time payment that gives you lifetime access to the App and its future updates."),
     ("Licence", "You get a personal, non-transferable licence to use the App on your own devices. You may not resell, copy or reverse engineer the App."),
     ("Your content", "You may open only EPUB files that you have the right to use. You are responsible for the books you open. The App does not provide books and does not remove or bypass copy protection."),
     ("Speech voices", "The App uses the text-to-speech voices installed on your device. Voice availability and quality depend on your iOS version and settings."),
     ("Payments", "Payments are handled by Creem as merchant of record. Refunds are described in the Refund Policy."),
     ("Warranty and liability", "The App is provided \"as is\". To the extent permitted by law, we are not liable for indirect or consequential losses, and our total liability is limited to the price you paid."),
     ("Changes and contact", f"We may update these terms; the date above shows the latest version. Questions: {EMAIL}."),
   ]),
   "support": ("Support", [
     ("Contact us", f"Write to {EMAIL}. We reply within 2 business days. Please include your iPhone model, iOS version and the app version (Settings in the app, bottom of the screen)."),
     ("Opening a book", "Tap Open EPUB and choose a file in the Files app. Only EPUB files are supported. Books you opened before appear under Recent Books and in the Library."),
     ("No sound or the wrong voice", "The app uses the voices installed on your iPhone. Choose the book language and voice in Speech settings, and add enhanced voices in iOS Settings → Accessibility → Spoken Content → Voices. Check that the silent switch and volume are not muting playback."),
     ("Lost your place", "The app remembers your position in every book. Use the 10-second buttons to rewind or skip, or pick a chapter from the chapter menu."),
     ("Purchase and refunds", f"The app costs {PRICE}, one time, for lifetime access. To ask for a refund within 14 days, email us; details are in the Refund Policy."),
     ("Your data", "Your books stay on your iPhone. See the Privacy Policy for what analytics are collected."),
   ]),
   "refund": ("Refund Policy", [
     ("14-day refund", f"If PDF & EPUB Read Aloud is not right for you, ask for a full refund of the {PRICE} within 14 days of purchase. No explanation needed."),
     ("How to ask", f"Email {EMAIL} from the address you used to buy, or include your order number. We reply within 2 business days."),
     ("How you get the money", "Refunds go back to the original payment method through Creem. Banks may take 5–10 business days to show it."),
     ("After 14 days", "Later requests are considered case by case, for example if the App does not work as described and we cannot fix it."),
   ]),
  },
 },
 "ru": {
  "lang": "ru", "other": "en", "other_name": "EN", "sub": "ru/",
  "nav_features": "Возможности", "nav_pricing": "Цена", "nav_support": "Поддержка", "nav_apps": "Приложения",
  "legal": [("Поддержка", "support.html"), ("Политика конфиденциальности", "privacy.html"), ("Условия использования", "terms.html"), ("Политика возврата", "refund.html")],
  "contact": "Связаться",
  "home_title": "Agents1440 — PDF & EPUB Read Aloud для iPhone",
  "home_h": "Небольшие тихие приложения, которые хорошо делают одно дело.",
  "home_p": "Слушайте свои книги. Без аккаунтов, подписок и лишнего шума.",
  "card_name": "PDF & EPUB Read Aloud",
  "card_p": "iOS-приложение, которое читает ваши EPUB-книги вслух (TTS) и показывает текст страницы и иллюстрации книги синхронно с голосом.",
  "card_price": f"{PRICE} · Разовый платёж · Доступ навсегда",
  "learn": "Подробнее",
  "epub_title": "PDF & EPUB Read Aloud — читалка EPUB для iPhone с озвучкой текста",
  "epub_desc": f"PDF & EPUB Read Aloud — iOS-приложение, которое читает ваши EPUB-книги вслух; текст страницы и иллюстрации показываются синхронно. {PRICE}, разовый платёж.",
  "h1": "Ваши EPUB-книги —<br>вслух.",
  "lead": "<b>PDF &amp; EPUB Read Aloud</b> — iOS-приложение, которое читает ваши EPUB-книги вслух (text-to-speech) и показывает текст страницы и иллюстрации книги синхронно с голосом.",
  "price_line": "Разовый платёж · Доступ навсегда",
  "fine": "Для iPhone · Без подписки · Без аккаунта",
  "shot_alts": ["Открытие EPUB из «Файлов», недавние книги",
                "Чтение «Алисы в Стране чудес»: иллюстрация и подсвеченное слово идут за голосом",
                "Настройки речи: голос, скорость и тон"],
  "eyebrow": "Что умеет", "feat_h": "Слушайте и видите страницу, которую слышите.",
  "t1": ("Страницы и картинки синхронно", "Пока звучит голос, приложение показывает текст текущей страницы с подсветкой произносимого слова, а иллюстрации из книги появляются, когда чтение до них доходит."),
  "t2": ("Ваш голос, ваш темп", "Встроенные голоса iOS. Скорость от 0,8× до 2×, три варианта тона."),
  "t3": ("Помнит место", "Пауза, закрыли приложение, вернулись завтра — книга откроется там, где вы остановились."),
  "t4": ("Около 50 языков", "Читает на языке книги голосами, установленными на вашем iPhone."),
  "t5": ("Книги остаются у вас", "Открывайте EPUB-файлы, которыми вы уже владеете, из приложения «Файлы». Приложение хранит свою копию на iPhone и не загружает ваши книги."),
  "p_eyebrow": "Цена", "p_h": "Платите один раз. Пользуйтесь всегда.",
  "p_li": ["Все функции, без подписки и рекламы", "Будущие обновления приложения включены"],
  "p_refund": "Не подошло? См.", "p_refund_link": "Политику возврата",
  "p_note": "Платёж обрабатывает Creem — наш продавец-посредник (merchant of record). При оплате могут добавиться налоги.",
  "footer": "© 2026 Agents1440",
  "pages": {
   "privacy": ("Политика конфиденциальности", [
     ("Ваши книги", "EPUB-файлы, которые вы открываете в PDF & EPUB Read Aloud, хранятся на вашем iPhone. Приложение не загружает книги, библиотеку и позицию чтения на наши серверы."),
     ("Статистика использования", "Приложение может собирать анонимную статистику использования (например, какие экраны открывались), чтобы мы могли его улучшать. Содержимое ваших книг в неё не входит, и мы не продаём эти данные."),
     ("Покупки", f"Покупку за {PRICE} обрабатывает Creem — наш продавец-посредник. Creem получает ваше имя, email и платёжные данные, чтобы принять платёж и выслать чек. Данные карты мы не видим и не храним."),
     ("Этот сайт", "Сайт не использует рекламные трекеры и не просит создавать аккаунт."),
     ("Связь", f"Вопросы о ваших данных — пишите на {EMAIL}."),
   ]),
   "terms": ("Условия использования", [
     ("Продукт", f"PDF & EPUB Read Aloud («Приложение») — iOS-приложение, которое читает EPUB-книги вслух с помощью синтеза речи. Продаётся Agents1440 за {PRICE} разовым платежом и даёт пожизненный доступ к Приложению и его будущим обновлениям."),
     ("Лицензия", "Вы получаете личную непередаваемую лицензию на использование Приложения на своих устройствах. Перепродавать, копировать и дизассемблировать Приложение нельзя."),
     ("Ваш контент", "Открывайте только те EPUB-файлы, на использование которых у вас есть право. За открываемые книги отвечаете вы. Приложение не предоставляет книги и не снимает и не обходит защиту от копирования."),
     ("Голоса", "Приложение использует голоса синтеза речи, установленные на устройстве. Их наличие и качество зависят от версии iOS и настроек."),
     ("Платежи", "Платежи обрабатывает Creem как продавец-посредник. Условия возврата — в Политике возврата."),
     ("Гарантии и ответственность", "Приложение предоставляется «как есть». В пределах, допустимых законом, мы не отвечаем за косвенные убытки, а наша общая ответственность ограничена уплаченной вами ценой."),
     ("Изменения и связь", f"Условия могут обновляться; актуальную версию показывает дата выше. Вопросы: {EMAIL}."),
   ]),
   "support": ("Поддержка", [
     ("Связаться", f"Пишите на {EMAIL}. Отвечаем в течение 2 рабочих дней. Укажите модель iPhone, версию iOS и версию приложения."),
   ]),
   "refund": ("Политика возврата", [
     ("Возврат в течение 14 дней", f"Если PDF & EPUB Read Aloud вам не подошло, запросите полный возврат {PRICE} в течение 14 дней после покупки. Объяснять причину не нужно."),
     ("Как запросить", f"Напишите на {EMAIL} с адреса, указанного при покупке, или укажите номер заказа. Отвечаем в течение 2 рабочих дней."),
     ("Как вернутся деньги", "Деньги возвращаются на исходный способ оплаты через Creem. Банку может понадобиться 5–10 рабочих дней."),
     ("После 14 дней", "Более поздние запросы рассматриваем индивидуально, например если Приложение работает не так, как описано, и мы не можем это исправить."),
   ]),
  },
 },
}

SHOTS = ["02-open-epub-from-files.jpg", "01-read-along-with-illustrations.jpg", "03-speech-settings.jpg"]

EXTRA_CSS = """
.pricepill{display:inline-flex;align-items:baseline;gap:10px;flex-wrap:wrap;justify-content:center;margin:28px 0 8px;padding:14px 26px;border-radius:999px;background:var(--plate);border:1px solid var(--line);box-shadow:0 1px 1px rgba(0,0,0,.06)}
.pricepill b{font:700 34px/1 var(--serif)}
.pricepill span{color:var(--mut);font-size:15px}
.phones{display:flex;gap:20px;justify-content:center;align-items:flex-end;margin:40px auto 0;padding-bottom:8px}
.phones img{width:min(30vw,270px);height:auto;border-radius:30px;border:1px solid var(--line);box-shadow:var(--shadow)}
.phones img:nth-child(2){width:min(32vw,290px);margin-bottom:24px}
.price-card{max-width:520px;background:var(--tile);border:1px solid var(--line);border-radius:26px;padding:34px;display:flex;flex-direction:column;gap:14px}
.price-card .amt{font:700 64px/1 var(--serif)}
.price-card ul{margin:0;padding-left:20px;color:var(--mut)}
.price-card small{color:var(--mut)}
.legal{display:flex;flex-wrap:wrap;gap:6px 18px}
.prose{max-width:720px;margin:0 auto;padding:56px 0 0}
.prose h1{font-size:clamp(34px,6vw,52px);margin:0 0 8px}
.prose h2{font-size:22px;margin:32px 0 6px}
.prose section{margin:0}.prose ul{color:var(--mut);padding-left:20px}.prose li{margin:6px 0}
.prose p{color:var(--mut);margin:0 0 10px}
.prose .upd{font-size:14px;margin-bottom:8px}
.brand .logo{width:28px;height:28px;border-radius:7px;border:1px solid var(--line);background:#fff}
.home{text-align:center;padding:72px 0 0}
.home .plat{max-width:560px;margin:40px auto 0;text-align:left}
@media(max-width:820px){.phones img{width:30vw}}
"""

def e(s): return html.escape(s, quote=True)

def shell(lang, site, name, title, desc, body):
    t = T[lang]
    base = DOMAIN if site == "main" else EPUB_DOMAIN
    pre = "" if lang == "en" else "../"
    sub = t["sub"]
    page_path = "" if name == "index" else f"{name}.html"
    other_href = ("ru/" if lang == "en" else "../") + page_path
    if site == "main":
        nav = f'<a href="{EPUB_DOMAIN}/{sub}">PDF &amp; EPUB Read Aloud</a><a href="{EPUB_DOMAIN}/{sub}#pricing">{e(t["nav_pricing"])}</a><a href="support.html">{e(t["nav_support"])}</a>'
        brand = f"{DOMAIN}/{sub}"
    else:
        nav = f'<a href="index.html#features">{e(t["nav_features"])}</a><a href="index.html#pricing">{e(t["nav_pricing"])}</a><a href="support.html">{e(t["nav_support"])}</a>'
        brand = "index.html"
    switch = f'<a class="lang" href="{other_href}" hreflang="{t["other"]}">{e(t["other_name"])}</a>' if t["other"] in LANGS else ""
    legal = "".join(f'<a href="{h}">{e(n)}</a>' for n, h in t["legal"]) + f'<a href="mailto:{EMAIL}">{e(t["contact"])}</a>'
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{base}/{sub}{page_path}">
<link rel="stylesheet" href="{pre}style.css">
<link rel="icon" href="{pre}assets/epub-icon.png">
</head><body>
<header class="nav"><div class="wrap nav-in"><a class="brand" href="{brand}"><img class="logo" src="{pre}assets/agents1440.png" alt="" width="28" height="28">Agents1440</a>
<nav>{nav}</nav>{switch}</div></header>
{body.replace('{pre}', pre)}
<footer class="foot"><div class="wrap"><span>{e(t['footer'])} · <a href="mailto:{EMAIL}">{EMAIL}</a></span><span class="legal">{legal}</span></div></footer>
</body></html>"""

def legal_page(lang, key):
    t = T[lang]
    title, sections = t["pages"][key]
    if key == "privacy":   # the real policy text lives in content/
        policy = (ROOT / "content" / f"privacy-policy.{lang}.html").read_text()
        return title, (f'<main class="wrap prose"><h1>{e(title)}</h1><p class="upd">{e(UPDATED[lang])}</p>{policy}</main>')
    body = f'<main class="wrap prose"><h1>{e(title)}</h1><p class="upd">{e(UPDATED[lang])}</p>' + "".join(
        f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in sections) + f'<h2>{e(t["contact"])}</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></main>'
    return title, body

def epub_body(lang):
    t = T[lang]
    shots = "".join(f'<img src="{{pre}}assets/{f}" alt="{e(a)}">' for f, a in zip(SHOTS, t["shot_alts"]))
    def tile(k, cls, demo):
        h, p = t[k]
        return f'<article class="tile {cls}"><h3>{e(h)}</h3><p>{e(p)}</p>{demo}</article>'
    return f"""<section class="hero"><div class="wash" aria-hidden="true"></div><div class="wrap">
<img class="app-icon" src="{{pre}}assets/epub-icon.png" alt="" width="84" height="84">
<h1>{t['h1']}</h1><p class="lead">{t['lead']}</p>
<div class="pricepill"><b>{PRICE}</b><span>{e(t['price_line'])}</span></div>
<p class="fine">{e(t['fine'])}</p><div class="phones">{shots}</div></div></section>
<section class="wrap block" id="features"><p class="eyebrow">{e(t['eyebrow'])}</p><h2>{e(t['feat_h'])}</h2><div class="bento">
{tile('t1','wide','<div class="demo demo-text"><span class="said">There was a table set out under a tree in front of the house, and the</span> <span class="now">March Hare</span> <span class="next">and the Hatter were having tea at it.</span></div>')}
{tile('t2','','<div class="demo chips"><span>0.8×</span><span>1×</span><span class="on">1.2×</span><span>1.5×</span><span>1.8×</span><span>2×</span></div>')}
{tile('t3','','<div class="demo resume"><div class="rb"><i style="width:61%"></i></div><small>61%</small></div>')}
{tile('t4','','<div class="demo flags"><span>English</span><span>Русский</span><span>Deutsch</span><span>Français</span><span>Español</span><span>日本語</span></div>')}
{tile('t5','wide dark','<div class="demo shelf"><i class="bk b1"></i><i class="bk b2"></i><i class="bk b3"></i><i class="bk b4"></i><i class="bk b5"></i></div>')}
</div></section>
<section class="wrap block" id="pricing"><p class="eyebrow">{e(t['p_eyebrow'])}</p><h2>{e(t['p_h'])}</h2>
<div class="price-card"><div class="amt">{PRICE}</div><b>{e(t['price_line'])}</b>
<ul>{''.join(f'<li>{e(x)}</li>' for x in t['p_li'])}<li>{e(t['p_refund'])} <a href="refund.html">{e(t['p_refund_link'])}</a></li></ul>
<small>{e(t['p_note'])}</small></div></section>"""

def home_body(lang):
    t = T[lang]
    return f"""<main class="wrap home"><h1>{e(t['home_h'])}</h1><p class="lead">{e(t['home_p'])}</p>
<article class="plat"><h3>{e(t['card_name'])}</h3><p>{e(t['card_p'])}</p><b>{e(t['card_price'])}</b>
<a class="btn primary" href="{EPUB_DOMAIN}/{t['sub']}">{e(t['learn'])}</a></article></main>"""

def build(lang, site):
    t = T[lang]
    d = OUT / site / ("" if lang == "en" else "ru"); d.mkdir(parents=True, exist_ok=True)
    for key in ("support", "privacy", "terms", "refund"):
        title, body = legal_page(lang, key)
        (d / f"{key}.html").write_text(shell(lang, site, key, f"{title} — Agents1440", title, body))
    if site == "main":
        (d / "index.html").write_text(shell(lang, site, "index", t["home_title"], t["home_p"], home_body(lang)))
    else:
        (d / "index.html").write_text(shell(lang, site, "index", t["epub_title"], t["epub_desc"], epub_body(lang)))

if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir()
css = (ROOT / "mockups" / "shared.css").read_text() + EXTRA_CSS
for site in ("main", "epub"):
    (OUT / site / "assets").mkdir(parents=True)
    for f in ["epub-icon.png", "agents1440.png"] + SHOTS:
        shutil.copy(ROOT / "assets" / f, OUT / site / "assets" / f)
    (OUT / site / "style.css").write_text(css)
    for l in LANGS: build(l, site)
print("built", OUT)
