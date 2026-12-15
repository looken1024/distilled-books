#!/usr/bin/env python3
"""整理《声律启蒙》公版全文（车万育，清；上下卷三十韵 90 段）。

语料来源：5000言「诗词通典」《声律启蒙》全文页（公版）：
  https://5000yan.com/poet/shenglvqimeng.html
说明：全文内嵌于该页，按 <h3 class="pt-book-chapter-title" id="cN">韵名</h3>
  分韵，紧随 <div class="pt-book-text"><p>…</p> 为原文段；每韵 3 段，共 90 段。
产物：source/chapters/ch001.txt…ch090.txt、source/声律启蒙-车万育_全文.txt、
      source/manifest.json
版权：清代作品，已进入公版。
"""

import html
import json
import re
import urllib.request
from pathlib import Path

URL = "https://5000yan.com/poet/shenglvqimeng.html"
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
    pattern = re.compile(
        r'<h3 class="pt-book-chapter-title" id="c\d+">(.*?)</h3>'
        r'<div class="pt-book-text">(.*?)</div>',
        flags=re.S,
    )
    manifest = []
    parts = []
    idx = 0
    for m in pattern.finditer(text):
        rhyme = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
        paragraphs = re.findall(r"<p>(.*?)</p>", m.group(2), flags=re.S)
        for p in paragraphs:
            idx += 1
            clean = re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", p)))
            if not clean:
                continue
            (CHAPTERS / f"ch{idx:03d}.txt").write_text(f"# {rhyme}\n\n{clean}\n", encoding="utf-8")
            manifest.append({"index": idx, "rhyme": rhyme, "chars": len(clean)})
            parts.append(f"## 第{idx}段 {rhyme}\n\n{clean}")
    (OUT / "声律启蒙-车万育_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("paragraphs:", idx, "rhymes:", len({x["rhyme"] for x in manifest}),
          "chars:", sum(x["chars"] for x in manifest), "empty:", sum(1 for x in manifest if x["chars"] == 0))


if __name__ == "__main__":
    main()
