#!/usr/bin/env python3
"""整理《幼学琼林》公版全文（程登吉，明；四卷）。

语料来源：Project Gutenberg eBook #52269（公版）：
  https://www.gutenberg.org/cache/epub/52269/pg52269.txt
缓存：source/html/yxql.txt（.gitignore 忽略）。

产物：source/chapters/ch001.txt … ch033.txt（按门类切分）、
      source/幼学琼林-程登吉_全文.txt、source/manifest.json
说明：繁体转简体（opencc）；按天文、地舆、岁时……花木等门类切分。
版权：明代作品，已进入公版。
"""

import json
import re
import time
from pathlib import Path

import opencc
import requests

URL = "https://www.gutenberg.org/cache/epub/52269/pg52269.txt"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}
CC = opencc.OpenCC("t2s")

CATS = [
    "天文", "地輿", "歲時", "朝廷", "文臣", "武職",
    "祖孫父子", "兄弟", "夫婦", "叔侄", "師生", "朋友賓主",
    "婚姻", "婦女", "外戚", "老幼壽誕", "身體", "衣服",
    "人事", "飲食", "宮室", "器用", "珍寶", "貧富", "疾病死喪",
    "文事", "科第", "製作", "技藝", "訟獄", "釋道鬼神", "鳥獸", "花木",
]


def get():
    cache = HTML / "yxql.txt"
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
        text = text[: text.find("*** END OF THE PROJECT GUTENBERG EBOOK")]
    return text


def main():
    raw = strip_boilerplate(get())
    lines = [l.replace("\r", "").strip() for l in raw.splitlines()]
    sections = []
    title = None
    buf = []
    for line in lines:
        if line in CATS:
            if title is not None:
                sections.append((title, "\n".join(buf).strip()))
            title = line
            buf = []
        elif title is not None and line and not re.fullmatch(r"卷[一二三四]", line):
            buf.append(line)
    if title is not None:
        sections.append((title, "\n".join(buf).strip()))

    manifest = []
    parts = []
    for idx, (t, text) in enumerate(sections, 1):
        t2 = CC.convert(t)
        text2 = CC.convert(text)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(t2 + "\n" + text2 + "\n", encoding="utf-8")
        manifest.append({"index": idx, "title": t2, "chars": len(text2)})
        parts.append(t2 + "\n" + text2)
        print(f"{idx:02d} {t2} chars={len(text2)}", flush=True)
    full = "\n\n".join(parts) + "\n"
    (OUT / "幼学琼林-程登吉_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("sections:", len(sections), "total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
