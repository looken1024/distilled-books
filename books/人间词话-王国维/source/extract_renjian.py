#!/usr/bin/env python3
"""整理《人间词话》公版全文（王国维，1877–1927；64 则）。

语料来源：Project Gutenberg eBook #24112（公版）：
  https://www.gutenberg.org/cache/epub/24112/pg24112.txt
缓存：source/html/rjch.txt（.gitignore 忽略）。

产物：source/chapters/ch001.txt … ch064.txt、source/人间词话-王国维_全文.txt、source/manifest.json
说明：64 则正文（含原注），繁体转简体（opencc）。
版权：王国维 1927 年去世，作品已进入公版。
"""

import json
import re
import time
from pathlib import Path

import opencc
import requests

URL = "https://www.gutenberg.org/cache/epub/24112/pg24112.txt"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}
CC = opencc.OpenCC("t2s")

CN_NUM = "一二三四五六七八九十百"


def get():
    cache = HTML / "rjch.txt"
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


def strip_boilerplate(text):
    m1 = text.find("*** START OF THE PROJECT GUTENBERG EBOOK")
    m2 = text.find("*** END OF THE PROJECT GUTENBERG EBOOK")
    if m1 >= 0:
        text = text[m1:]
        text = text.split("\n", 1)[1] if "\n" in text else text
    if m2 >= 0:
        text = text[:text.find("*** END OF THE PROJECT GUTENBERG EBOOK")]
    return text


def main():
    raw = strip_boilerplate(get())
    lines = [l.strip() for l in raw.splitlines()]
    # 找第一则标题「一」（作者小传之后）
    start = None
    for i, l in enumerate(lines):
        if l == "一":
            start = i
            break
    if start is None:
        raise SystemExit("no section 1")
    lines = lines[start:]
    # 按纯中文数字行切分
    sections = []
    cur_title = None
    buf = []
    for l in lines:
        if re.fullmatch(rf"[{CN_NUM}]{{1,3}}", l):
            if cur_title is not None:
                sections.append((cur_title, "\n".join(buf).strip()))
            cur_title = l
            buf = []
        elif cur_title is not None:
            buf.append(l)
    if cur_title is not None:
        sections.append((cur_title, "\n".join(buf).strip()))
    # 只保留 64 则（去尾部非条目）
    sections = [(t, b) for t, b in sections if b]
    manifest = []
    all_parts = []
    for idx, (title, body) in enumerate(sections, 1):
        title = CC.convert(title)
        body = CC.convert(body)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(title + "\n" + body + "\n", encoding="utf-8")
        manifest.append({"index": idx, "title": title, "chars": len(body)})
        all_parts.append(title + "\n" + body)
        print(f"{idx:02d} {title} chars={len(body)}", flush=True)
    full = "\n\n".join(all_parts) + "\n"
    (OUT / "人间词话-王国维_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("sections:", len(sections), "total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
