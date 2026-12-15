#!/usr/bin/env python3
"""整理《弟子规》公版全文（李毓秀，清；92 个原文条目页）。

语料来源：5000言《弟子规》全文逐句解释（公版）：
  https://dizigui.5000yan.com/
说明：从目录页与各页内链发现条目页（数字 ID），抓取第一个
  <p class="para-yuanwen"> 原文段，去除注释编号后拼接。
  跳过白话解释、注释与配图。
产物：source/chapters/ch001.txt … chN.txt、source/弟子规-李毓秀_全文.txt、source/manifest.json
版权：清代作品，已进入公版。
"""

import html
import json
import re
import time
import urllib.request
from pathlib import Path

BASE = "https://dizigui.5000yan.com/"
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
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            text = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "ignore")
            cache.write_text(text, encoding="utf-8")
            return text
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last


def extract(text):
    blocks = re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', text, flags=re.S)
    if not blocks:
        return ""
    clean = [html.unescape(re.sub(r"<[^>]+>", "", b)) for b in blocks]
    for i, b in enumerate(clean):
        if re.search(r"[①②③④⑤⑥⑦⑧⑨⑩]", b) or "〔" in b:
            clean = clean[:i]
            break
    return re.sub(r"\s+", "", "".join(clean))


def main():
    home = get(BASE, "home.html")
    ids = sorted(set(re.findall(r'href=["\']https://dizigui\.5000yan\.com/(\d+)\.html["\']', home)), key=int)
    queue = list(ids)
    seen = set(ids)
    while queue:
        pid = queue.pop(0)
        page = get(f"{BASE}{pid}.html", f"{pid}.html")
        for h in re.findall(r'href=["\']https://dizigui\.5000yan\.com/(\d+)\.html["\']', page):
            if h not in seen:
                seen.add(h)
                ids.append(h)
                queue.append(h)
    ids.sort(key=int)
    print("article pages:", len(ids))

    manifest = []
    parts = []
    for idx, pid in enumerate(ids, start=1):
        text = get(f"{BASE}{pid}.html", f"{pid}.html")
        body = extract(text)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(f"# {pid}\n\n{body}\n", encoding="utf-8")
        manifest.append({"index": idx, "page_id": pid, "chars": len(body)})
        parts.append(f"## 第{idx}条 [{pid}]\n\n{body}")
    (OUT / "弟子规-李毓秀_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("total chars:", sum(m["chars"] for m in manifest), "empty:", sum(1 for m in manifest if m["chars"] == 0))


if __name__ == "__main__":
    main()
