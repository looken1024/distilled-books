#!/usr/bin/env python3
"""抓取并整理《中国哲学简史》正文（冯友兰，1947 英文讲稿；中译）。

语料来源：
  https://chinesebooks.github.io/xiandai/zhongguozhexuejianshi/
  28 章正文（无自序/编者引言）。页面缓存：source/html/（.gitignore 忽略）。
产物：source/chapters/ch001.txt … ch028.txt、source/中国哲学简史-冯友兰_全文.txt、source/manifest.json

说明：该公开文本为扫描整理本，存在少量 OCR 误字与按行折行；仅取正文段，去掉站内导航、
推荐书目与页脚。引文核验时按去空白后的子串比对。

版权提示：冯友兰（1895–1990）作品未进入公版；本库仅作本地个人学习与短引文锚点，
不对外分发全文。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

BASE = "https://chinesebooks.github.io/xiandai/zhongguozhexuejianshi/"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}


def get(url, cache_name):
    cache = HTML / cache_name
    if cache.exists():
        return cache.read_text(encoding="utf-8", errors="ignore")
    last = None
    for attempt in range(4):
        try:
            r = requests.get(url, timeout=60, headers=HEADERS)
            r.raise_for_status()
            r.encoding = "utf-8"
            cache.write_text(r.text, encoding="utf-8")
            time.sleep(0.05)
            return r.text
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last


def to_lines(raw):
    s = re.sub(r"<script.*?</script>", "", raw, flags=re.S)
    s = re.sub(r"<style.*?</style>", "", s, flags=re.S)
    s = html.unescape(re.sub(r"<[^>]+>", "\n", s))
    s = re.sub(r"[ \t\r]+", "", s)
    return [l.strip() for l in s.split("\n") if l.strip()]


def extract_body(lines):
    nav = re.compile(r"^【(第.+篇|回目录|下一篇|上一篇|最后一篇|目录)】$")
    nav_idx = [i for i, l in enumerate(lines) if nav.match(l)]
    if len(nav_idx) >= 2:
        body = lines[nav_idx[0] + 1:nav_idx[-1]]
    elif nav_idx:
        body = lines[nav_idx[0] + 1:]
    else:
        body = lines
    drop = {"【回目录】", "【下一篇】", "【上一篇】", "【最后一篇】", "：", ":", "【目录】"}
    return [l for l in body if l not in drop and not nav.match(l)]



def main():
    index_raw = get(BASE, "index.html")
    lines = to_lines(index_raw)
    # 解析目录链接与标题
    raw_links = re.findall(
        r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', index_raw, re.S
    )
    chapters = []
    seen = set()
    for href, txt in raw_links:
        title = html.unescape(re.sub(r"<[^>]+>", "", txt)).strip().strip(">").strip()
        if "zhongguozhexuejianshi" not in href or not re.search(r"\d+\.html", href):
            continue
        if href in seen:
            continue
        seen.add(href)
        chapters.append((href, title))
    if not chapters:
        raise SystemExit("no chapters parsed")

    manifest = []
    all_chapters = []
    for idx, (url, title) in enumerate(chapters, 1):
        raw = get(url, f"ch{idx:03d}.html")
        body = extract_body(to_lines(raw))
        text = "\n".join(body)
        chapter = f"{title}\n{text}\n"
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(chapter, encoding="utf-8")
        manifest.append({
            "index": idx,
            "title": title,
            "url": url,
            "paragraphs": len(body),
            "chars": len(re.sub(r"\s+", "", text)),
        })
        all_chapters.append(chapter.strip())
        print(f"{idx:02d} {title} paras={len(body)} chars={manifest[-1]['chars']}", flush=True)

    full = "\n\n".join(all_chapters) + "\n"
    (OUT / "中国哲学简史-冯友兰_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
