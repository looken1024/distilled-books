#!/usr/bin/env python3
"""整理《梦溪笔谈》公版全文（沈括，北宋；26 卷）。

语料来源：Project Gutenberg eBook #7317（文渊阁四库全书本，公版）：
  https://www.gutenberg.org/cache/epub/7317/pg7317.txt
缓存：source/html/mxt.txt（.gitignore 忽略）。

产物：source/chapters/ch001.txt … ch026.txt、source/梦溪笔谈-沈括_全文.txt、source/manifest.json
说明：26 卷正文；补笔谈、续笔谈、序未收（本电子本不含）。繁体转简体使用 opencc。
段落结构为近似还原（原电子本每行间有空行，按卷合并为连续文本）。
版权：北宋作品，公版。
"""

import json
import re
import time
from pathlib import Path

import opencc
import requests

URL = "https://www.gutenberg.org/cache/epub/7317/pg7317.txt"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}
CC = opencc.OpenCC("t2s")


def get():
    cache = HTML / "mxt.txt"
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
    # 定位 26 个卷标题（繁体）
    marks = [(m.start(), m.group(1)) for m in re.finditer(r"【(卷[^】]+)】", raw)]
    if not marks:
        raise SystemExit("no volume headings")
    manifest = []
    all_parts = []
    for idx, (pos, title) in enumerate(marks, 1):
        end = marks[idx][0] if idx < len(marks) else len(raw)
        body = raw[pos:end]
        body = re.sub(r"^【[^】]+】", "", body)
        body = "".join(l.strip() for l in body.splitlines() if l.strip())
        body = re.sub(r"\s+", "", body)
        body = CC.convert(body)
        title = CC.convert(title)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(title + "\n" + body + "\n", encoding="utf-8")
        manifest.append({"index": idx, "title": title, "chars": len(body)})
        all_parts.append(title + "\n" + body)
        print(f"{idx:02d} {title} chars={len(body)}", flush=True)
    full = "\n\n".join(all_parts) + "\n"
    (OUT / "梦溪笔谈-沈括_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
