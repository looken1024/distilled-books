#!/usr/bin/env python3
"""整理《山海经》公版全文（18 卷，622 个原文条目页）。

语料来源：5000言《山海经》全文及白话翻译（公版）：
  https://shanhaijing.5000yan.com/
说明：从目录页发现 18 卷分类页，再收集每卷的条目页（如 /1-1.html），
      抓取第一个 <p class="para-yuanwen"> 原文段，跳过白话译文、注释与配图。
      条目页自带「卷号.条号」前缀，按底本保留以便回查。
产物：source/chapters/ch001.txt … ch622.txt、source/山海经-佚名_全文.txt、source/manifest.json
版权：先秦至西汉作品，已进入公版。
"""

import html
import json
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

BASE = "https://shanhaijing.5000yan.com/"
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
        if "①" in b:
            clean = clean[:i]
            break
    return re.sub(r"\s+", "", "".join(clean))


def main():
    home = get(BASE, "home.html")
    cats = []
    for h in re.findall(r'href=["\'](https://shanhaijing\.5000yan\.com/[a-z0-9-]+/)["\']', home):
        if h not in cats:
            cats.append(h)
    print("category pages:", len(cats))

    entries = []
    for cat in cats:
        slug = cat.rstrip("/").split("/")[-1]
        page = get(cat, f"cat-{slug}.html")
        ids = sorted(set(re.findall(r'href=["\']https://shanhaijing\.5000yan\.com/(\d+-\d+)\.html["\']', page)), key=lambda x: tuple(map(int, x.split("-"))))
        for pid in ids:
            entries.append((slug, pid))
    print("article pages:", len(entries))

    results = {}
    with ThreadPoolExecutor(max_workers=10) as pool:
        futures = {pool.submit(get, f"{BASE}{pid}.html", f"{pid}.html"): (slug, pid) for slug, pid in entries}
        for n, future in enumerate(as_completed(futures), start=1):
            slug, pid = futures[future]
            try:
                results[(slug, pid)] = extract(future.result())
            except Exception as e:  # noqa: BLE001
                print("FAIL", slug, pid, e)
            if n % 100 == 0:
                print("fetched", n, "/", len(entries))

    manifest = []
    parts = []
    for idx, (slug, pid) in enumerate(entries, start=1):
        body = results.get((slug, pid), "")
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(f"# {slug} {pid}\n\n{body}\n", encoding="utf-8")
        manifest.append({"index": idx, "volume": slug, "page_id": pid, "chars": len(body)})
        parts.append(f"## 第{idx}条 [{slug} {pid}]\n\n{body}")
    (OUT / "山海经-佚名_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("total chars:", sum(m["chars"] for m in manifest), "empty:", sum(1 for m in manifest if m["chars"] == 0))


if __name__ == "__main__":
    main()
