#!/usr/bin/env python3
"""整理《大唐西域记》公版全文（玄奘，唐；序、叙、十二卷、记赞）。

语料来源：5000言《大唐西域记》原文全文（公版）：
  https://xiyuji.5000yan.com/
说明：从目录页收集各篇条目页（拼音 slug），抓取 <article class="reading-content">
  内的 <p> 原文段；本站该卷原文为无 class 的 <p>，无白话翻译混入。
  剔除注释 span、站内链接与生僻字注音括注中的 span 标签（括注文字保留）。
产物：source/chapters/ch001.txt…chN.txt、source/大唐西域记-玄奘_全文.txt、
      source/manifest.json
版权：唐代作品，已进入公版。
"""

import html
import json
import re
import time
import urllib.request
import urllib.error
from pathlib import Path

BASE = "https://xiyuji.5000yan.com/"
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
    slugs = list(dict.fromkeys(re.findall(r'href="https://xiyuji\.5000yan\.com/([a-z0-9_-]+)\.html"', home)))
    print("pages:", len(slugs))
    manifest = []
    parts = []
    for idx, slug in enumerate(slugs, start=1):
        text = get(f"{BASE}{slug}.html", f"{slug}.html")
        title_m = re.search(r"<title>(.*?)</title>", text, flags=re.S)
        title = clean(title_m.group(1)).replace("-《大唐西域记》", "").strip() if title_m else slug
        art = re.search(r'<article class="reading-content[^>]*>(.*?)</article>', text, flags=re.S)
        blocks = re.findall(r"<p>(.*?)</p>", art.group(1), flags=re.S) if art else []
        body = "\n".join(clean(b) for b in blocks if clean(b))
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(f"# {title}\n\n{body}\n", encoding="utf-8")
        manifest.append({"index": idx, "slug": slug, "title": title, "paragraphs": len(blocks), "chars": len(body)})
        parts.append(f"## 第{idx}篇 {title}\n\n{body}")
        print(f"ch{idx:03d}", title[:18], len(body))
    (OUT / "大唐西域记-玄奘_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("total chars:", sum(m["chars"] for m in manifest), "empty:", sum(1 for m in manifest if m["chars"] == 0))


if __name__ == "__main__":
    main()
