#!/usr/bin/env python3
"""整理《幽梦影》公版全文（张潮，清；219 则）。

语料来源：5000言《幽梦影》原文全文页（公版）：
  https://youmengying.5000yan.com/1.html … /219.html
说明：逐则抓取「原文」段（class="para-yuanwen"），跳过译文、点评与注释。
产物：source/chapters/ch001.txt … ch219.txt、source/幽梦影-张潮_全文.txt、source/manifest.json
版权：清代作品，已进入公版。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

BASE = "https://youmengying.5000yan.com/{}.html"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}


def get(i):
    cache = HTML / f"{i}.html"
    if cache.exists():
        return cache.read_text(encoding="utf-8", errors="ignore")
    last = None
    for attempt in range(3):
        try:
            r = requests.get(BASE.format(i), timeout=40, headers=HEADERS)
            r.raise_for_status()
            r.encoding = "utf-8"
            cache.write_text(r.text, encoding="utf-8")
            time.sleep(0.08)
            return r.text
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last


def extract(h):
    blocks = re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', h, flags=re.S)
    if not blocks:
        return None
    t = re.sub(r"<[^>]+>", "", blocks[0])
    t = html.unescape(t).strip()
    t = re.sub(r"\s+", "", t)
    return t


def main():
    manifest = []
    parts = []
    for i in range(1, 220):
        h = get(i)
        text = extract(h)
        if not text:
            raise SystemExit(f"no original text at {i}")
        (CHAPTERS / f"ch{i:03d}.txt").write_text(text + "\n", encoding="utf-8")
        manifest.append({"index": i, "chars": len(text)})
        parts.append(text)
        print(f"{i:03d} chars={len(text)}", flush=True)
    full = "\n\n".join(parts) + "\n"
    (OUT / "幽梦影-张潮_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("sections:", len(manifest), "total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
