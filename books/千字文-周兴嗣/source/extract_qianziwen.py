#!/usr/bin/env python3
"""整理《千字文》公版全文（周兴嗣，南朝梁；125 段四言韵语）。

语料来源：5000言「诗词通典」《千字文》全文页（公版）：
  https://5000yan.com/poet/qianziwen.html
说明：全文内嵌于 <article class="pt-book-body"><div class="pt-book-text">
  <p>…</p> 中，每段为两句四言（ numeral 125 段）；无注释与白话混入。
产物：source/chapters/ch001.txt…ch125.txt、source/千字文-周兴嗣_全文.txt、
      source/manifest.json
版权：南朝梁作品，已进入公版。
"""

import html
import json
import re
import urllib.request
from pathlib import Path

URL = "https://5000yan.com/poet/qianziwen.html"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}


def load():
    cache = HTML / "home.html"
    if cache.exists() and cache.stat().st_size > 10000:
        return cache.read_text(encoding="utf-8", errors="ignore")
    req = urllib.request.Request(URL, headers=HEADERS)
    text = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "ignore")
    cache.write_text(text, encoding="utf-8")
    return text


def main():
    text = load()
    block = re.search(r'<div class="pt-book-text">(.*?)</div>', text, flags=re.S)
    if not block:
        raise RuntimeError("pt-book-text not found")
    paragraphs = re.findall(r"<p>(.*?)</p>", block.group(1), flags=re.S)
    manifest = []
    parts = []
    for idx, p in enumerate(paragraphs, start=1):
        clean = re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", p)))
        if not clean:
            continue
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(f"# 第{idx}段\n\n{clean}\n", encoding="utf-8")
        manifest.append({"index": idx, "chars": len(clean)})
        parts.append(f"## 第{idx}段\n\n{clean}")
    (OUT / "千字文-周兴嗣_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("paragraphs:", len(manifest), "chars:", sum(x["chars"] for x in manifest),
          "empty:", sum(1 for x in manifest if x["chars"] == 0))


if __name__ == "__main__":
    main()
