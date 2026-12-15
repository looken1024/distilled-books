#!/usr/bin/env python3
"""整理《文字蒙求》公版全文（王筠，清；四卷象形/指事/会意/形声，1998 字条）。

语料来源：5000言「诗词通典」《文字蒙求》全文页（公版）：
  https://5000yan.com/poet/wenzimengqiu.html
说明：全文按四卷分块，块内为 <div class="pt-book-zi">字头</div> 紧跟
  <p>释义</p> 的连续结构。原书字旁古文字形网页以 □ 代替，罕见字依底本保留。
产物：source/chapters/ch001.txt…chN.txt、source/文字蒙求-王筠_全文.txt、
      source/manifest.json
版权：清代作品，已进入公版。
"""

import html
import json
import re
import urllib.request
from pathlib import Path

URL = "https://5000yan.com/poet/wenzimengqiu.html"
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


def clean(raw):
    return re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", raw)))


def main():
    text = load()
    vols = re.findall(r'<h2 class="pt-book-vol-title"[^>]*>(.*?)</h2>(.*?)(?=<h2 class="pt-book-vol-title"|</article>)', text, flags=re.S)
    manifest = []
    parts = []
    idx = 0
    for vol_raw, body in vols:
        vol = clean(vol_raw)
        preface = re.search(r'<div class="pt-book-text">(.*?)<div class="pt-book-zi">', body, flags=re.S)
        if preface:
            intro = clean(preface.group(1))
            if intro and len(intro) > 10:
                idx += 1
                (CHAPTERS / f"ch{idx:04d}.txt").write_text(f"# {vol} · 序\n\n{intro}\n", encoding="utf-8")
                manifest.append({"index": idx, "volume": vol, "character": "序", "chars": len(intro)})
                parts.append(f"## 第{idx}条 {vol} · 序\n\n{intro}")
        for m in re.finditer(r'<div class="pt-book-zi">(.*?)</div>\s*<p>(.*?)</p>', body, flags=re.S):
            zi = clean(m.group(1))
            gloss = clean(m.group(2))
            if not zi or not gloss:
                continue
            idx += 1
            (CHAPTERS / f"ch{idx:04d}.txt").write_text(f"# {vol} · {zi}\n\n{gloss}\n", encoding="utf-8")
            manifest.append({"index": idx, "volume": vol, "character": zi, "chars": len(gloss)})
            parts.append(f"## 第{idx}条 {vol} · {zi}\n\n{gloss}")
    (OUT / "文字蒙求-王筠_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    from collections import Counter
    print("entries:", len(manifest), "chars:", sum(x["chars"] for x in manifest),
          "empty:", sum(1 for x in manifest if x["chars"] == 0))
    print(Counter(x["volume"] for x in manifest))


if __name__ == "__main__":
    main()
