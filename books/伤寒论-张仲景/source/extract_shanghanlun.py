#!/usr/bin/env python3
"""整理《伤寒论》公版全文（张仲景，东汉；22 篇正文 + 辨脉/平脉等）。

语料来源：5000言《伤寒论》原文页（公版）：
  https://shanghanlun.5000yan.com/33474.html … 33496.html
说明：逐章抓取「原文」段（class="para-yuanwen"），跳过白话译文、注释与朗读摘要。
产物：source/chapters/ch001.txt … ch023.txt、source/伤寒论-张仲景_全文.txt、source/manifest.json
版权：东汉作品，已进入公版。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

IDS = list(range(33474, 33497))
BASE = "https://shanghanlun.5000yan.com/{}.html"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}


def get(i):
    cache = HTML / f"{i}.html"
    if cache.exists() and cache.stat().st_size > 1000:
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
    out = []
    for b in blocks:
        t = re.sub(r"<[^>]+>", "", b)
        t = html.unescape(t)
        t = re.sub(r"\s+", "", t)
        if t:
            out.append(t)
    return out


def main():
    manifest = []
    parts = []
    for idx, page_id in enumerate(IDS, start=1):
        paras = extract(get(page_id))
        text = "\n".join(paras)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(text + "\n", encoding="utf-8")
        manifest.append({"index": idx, "page_id": page_id, "blocks": len(paras), "chars": len(text)})
        parts.append(f"## 第{idx}篇\n\n{text}")
        print(f"ch{idx:03d} page={page_id} blocks={len(paras)} chars={len(text)}")
    (OUT / "伤寒论-张仲景_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
