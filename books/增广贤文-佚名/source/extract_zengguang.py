#!/usr/bin/env python3
"""整理《增广贤文》公版全文（佚名，明清；上集/下集、逐段谚语格言）。

语料来源：5000言「诗词通典」《增广贤文》全文页（公版）：
  https://5000yan.com/poet/zengguangxianwen.html
说明：全文按上集/下集分块，块内 <div class="pt-book-text"><p>…</p>
  逐段收录；每段为一句或两句谚语、格言，无注释与白话混入。
产物：source/chapters/ch001.txt…chN.txt、source/增广贤文-佚名_全文.txt、
      source/manifest.json
版权：明清作品，已进入公版。
"""

import html
import json
import re
import urllib.request
from pathlib import Path

URL = "https://5000yan.com/poet/zengguangxianwen.html"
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
    vols = re.findall(r'<h3 class="pt-book-chapter-title"[^>]*>(.*?)</h3>\s*<div class="pt-book-text">(.*?)</div>', text, flags=re.S)
    manifest = []
    parts = []
    idx = 0
    for vol_raw, body in vols:
        vol = re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", vol_raw)))
        for p in re.findall(r"<p>(.*?)</p>", body, flags=re.S):
            clean = re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", p)))
            if not clean:
                continue
            idx += 1
            (CHAPTERS / f"ch{idx:03d}.txt").write_text(f"# {vol}\n\n{clean}\n", encoding="utf-8")
            manifest.append({"index": idx, "volume": vol, "chars": len(clean)})
            parts.append(f"## 第{idx}条 {vol}\n\n{clean}")
    (OUT / "增广贤文-佚名_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    from collections import Counter
    print("entries:", len(manifest), "chars:", sum(x["chars"] for x in manifest),
          "empty:", sum(1 for x in manifest if x["chars"] == 0))
    print(Counter(x["volume"] for x in manifest))


if __name__ == "__main__":
    main()
