#!/usr/bin/env python3
"""Turns dist/epub into the GitHub Pages layout of kisloff/EPUB-Read-Aloud (docs/):
directory URLs (/privacy/) and root-absolute asset links.
Usage: python3 tools/stage_pages.py OUT_DIR   (existing files in OUT_DIR are kept)"""
import pathlib, re, shutil, sys

SRC = pathlib.Path(__file__).resolve().parent.parent / "dist" / "epub"
OUT = pathlib.Path(sys.argv[1])
SITE = "https://epub-read-aloud.agents1440.com"
PAGES = ("support", "privacy", "terms", "refund")

def link(value, lang):
    base = "/ru/" if lang == "ru" else "/"
    m = re.fullmatch(r"(?:\.\./)?(style\.css|assets/.+)", value)
    if m: return "/" + m.group(1)
    m = re.fullmatch(r"index\.html(#.*)?", value)
    if m: return base + (m.group(1) or "")
    m = re.fullmatch(r"(%s)\.html" % "|".join(PAGES), value)
    if m: return f"{base}{m.group(1)}/"
    # language switch
    m = re.fullmatch(r"(?:ru/|\.\./)((?:%s)\.html)?" % "|".join(PAGES), value)
    if m:
        target = "/ru/" if value.startswith("ru/") else "/"
        return target + (m.group(1)[:-5] + "/" if m.group(1) else "")
    return value

def convert(text, lang):
    text = re.sub(r'(href|src)="([^"]+)"', lambda m: f'{m.group(1)}="{link(m.group(2), lang)}"', text)
    return re.sub(r'(%s/(?:ru/)?)(%s)\.html' % (re.escape(SITE), "|".join(PAGES)), r"\1\2/", text)

urls = []
for lang, folder in [(l, SRC / l if l != "en" else SRC) for l in ("en", "ru") if l == "en" or (SRC / l).exists()]:
    prefix = OUT if lang == "en" else OUT / "ru"
    for page in folder.glob("*.html"):
        dest = prefix / "index.html" if page.stem == "index" else prefix / page.stem / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(convert(page.read_text(), lang))
        urls.append(f"{SITE}{'/ru' if lang == 'ru' else ''}/" + ("" if page.stem == "index" else page.stem + "/"))
shutil.copy(SRC / "style.css", OUT / "style.css")
for f in (SRC / "assets").iterdir():
    (OUT / "assets").mkdir(exist_ok=True)
    shutil.copy(f, OUT / "assets" / f.name)
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{u}</loc></url>\n" for u in sorted(urls)) + "</urlset>\n")
print("staged", len(urls), "pages")
