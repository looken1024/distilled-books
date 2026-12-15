#!/usr/bin/env python3
"""整理《了凡四训》公版全文（袁了凡，明；四篇 87 条原文）。

语料来源：5000言《了凡四训》原文及翻译（公版）：
  https://liaofansixun.5000yan.com/
说明：从四个主题篇目页收集条目页（数字 ID），抓取第一个
  <p class="para-yuanwen"> 原文段，跳过白话译文、注释与配图。
  条目按页编号，并记录所属篇目以便回查。
产物：source/chapters/ch001.txt … ch087.txt、source/了凡四训-袁了凡_全文.txt、source/manifest.json
版权：明代作品，已进入公版。
"""

import html
import json
import re
import time
import urllib.request
from pathlib import Path

BASE = "https://liaofansixun.5000yan.com/"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}
SECTIONS = {"limingzhixue": "立命之学", "gaiguozhifa": "改过之法", "jishanzhifang": "积善之方", "qiandezhixiao": "谦德之效"}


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
            return text
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last


def extract(text):
    blocks = re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', text, flags=re.S)
    if not blocks:
        return ""
    clean = [html.unescape(re.sub(r"<[^>]+>", "", b)) for b in blocks]
    for i, b in enumerate(clean):
        if re.search(r"[①②③④⑤⑥⑦⑧⑨⑩]", b) or re.search(r"[（(]\d+[）)]", b):
            clean = clean[:i]
            break
    return re.sub(r"\s+", "", "".join(clean))


def main():
    home = get(BASE, "home.html")
    cats = []
    for h in re.findall(r'href=["\'](https://liaofansixun\.5000yan\.com/[a-z0-9-]+/)["\']', home):
        if h not in cats:
            cats.append(h)
    entries = []
    for cat in cats:
        slug = cat.rstrip("/").split("/")[-1]
        if slug not in SECTIONS:
            continue
        page = get(cat, f"cat-{slug}.html")
        for pid in re.findall(r'href=["\']https://liaofansixun\.5000yan\.com/(\d+)\.html["\']', page):
            entries.append((pid, SECTIONS[slug]))
    seen = set()
    entries = [(p, s) for p, s in entries if not (p in seen or seen.add(p))]
    entries.sort(key=lambda x: int(x[0]))
    print("article pages:", len(entries))

    manifest = []
    parts = []
    for idx, (pid, section) in enumerate(entries, start=1):
        text = get(f"{BASE}{pid}.html", f"{pid}.html")
        body = extract(text)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(f"# [{section}] {pid}\n\n{body}\n", encoding="utf-8")
        manifest.append({"index": idx, "page_id": pid, "section": section, "chars": len(body)})
        parts.append(f"## 第{idx}条 [{section} {pid}]\n\n{body}")
    (OUT / "了凡四训-袁了凡_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("total chars:", sum(m["chars"] for m in manifest), "empty:", sum(1 for m in manifest if m["chars"] == 0))


if __name__ == "__main__":
    main()
