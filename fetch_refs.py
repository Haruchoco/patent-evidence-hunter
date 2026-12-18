#!/usr/bin/env python3
"""Fetch the full text of every reference in corpus/refs.txt from Google Patents (skips files already present)."""
import html, os, re, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))


def clean(h):
    h = re.sub(r"(?i)<(/?(p|div|li|h\d|tr|section)|br)[^>]*>", "\n", h)
    h = html.unescape(re.sub(r"<[^>]+>", " ", h))
    return re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t\xa0]+", " ", h)).strip()


os.makedirs(HERE + "/corpus/refs", exist_ok=True)
for pid in open(HERE + "/corpus/refs.txt").read().split():
    path = f"{HERE}/corpus/refs/{pid}.txt"
    if os.path.exists(path):
        continue
    try:
        req = urllib.request.Request(f"https://patents.google.com/patent/{pid}/en", headers={"User-Agent": "Mozilla/5.0"})
        page = urllib.request.urlopen(req, timeout=30).read().decode("utf8", "replace")
    except Exception as err:
        print("failed", pid, err); continue
    part = lambda n: clean("".join(re.findall(rf'<section itemprop="{n}".*?</section>', page, re.S)[:1]))
    if not part("description"):
        print("no text", pid); continue
    title = re.search(r"<title>(.*?)</title>", page, re.S)
    open(path, "w", encoding="utf8").write("TITLE: " + clean(title[1]) + "\nABSTRACT\n" + part("abstract")
                                         + "\nDESCRIPTION\n" + part("description") + "\nCLAIMS\n" + part("claims"))
    time.sleep(0.5)
