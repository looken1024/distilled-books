#!/usr/bin/env python3
"""整理《营造法式》公版全文（李诫，北宋；34 卷 + 提要/序/补遗）。

语料来源：Kanripo 漢籍リポジトリ KR2m0056（文渊阁四库全书本，公版），
经 jsDelivr 镜像取纯文本：
  https://cdn.jsdelivr.net/gh/kanripo/KR2m0056@master/KR2m0056_XXX.txt
缓存：source/html/KR2m0056_XXX.txt（.gitignore 忽略）。

产物：source/chapters/ch001.txt（提要/札子/序）… ch036.txt（补遗）、
      source/营造法式-李诫_全文.txt、source/manifest.json

说明：Kanripo 原文无今人标点；去 Kanripo 标记与页码，繁体转简体（opencc）。
版权：北宋作品，公版。
"""

import html
import json
import re
import time
from pathlib import Path

import opencc
import requests

OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}
CC = opencc.OpenCC("t2s")
BASE = "https://cdn.jsdelivr.net/gh/kanripo/KR2m0056@master/KR2m0056_{:03d}.txt"

ITEMS = [("000", "提要·札子·序")] + [(f"{n:03d}", f"卷{n}") for n in range(1, 35)] + [("035", "补遗")]


def get(num):
    cache = HTML / f"KR2m0056_{num}.txt"
    if cache.exists():
        return cache.read_text(encoding="utf-8", errors="ignore")
    last = None
    for attempt in range(4):
        try:
            r = requests.get(BASE.format(int(num)), timeout=60, headers=HEADERS)
            r.raise_for_status()
            r.encoding = "utf-8"
            cache.write_text(r.text, encoding="utf-8")
            time.sleep(0.05)
            return r.text
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last


def clean(raw):
    lines = []
    for l in raw.splitlines():
        s = l.strip()
        if not s or s.startswith("#") or s.startswith("<pb:"):
            continue
        lines.append(s)
    text = "".join(lines).replace("¶", "")
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("/", "")
    text = CC.convert(text)
    return re.sub(r"\s+", "", text)


def main():
    manifest = []
    all_parts = []
    for idx, (num, title) in enumerate(ITEMS, 1):
        text = clean(get(num))
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(title + "\n" + text + "\n", encoding="utf-8")
        manifest.append({"index": idx, "title": title, "chars": len(text)})
        all_parts.append(title + "\n" + text)
        print(f"{idx:02d} {title} chars={len(text)}", flush=True)
    full = "\n\n".join(all_parts) + "\n"
    (OUT / "营造法式-李诫_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
