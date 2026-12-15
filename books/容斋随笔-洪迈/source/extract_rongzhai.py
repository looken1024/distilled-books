#!/usr/bin/env python3
"""整理《容斋随笔》公版全文（洪迈，南宋；329 则原文）。

语料来源：5000言《容斋随笔》全文白话在线阅读（公版）：
  https://rongzhai.5000yan.com/
说明：从目录页收集 329 则条目页（数字 ID），抓取 <p class="para-yuanwen">
  原文段，剔除注释 span、站内链接、题解与白话翻译；则名取自页面 title。
产物：source/chapters/ch001.txt…ch329.txt、source/容斋随笔-洪迈_全文.txt、
      source/manifest.json
版权：南宋作品，已进入公版。
"""

import html
import json
import re
import time
import urllib.request
import urllib.error
from pathlib import Path

BASE = "https://rongzhai.5000yan.com/"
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
            text = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "ignore")
            cache.write_text(text, encoding="utf-8")
            return text
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return ""
            last = e
            time.sleep(1 + attempt)
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last


def clean(raw):
    return re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", raw)))


def main():
    home = get(BASE, "home.html")
    ids = sorted(set(re.findall(r'href="https://rongzhai\.5000yan\.com/(\d+)\.html"', home)), key=int)
    print("entries:", len(ids))
    manifest = []
    parts = []
    for idx, pid in enumerate(ids, start=1):
        text = get(f"{BASE}{pid}.html", f"{pid}.html")
        title_m = re.search(r"<title>(.*?)</title>", text, flags=re.S)
        title = clean(title_m.group(1)).replace("-《容斋随笔》", "").strip() if title_m else pid
        blocks = re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', text, flags=re.S)
        body = clean(blocks[0]) if blocks else ""
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(f"# {title}\n\n{body}\n", encoding="utf-8")
        manifest.append({"index": idx, "page_id": pid, "title": title, "paragraphs": len(blocks), "chars": len(body)})
        parts.append(f"## 第{idx}则 {title}\n\n{body}")
        if idx % 100 == 0:
            print(f"ch{idx:03d}", title[:16], len(body))
    (OUT / "容斋随笔-洪迈_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("total chars:", sum(m["chars"] for m in manifest), "empty:", sum(1 for m in manifest if m["chars"] == 0))


if __name__ == "__main__":
    main()
