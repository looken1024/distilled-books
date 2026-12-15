#!/usr/bin/env python3
"""整理《春秋繁露》公版全文（董仲舒，西汉；今存 79 篇原文）。

语料来源：5000言《春秋繁露》原文/翻译/注释（公版）：
  https://chunqiufanlu.5000yan.com/
说明：从目录页收集 79 篇条目页（拼音 slug），抓取 <p class="para-yuanwen">
  原文段，剔除注释 span、站内链接与白话翻译、题解。
产物：source/chapters/ch001.txt…ch079.txt、source/春秋繁露-董仲舒_全文.txt、
      source/manifest.json
版权：西汉作品，已进入公版。
"""

import html
import json
import re
import time
import urllib.request
import urllib.error
from pathlib import Path

BASE = "https://chunqiufanlu.5000yan.com/"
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
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            text = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "ignore")
            cache.write_text(text, encoding="utf-8")
            return text
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return ""
            last = e
            time.sleep(1 + attempt)
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last


def clean(raw):
    return re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", raw)))


def main():
    home = get(BASE, "home.html")
    slugs = list(dict.fromkeys(re.findall(r'href="https://chunqiufanlu\.5000yan\.com/([a-z0-9_-]+)\.html"', home)))
    print("chapters:", len(slugs))
    manifest = []
    parts = []
    for idx, slug in enumerate(slugs, start=1):
        text = get(f"{BASE}{slug}.html", f"{slug}.html")
        blocks = re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', text, flags=re.S)
        body = "\n".join(clean(b) for b in blocks if clean(b))
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(f"# {slug}\n\n{body}\n", encoding="utf-8")
        manifest.append({"index": idx, "slug": slug, "paragraphs": len(blocks), "chars": len(body)})
        parts.append(f"## 第{idx}篇 {slug}\n\n{body}")
        if idx % 20 == 0:
            print(f"ch{idx:03d}", slug, len(body))
    (OUT / "春秋繁露-董仲舒_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("total chars:", sum(m["chars"] for m in manifest), "empty:", sum(1 for m in manifest if m["chars"] == 0))


if __name__ == "__main__":
    main()
