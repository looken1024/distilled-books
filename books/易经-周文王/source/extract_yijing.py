#!/usr/bin/env python3
"""从 yijing.5000yan.com 抓取《易经》公版原文：64 卦卦辞/爻辞 + 系辞传。

来源：https://yijing.5000yan.com/ （5000言标注“已校订”公版全文）
产物：source/chapters/ch001.txt … ch065.txt、source/易经-周易_全文.txt、source/manifest.json
说明：仅取 p.para-yuanwen 原文段与系辞传正文；起卦预测、推背图、运势与术数内容不进入语料。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

BASE = "https://yijing.5000yan.com/"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
CHAPTERS.mkdir(parents=True, exist_ok=True)
PAGES = OUT / "pages"
PAGES.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}


def get(url):
    cache = PAGES / (re.sub(r"\W+", "_", url) + ".html")
    if cache.exists():
        return cache.read_text(encoding="utf-8")
    r = requests.get(url, timeout=30, headers=HEADERS)
    r.raise_for_status()
    r.encoding = "utf-8"
    cache.write_text(r.text, encoding="utf-8")
    time.sleep(0.03)
    return r.text


def clean(x):
    x = re.sub(r"<[^>]+>", "", x)
    return html.unescape(x).strip()


home = get(BASE)
for old in CHAPTERS.glob("ch*.txt"):
    old.unlink()

hexes = []
for href, title in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', home, re.S):
    t = clean(title)
    path = href.replace(BASE, "").strip("/")
    if (
        t.endswith("卦")
        and "图解" not in t
        and "起卦" not in t
        and href.startswith(BASE)
        and href.endswith("/")
        and "/" not in path
        and not path[0].isdigit()
    ):
        if (t, href) not in hexes:
            hexes.append((t, href))
print("hexagrams:", len(hexes), flush=True)

manifest = []
all_chapters = []
for idx, (title, url) in enumerate(hexes, 1):
    page = get(url)
    arts = []
    for href, raw in re.findall(
        r'<a[^>]*class="la-item-link"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', page, re.S
    ):
        tm = re.search(r'class="la-item-title"[^>]*>(.*?)</div>', raw, re.S)
        seg_title = clean(tm.group(1)) if tm else ""
        if not re.search(r"第\d+卦|爻辞", seg_title):
            continue
        if any(k in seg_title for k in ["推背图", "运势", "断易", "图解", "起卦"]):
            continue
        if href not in arts:
            arts.append(href)
    parts = []
    for a in arts:
        ap = get(a)
        for raw in re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', ap, re.S):
            t = clean(raw)
            t = re.sub(r"\s*\d+", "", t)
            t = t.replace("，。", "，").replace("。。", "。")
            t = re.sub(r"\s+", "", t)
            if t and t not in parts:
                parts.append(t)
    text = "\n".join(parts)
    manifest.append({
        "index": idx,
        "title": title,
        "url": url,
        "articles": len(arts),
        "paragraphs": len(parts),
        "chars": len(text),
    })
    chapter = f"{title}\n{text}\n"
    (CHAPTERS / f"ch{idx:03d}.txt").write_text(chapter, encoding="utf-8")
    all_chapters.append(chapter.strip())
    print(f"{idx:02d} {title} arts={len(arts)} paras={len(parts)} chars={len(text)}", flush=True)

xici = get(BASE + "xici/")
start = xici.find('<div class="category-block-text"')
end = xici.find("\n</div>\n        </div>", start)
if start >= 0 and end > start:
    raw = xici[start:end]
    raw = re.sub(r"<br\s*/?>", "\n", raw)
    txt = clean(raw)
    txt = re.sub(r"[ \t]+", "", txt)
    txt = re.sub(r"\n{3,}", "\n\n", txt)
else:
    txt = ""
idx = len(hexes) + 1
manifest.append({
    "index": idx,
    "title": "系辞传",
    "url": BASE + "xici/",
    "articles": 1,
    "paragraphs": txt.count("\n") + 1,
    "chars": len(txt),
})
chapter = f"系辞传\n{txt}\n"
(CHAPTERS / f"ch{idx:03d}.txt").write_text(chapter, encoding="utf-8")
all_chapters.append(chapter.strip())
print(f"{idx:02d} 系辞传 chars={len(txt)}", flush=True)

full = "\n".join(all_chapters)
(OUT / "易经-周易_全文.txt").write_text(full + "\n", encoding="utf-8")
(OUT / "manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
)
print("total chars:", len(full), flush=True)
