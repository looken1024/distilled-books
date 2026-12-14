#!/usr/bin/env python3
"""整理《洗冤集录》公版全文（宋慈，南宋；5 卷 53 条）。

语料来源：中医笈成（jicheng.tw）公版全文（浙江大學圖書館掃描本）：
  https://jicheng.tw/tcm/book/洗冤集錄/index.html
缓存：source/html/index.html（.gitignore 忽略）。

产物：source/chapters/ch001.txt（原序）… ch054.txt、source/洗冤集录-宋慈_全文.txt、source/manifest.json
说明：原序 + 5 卷 53 条；繁体转简体（opencc）。保留条文标题与正文。
版权：南宋作品，公版。
"""

import html
import json
import re
import time
from pathlib import Path

import opencc
import requests

URL = "https://jicheng.tw/tcm/book/%E6%B4%97%E5%86%A4%E9%9B%86%E9%8C%84/index.html"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}
CC = opencc.OpenCC("t2s")


def get():
    cache = HTML / "index.html"
    if cache.exists():
        return cache.read_text(encoding="utf-8", errors="ignore")
    last = None
    for attempt in range(4):
        try:
            r = requests.get(URL, timeout=90, headers=HEADERS)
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
    x = re.sub(r"<[^>]+>", "", x)
    x = html.unescape(x)
    return re.sub(r"\s+", "", x).strip()


def main():
    raw = get()
    # 按 h2 切分条文；原序在第一个 h2 之前
    parts = re.split(r'<h2[^>]*>(.*?)</h2>', raw, flags=re.S)
    # parts[0] 含原序及首个 h2 前内容
    sections = []
    pre = parts[0]
    m = re.search(r'<h1[^>]*>原序</h1>(.*)', pre, re.S)
    if m:
        body = "".join(clean(p) for p in re.findall(r'<div[^>]*data-sec="p"[^>]*>(.*?)</div>', m.group(1), re.S))
        sections.append(("原序", body))
    for i in range(1, len(parts), 2):
        title = clean(parts[i])
        body_raw = parts[i + 1] if i + 1 < len(parts) else ""
        body = "".join(clean(p) for p in re.findall(r'<div[^>]*data-sec="p"[^>]*>(.*?)</div>', body_raw, re.S))
        if not body:
            # 兼容 <p> 标签
            body = "".join(clean(p) for p in re.findall(r'<p[^>]*>(.*?)</p>', body_raw, re.S))
        sections.append((title, body))
    # 去重、过滤空
    seen = set()
    items = []
    for title, body in sections:
        if not body or title in seen:
            continue
        seen.add(title)
        items.append((title, body))
    manifest = []
    all_parts = []
    for idx, (title, body) in enumerate(items, 1):
        title = CC.convert(title)
        body = CC.convert(body)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(title + "\n" + body + "\n", encoding="utf-8")
        manifest.append({"index": idx, "title": title, "chars": len(body)})
        all_parts.append(title + "\n" + body)
        print(f"{idx:02d} {title} chars={len(body)}", flush=True)
    full = "\n\n".join(all_parts) + "\n"
    (OUT / "洗冤集录-宋慈_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
