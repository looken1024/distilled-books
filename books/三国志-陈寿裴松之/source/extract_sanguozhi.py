#!/usr/bin/env python3
"""整理《三国志》公版正文（陈寿撰、裴松之注，晋/南朝宋；逐年分段原文）。

语料来源：5000言《三国志》原文注释、裴注及白话翻译（公版）：
  https://sanguozhi.5000yan.com/
说明：原文页为连续数字 ID（约 46559–47655），每页含干净段与带注释编号段，
  只取第一个 <p class="para-yuanwen">；白话翻译页 title 含「翻译」，跳过。
产物：source/chapters/ch001.txt…chN.txt、source/三国志-陈寿裴松之_全文.txt、
      source/manifest.json
版权：晋/南朝宋作品，已进入公版。
"""

import html
import json
import re
import time
import urllib.request
import urllib.error
from pathlib import Path

BASE = "https://sanguozhi.5000yan.com/"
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
    pid = 46559
    manifest = []
    parts = []
    idx = 0
    while pid <= 47655:
        text = get(f"{BASE}{pid}.html", f"{pid}.html")
        tm = re.search(r"<title>(.*?)</title>", text, flags=re.S)
        title = clean(tm.group(1)).replace("-《三国志》", "").strip() if tm else str(pid)
        blocks = re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', text, flags=re.S)
        if "翻译" not in title and blocks:
            body = clean(blocks[0])
            if body:
                idx += 1
                (CHAPTERS / f"ch{idx:04d}.txt").write_text(f"# {title}\n\n{body}\n", encoding="utf-8")
                manifest.append({"index": idx, "page_id": pid, "title": title, "chars": len(body)})
                parts.append(f"## 第{idx}段 {title}\n\n{body}")
        if idx and idx % 200 == 0:
            print(f"ch{idx:04d}", title[:20], len(body))
        pid += 1
    (OUT / "三国志-陈寿裴松之_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("segments:", idx, "total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
