#!/usr/bin/env python3
"""从 liji.5000yan.com 抓取《礼记》公版原文：34 篇（已校订）。

来源：https://liji.5000yan.com/ （公版全文，附注释与白话翻译）
产物：source/chapters/ch001.txt … ch034.txt、source/礼记-戴圣_全文.txt、source/manifest.json
说明：仅取 p.para-yuanwen 原文段；去圈注、脚注数字、拼音夹注与重复注解版，按段落去重。
其中《大学》《中庸》已单独蒸馏，本篇语料仅作原文完整性保留，不再重复提取其框架。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

BASE = "https://liji.5000yan.com/"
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
    last = None
    for attempt in range(4):
        try:
            r = requests.get(url, timeout=60, headers=HEADERS)
            r.raise_for_status()
            r.encoding = "utf-8"
            cache.write_text(r.text, encoding="utf-8")
            time.sleep(0.03)
            return r.text
        except Exception as e:
            last = e
            time.sleep(1 + attempt)
    raise last


def clean(x):
    return html.unescape(re.sub(r"<[^>]+>", "", x)).strip()


home = get(BASE)
toc = []
for href, title in re.findall(
    r'<a[^>]*class="chapter-index-link"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', home, re.S
):
    t = clean(title)
    if t and (t, href) not in toc:
        toc.append((t, href))
print("chapters:", len(toc), flush=True)

manifest = []
all_chapters = []
for idx, (title, url) in enumerate(toc, 1):
    page = get(url)
    arts = []
    for href in re.findall(r'class="la-item-link"[^>]*href="([^"]+)"', page):
        if href not in arts:
            arts.append(href)
    parts = []
    for a in arts:
        ap = get(a)
        for raw in re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', ap, re.S):
            t = clean(raw)
            t = re.sub(r"[①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳]", "", t)
            t = re.sub(r"\s*\d+", "", t)
            t = re.sub(r"\[[^\]]*\]", "", t)
            t = re.sub(r"（[a-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]+）", "", t)
            t = t.replace("，。", "，").replace("。。", "。")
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
        "articles": len(arts),
        "paragraphs": len(parts),
        "chars": len(text),
    })
    chapter = f"{title}\n{text}\n"
    (CHAPTERS / f"ch{idx:03d}.txt").write_text(chapter, encoding="utf-8")
    all_chapters.append(chapter.strip())
    print(f"{idx:02d} {title} arts={len(arts)} paras={len(parts)} chars={len(text)}", flush=True)

full = "\n".join(all_chapters)
(OUT / "礼记-戴圣_全文.txt").write_text(full + "\n", encoding="utf-8")
(OUT / "manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
)
print("total chars:", len(full), flush=True)
