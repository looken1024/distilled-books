#!/usr/bin/env python3
"""整理《六韬》公版全文（旧题姜尚，战国；60 篇）。

语料来源：殆知阁「六韬」公版页：
  https://daizhige.org/子藏/兵家/六韬.html
缓存：source/html/liutao.html（.gitignore 忽略）。

产物：source/chapters/ch001.txt … ch060.txt（按篇切分）、
      source/六韬-姜尚_全文.txt、source/manifest.json
说明：按「第X」篇题切分；六韬分文、武、龙、虎、豹、犬六组。
版权：先秦作品，已进入公版。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

URL = "https://daizhige.org/%E5%AD%90%E8%97%8F/%E5%85%B5%E5%AE%B6/%E5%85%AD%E9%9F%AC.html"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}

HEAD_RE = re.compile(r"([\u4e00-\u9fa5]{2,5}第[一二三四五六七八九十]+)")


def get():
    cache = HTML / "liutao.html"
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
    s = raw.find("<pre><code>")
    e = raw.find("</code></pre>", s)
    body = clean(raw[s + len("<pre><code>"):e]) if s >= 0 and e >= 0 else clean(raw)
    marks = list(HEAD_RE.finditer(body))
    sections = []
    for i, m in enumerate(marks):
        j = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        sections.append((m.group(1), body[m.end():j].strip()))

    manifest = []
    parts = []
    for idx, (title, text) in enumerate(sections, 1):
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(title + "\n" + text + "\n", encoding="utf-8")
        manifest.append({"index": idx, "title": title, "chars": len(text)})
        parts.append(title + "\n" + text)
        print(f"{idx:02d} {title} chars={len(text)}", flush=True)
    full = "\n\n".join(parts) + "\n"
    (OUT / "六韬-姜尚_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("sections:", len(sections), "total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
