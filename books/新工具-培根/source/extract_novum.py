#!/usr/bin/env python3
"""整理《新工具》（Novum Organum, 1620）公版英文全文。

清单题名《工具论》，实为培根针对亚里士多德《工具论》而作的《新工具》。
语料来源：Project Gutenberg eBook #45988（Devey 编订英译本，公版）：
  https://www.gutenberg.org/cache/epub/45988/pg45988.txt
缓存：source/html/novum.txt（.gitignore 忽略）。

产物：source/chapters/ch001.txt（序言）、ch002.txt（第一卷）、ch003.txt（第二卷）、
      source/新工具-培根_全文.txt、source/manifest.json

说明：去 Gutenberg 头尾与行内断行，保留卷/条编号。第一卷 130 条，第二卷 52 条。
版权：1620 年原著已进入公版；本库所存为公版英译本，中文技能为本地二次整理。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

URL = "https://www.gutenberg.org/cache/epub/45988/pg45988.txt"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}


def get_text():
    cache = HTML / "novum.txt"
    if cache.exists():
        return cache.read_text(encoding="utf-8", errors="ignore")
    last = None
    for attempt in range(4):
        try:
            r = requests.get(URL, timeout=60, headers=HEADERS)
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


def join_paragraphs(block):
    """把按行折断的英文并回段：空行分段，段内单换行改为空格。"""
    paras = re.split(r"\n\s*\n", block)
    out = []
    for p in paras:
        p = " ".join(l.strip() for l in p.splitlines() if l.strip())
        p = re.sub(r"\s+", " ", p).strip()
        if p:
            out.append(p)
    return out


def main():
    raw = strip_boilerplate(get_text())
    i_pref = raw.index("\nPREFACE")
    i_b1 = raw.index("APHORISMS--BOOK I")
    i_b2 = raw.index("APHORISMS--BOOK II")

    book2 = raw[i_b2:]
    cut = book2.find("[Transcriber")
    if cut >= 0:
        book2 = book2[:cut]
    sections = [
        ("序言 PREFACE", raw[i_pref:i_b1]),
        ("第一卷 APHORISMS--BOOK I", raw[i_b1:i_b2]),
        ("第二卷 APHORISMS--BOOK II", book2),
    ]

    manifest = []
    all_parts = []
    for idx, (title, block) in enumerate(sections, 1):
        paras = join_paragraphs(block)
        # 去掉开头的标题行（全大写标题或含 APHORISMS 的副标题）
        while paras and (
            paras[0].isupper()
            or "APHORISMS" in paras[0]
            or paras[0].startswith("ON THE INTERPRETATION")
        ):
            paras = paras[1:]
        text = "\n".join(paras)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(title + "\n" + text + "\n", encoding="utf-8")
        manifest.append({
            "index": idx,
            "title": title,
            "paragraphs": len(paras),
            "chars": len(text),
            "words": len(text.split()),
        })
        all_parts.append(title + "\n" + text)
        print(f"{idx:02d} {title} paras={len(paras)} words={manifest[-1]['words']}", flush=True)

    full = "\n\n".join(all_parts) + "\n"
    (OUT / "新工具-培根_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("total words:", sum(m["words"] for m in manifest))


if __name__ == "__main__":
    main()
