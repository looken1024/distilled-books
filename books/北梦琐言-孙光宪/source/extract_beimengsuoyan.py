#!/usr/bin/env python3
"""整理《北梦琐言》公版全文（孙光宪，五代；416 条原文条目页）。

语料来源：5000言《北梦琐言》原文（公版）：
  https://beimengsuoyan.5000yan.com/
说明：从目录页与各页内链发现条目页（数字 ID），抓取 reading-content
  正文段，跳过白话导读与注释。
产物：source/chapters/ch001.txt … chN.txt、source/北梦琐言-孙光宪_全文.txt、source/manifest.json
版权：五代作品，已进入公版。
"""

import html
import json
import re
import time
import urllib.request
from pathlib import Path

BASE = "https://beimengsuoyan.5000yan.com/"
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
    m = re.search(r'<article class="reading-content[^>]*>(.*?)</article>', text, flags=re.S)
    if not m:
        return ""
    ps = re.findall(r"<p[^>]*>(.*?)</p>", m.group(1), flags=re.S)
    if not ps:
        return ""
    parts = [html.unescape(re.sub(r"<[^>]+>", "", p)) for p in ps]
    parts = [re.sub(r"\[[^\]]*\]", "", p) for p in parts]
    parts = [p for p in parts if p and not p.startswith("译文")]
    return re.sub(r"\s+", "", "".join(parts))


def main():
    home = get(BASE, "home.html")
    ids = sorted(set(re.findall(r'href=["\']https://beimengsuoyan\.5000yan\.com/(\d+)\.html["\']', home)), key=int)
    queue = list(ids)
    seen = set(ids)
    while queue:
        pid = queue.pop(0)
        page = get(f"{BASE}{pid}.html", f"{pid}.html")
        for h in re.findall(r'href=["\']https://beimengsuoyan\.5000yan\.com/(\d+)\.html["\']', page):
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
        if idx % 100 == 0:
            print(f"ch{idx:03d}", pid, len(body))
    (OUT / "北梦琐言-孙光宪_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("total chars:", sum(m["chars"] for m in manifest), "empty:", sum(1 for m in manifest if m["chars"] == 0))


if __name__ == "__main__":
    main()
