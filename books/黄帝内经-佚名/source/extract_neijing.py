#!/usr/bin/env python3
"""整理《黄帝内经》公版全文（素问 + 灵枢，共 72 篇原文）。

语料来源：5000言《黄帝内经》白话文全解读（公版）：
  https://neijing.5000yan.com/
说明：从目录页发现各篇分类页，再定位每篇「原文」条目页（数字 ID），
      抓取 <article class="reading-content"> 内的 <p> 原文段，跳过白话导读、注音与图片。
产物：source/chapters/ch001.txt … ch072.txt、source/黄帝内经-佚名_全文.txt、source/manifest.json
版权：先秦至西汉作品，已进入公版。
"""

import html
import json
import re
import time
import urllib.request
from pathlib import Path

BASE = "https://neijing.5000yan.com/"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}


def get(url, cache_name):
    cache = HTML / cache_name
    if cache.exists() and cache.stat().st_size > 1000:
        return cache.read_text(encoding="utf-8", errors="ignore")
    last = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            text = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "ignore")
            cache.write_text(text, encoding="utf-8")
            time.sleep(0.05)
            return text
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last


def extract(text):
    m = re.search(r'<article class="reading-content[^"]*"[^>]*>(.*?)</article>', text, flags=re.S)
    if not m:
        return []
    out = []
    for p in re.findall(r"<p[^>]*>(.*?)</p>", m.group(1), flags=re.S):
        t = html.unescape(re.sub(r"<[^>]+>", "", p))
        t = re.sub(r"\s+", "", t)
        if t:
            out.append(t)
    return out


def main():
    home = get(BASE, "home.html")
    cats = []
    for h in re.findall(r'href=["\'](https://neijing\.5000yan\.com/(?:suwen|lingshu)/[^/]+/)["\']', home):
        if h not in cats:
            cats.append(h)
    print("category pages:", len(cats))

    entries = []
    for cat in cats:
        slug = cat.rstrip("/").split("/")[-2] + "-" + cat.rstrip("/").split("/")[-1]
        page = get(cat, f"cat-{slug}.html")
        for m in re.finditer(
            r'href=["\']https://neijing\.5000yan\.com/(\d+)\.html["\'][^>]*>.*?'
            r'<span class="chapter-sidebar-item-title">([^<]+)</span>',
            page,
            flags=re.S,
        ):
            if "原文" in m.group(2):
                src = cat.split("/")[-2]
                entries.append((src, m.group(1), m.group(2)))
    print("原文 pages:", len(entries))

    manifest = []
    parts = []
    for idx, (src, page_id, title) in enumerate(entries, start=1):
        text = get(f"{BASE}{page_id}.html", f"{page_id}.html")
        paras = extract(text)
        body = "\n".join(paras)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(f"# {title}\n\n" + body + "\n", encoding="utf-8")
        manifest.append(
            {"index": idx, "section": src, "page_id": page_id, "title": title, "blocks": len(paras), "chars": len(body)}
        )
        parts.append(f"## 第{idx}篇 {title}\n\n{body}")
        print(f"ch{idx:03d} [{src}] page={page_id} blocks={len(paras)} chars={len(body)} {title}")
    (OUT / "黄帝内经-佚名_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
