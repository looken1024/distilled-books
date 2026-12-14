#!/usr/bin/env python3
"""整理《搜神后记》公版全文（陶潜，晋；10 卷）。

语料来源：殆知阁「搜神后记」公版页：
  https://daizhige.org/子藏/笔记/搜神后记.html
缓存：source/html/soushenhouji.html（.gitignore 忽略）。

产物：source/chapters/ch001.txt … ch010.txt（按 ●卷 切分）、
      source/搜神后记-陶潜_全文.txt、source/manifest.json
说明：今本十卷，旧题陶潜撰；志怪小说集，与干宝《搜神记》为不同书。
版权：晋代作品，已进入公版。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

URL = "https://daizhige.org/%E5%AD%90%E8%97%8F/%E7%AC%94%E8%AE%B0/%E6%90%9C%E7%A5%9E%E5%90%8E%E8%AE%B0.html"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}

VOL_RE = re.compile(r"●\s*卷([一二三四五六七八九十]+)")


def get():
    cache = HTML / "soushenhouji.html"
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


def clean(seg):
    seg = re.sub(r"<br\s*/?>", "\n", seg, flags=re.I)
    seg = re.sub(r"</p\s*>|<p[^>]*>", "\n", seg, flags=re.I)
    seg = re.sub(r"<[^>]+>", "", seg)
    seg = html.unescape(seg)
    seg = seg.replace("\u3000", " ").replace("\xa0", " ")
    seg = re.sub(r"[ \t]+", " ", seg)
    seg = re.sub(r"\n\s*\n+", "\n", seg)
    return seg.strip()


def main():
    raw = get()
    start = raw.find('class="markdown-content"')
    start = raw.find(">", start) + 1
    meta = raw.find('<div class="document-meta">')
    end = raw.rfind("</p>", start, meta if meta > start else len(raw))
    body = clean(raw[start:end])
    body = re.sub(r"^.*?撰\s*", "", body, count=1)
    marks = list(VOL_RE.finditer(body))
    sections = []
    for i, m in enumerate(marks):
        j = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        sections.append((m.group(1), body[m.end():j].strip()))

    manifest = []
    parts = []
    for idx, (vol, text) in enumerate(sections, 1):
        head = f"卷{vol}"
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(head + "\n" + text + "\n", encoding="utf-8")
        manifest.append({"index": idx, "volume": head, "chars": len(text)})
        parts.append(head + "\n" + text)
        print(f"{idx:02d} {head} chars={len(text)}", flush=True)
    full = "\n\n".join(parts) + "\n"
    (OUT / "搜神后记-陶潜_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("sections:", len(manifest), "total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
