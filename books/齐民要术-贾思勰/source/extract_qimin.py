#!/usr/bin/env python3
"""整理《齐民要术》公版全文（贾思勰，北魏；10 卷 92 篇）。

语料来源：丛沓藏书公版原文（逐卷页，取原文，不取今译/注释）：
  https://www.congta.com/shu/b/097bf3c80e5c
缓存：source/html/<id>.html（.gitignore 忽略）。

产物：source/chapters/ch001.txt（自序）… ch012.txt（卷十）、
      source/齐民要术-贾思勰_全文.txt、source/manifest.json

说明：自序 + 杂说 + 十卷；逐卷落盘，保留卷内篇题与正文。
版权：北魏作品，公版。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

BASE = "https://www.congta.com/shu/c/"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}

ITEMS = [
    ("097bf3c80e5e", "自序"),
    ("097bf3c80e5f", "杂说"),
    ("097bf3c80e60", "卷一"),
    ("097bf3c80e61", "卷二"),
    ("097bf3c80e62", "卷三"),
    ("097bf3c80e63", "卷四"),
    ("097bf3c80e64", "卷五"),
    ("097bf3c80e65", "卷六"),
    ("097bf3c80e66", "卷七"),
    ("097bf3c80e67", "卷八"),
    ("097bf3c80e68", "卷九"),
    ("097bf3c80e69", "卷十"),
]

DROP = {"齐民要术", "潮阳郑氏", "卷一", "卷二", "卷三", "卷四", "卷五", "卷六", "卷七", "卷八", "卷九", "卷十", "自序", "杂说"}


def get(sid):
    cache = HTML / f"{sid}.html"
    if cache.exists():
        return cache.read_text(encoding="utf-8", errors="ignore")
    last = None
    for attempt in range(4):
        try:
            r = requests.get(BASE + sid, timeout=60, headers=HEADERS)
            r.raise_for_status()
            r.encoding = "utf-8"
            cache.write_text(r.text, encoding="utf-8")
            time.sleep(0.05)
            return r.text
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last


def clean(x):
    x = html.unescape(re.sub(r"<[^>]+>", "", x))
    return re.sub(r"\s+", "", x).strip()


def extract(raw):
    m = re.search(r'<div[^>]*id="md-content"[^>]*>(.*?)</div>', raw, re.S)
    body = m.group(1) if m else raw
    body = re.sub(r"<nav.*?</nav>", "", body, flags=re.S)
    items = re.findall(r"<h2[^>]*>(.*?)</h2>|<p[^>]*>(.*?)</p>", body, re.S)
    out = []
    for h, p in items:
        t = clean(h or p)
        if not t or t in DROP or len(t) < 3:
            continue
        out.append(t)
    return out


def main():
    manifest = []
    all_parts = []
    for idx, (sid, title) in enumerate(ITEMS, 1):
        raw = get(sid)
        paras = extract(raw)
        text = "\n".join(paras)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(title + "\n" + text + "\n", encoding="utf-8")
        manifest.append({"index": idx, "title": title, "paragraphs": len(paras), "chars": len(text)})
        all_parts.append(title + "\n" + text)
        print(f"{idx:02d} {title} paras={len(paras)} chars={len(text)}", flush=True)
    full = "\n\n".join(all_parts) + "\n"
    (OUT / "齐民要术-贾思勰_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
