#!/usr/bin/env python3
"""整理《搜神记》公版全文（干宝，东晋；原序 + 463 条异闻）。

语料来源：5000言《搜神记》原文及白话文翻译（公版）：
  https://soushenji.5000yan.com/
说明：目录页给出原序页与 463 个条目页（数字 ID）。条目页抓第一个
  <p class="para-yuanwen"> 原文段；原序页抓 category-block-text 中【原文】至【注释】之间的正文。
  跳过白话译文、注释编号与配图。
产物：source/chapters/ch000.txt（原序）、ch001.txt … ch463.txt、source/搜神记-干宝_全文.txt、source/manifest.json
版权：东晋作品，已进入公版。
"""

import html
import json
import re
import time
import urllib.request
from pathlib import Path

BASE = "https://soushenji.5000yan.com/"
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
            text = urllib.request.urlopen(req, timeout=45).read().decode("utf-8", "ignore")
            cache.write_text(text, encoding="utf-8")
            return text
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last


def clean(fragment):
    t = html.unescape(re.sub(r"<[^>]+>", "", fragment))
    return re.sub(r"\s+", "", t)


def extract_entry(text):
    blocks = re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', text, flags=re.S)
    if not blocks:
        return ""
    clean_blocks = [clean(b) for b in blocks]
    for i, b in enumerate(clean_blocks):
        if "①" in b:
            clean_blocks = clean_blocks[:i]
            break
    return "".join(clean_blocks)


def extract_preface(text):
    m = re.search(r'class="category-block-text"[^>]*>(.*?)(?:<strong>【注释】|</div>\s*</div>)', text, flags=re.S)
    if not m:
        return ""
    body = m.group(1)
    body = re.sub(r"<strong>【原文】</strong>", "", body)
    parts = [clean(x) for x in re.findall(r"<div>(.*?)</div>", body, flags=re.S)]
    parts = [p for p in parts if p and "【原文】" not in p]
    return "".join(parts)


def main():
    home = get(BASE, "home.html")
    ids = sorted(set(re.findall(r'href=["\']https://soushenji\.5000yan\.com/(\d+)\.html["\']', home)), key=int)
    print("entry pages:", len(ids))

    entries = [("原序", "yuanxu", extract_preface(get(f"{BASE}yuanxu/", "yuanxu.html")))]
    for pid in ids:
        entries.append((pid, pid, extract_entry(get(f"{BASE}{pid}.html", f"{pid}.html"))))

    manifest = []
    parts = []
    for idx, (title, page_id, body) in enumerate(entries):
        name = f"ch{idx:03d}.txt"
        (CHAPTERS / name).write_text(f"# {title}\n\n{body}\n", encoding="utf-8")
        manifest.append({"index": idx, "title": title, "page_id": page_id, "chars": len(body)})
        parts.append(f"## 第{idx}条 {title}\n\n{body}")
        if idx % 100 == 0:
            print(name, title, len(body))
    (OUT / "搜神记-干宝_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("total chars:", sum(m["chars"] for m in manifest), "empty:", sum(1 for m in manifest if m["chars"] == 0))


if __name__ == "__main__":
    main()
