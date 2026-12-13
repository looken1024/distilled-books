#!/usr/bin/env python3
"""从 wenxindiaolong.5000yan.com 抓取《文心雕龙》50 篇公版原文。

来源：https://wenxindiaolong.5000yan.com/ （公版全文，附注释与白话翻译）
产物：source/chapters/ch001.txt … ch050.txt、source/文心雕龙_全文.txt、source/manifest.json
处理：仅取 p.para-yuanwen 原文段，剥离脚注数字、内联词标签与站点误标为原文的译文段。
"""

import json
import re
import html
import time
from pathlib import Path
from urllib.parse import urljoin

import requests

BASE = "https://wenxindiaolong.5000yan.com/"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
CHAPTERS.mkdir(parents=True, exist_ok=True)
PAGES = OUT / "pages"
PAGES.mkdir(parents=True, exist_ok=True)
S = requests.Session()
S.headers["User-Agent"] = "Mozilla/5.0 (compatible; distillation/1.0)"


def get(url):
    cache = PAGES / (re.sub(r"\W+", "_", url) + ".html")
    if cache.exists():
        return cache.read_text(encoding="utf-8")
    r = S.get(url, timeout=30)
    r.raise_for_status()
    r.encoding = "utf-8"
    cache.write_text(r.text, encoding="utf-8")
    time.sleep(0.05)
    return r.text


def clean(x):
    x = re.sub(r"<[^>]+>", "", x)
    return html.unescape(x).strip()


home = get(BASE)
toc = []
for href, title in re.findall(
    r'<a[^>]*class="chapter-index-link"[^>]*href="([^"]+)"[^>]*>(.*?)</a>',
    home,
    re.S,
):
    toc.append((clean(title), href))
print("chapters:", len(toc), flush=True)

manifest = []
for idx, (title, url) in enumerate(toc, 1):
    page = get(url)
    segs = []
    for href, seg_title in re.findall(
        r'class="la-item-link"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', page, re.S
    ):
        tm = re.search(r'class="la-item-title"[^>]*>(.*?)</div>', seg_title, re.S)
        seg_title = clean(tm.group(1)) if tm else clean(seg_title)
        if "就是" in seg_title:
            continue
        if href not in segs:
            segs.append(href)
    parts = []
    for seg in segs:
        sp = get(seg)
        for raw in re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', sp, re.S):
            t = clean(raw)
            t = re.sub(r"\s*\d+", "", t)
            t = t.replace("，。", "，").replace("。。", "。").replace("。，", "。")
            t = re.sub(r"\s+", "", t)
            if "就是" in t:
                continue
            if t and t not in parts:
                parts.append(t)
    text = "\n".join(parts)
    manifest.append({
        "index": idx,
        "title": title,
        "url": url,
        "segments": len(segs),
        "paragraphs": len(parts),
        "chars": len(text),
    })
    (CHAPTERS / f"ch{idx:03d}.txt").write_text(f"{title}\n{text}\n", encoding="utf-8")
    print(f"{idx:02d} {title} segs={len(segs)} paras={len(parts)} chars={len(text)}", flush=True)

full = "\n".join(
    (CHAPTERS / f"ch{i:03d}.txt").read_text(encoding="utf-8").strip() for i in range(1, len(toc) + 1)
)
(OUT / "文心雕龙_全文.txt").write_text(full + "\n", encoding="utf-8")
(OUT / "manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
)
print("total chars:", len(full), flush=True)
