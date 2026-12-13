#!/usr/bin/env python3
"""整理《颜氏家训》公版全文（颜之推，北齐—隋；20 篇）。

语料来源：Project Gutenberg eBook #25365（公版）：
  https://www.gutenberg.org/cache/epub/25365/pg25365.txt
缓存：source/html/ysjx.txt（.gitignore 忽略）。

产物：source/chapters/ch001.txt … ch020.txt、source/颜氏家训-颜之推_全文.txt、source/manifest.json
说明：20 篇正文；繁体转简体使用 opencc。段落结构为近似还原（按篇合并）。
版权：南北朝作品，公版。
"""

import json
import re
import time
from pathlib import Path

import opencc
import requests

URL = "https://www.gutenberg.org/cache/epub/25365/pg25365.txt"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}
CC = opencc.OpenCC("t2s")

TITLES = [
    ("序致第一", "序致第一"),
    ("教子第二", "教子第二"),
    ("兄弟第三", "兄弟第三"),
    ("後娶第四", "后娶第四"),
    ("治家第五", "治家第五"),
    ("風操第六", "风操第六"),
    ("慕賢第七", "慕贤第七"),
    ("勉學第八", "勉学第八"),
    ("文章第九", "文章第九"),
    ("名實第十", "名实第十"),
    ("涉務第十一", "涉务第十一"),
    ("省事第十二", "省事第十二"),
    ("止足第十三", "止足第十三"),
    ("誡兵第十四", "诫兵第十四"),
    ("養生第十五", "养生第十五"),
    ("歸心第十六", "归心第十六"),
    ("書證第十七", "书证第十七"),
    ("音辭第十八", "音辞第十八"),
    ("雜藝第十九", "杂艺第十九"),
    ("終制第二十", "终制第二十"),
]


def get():
    cache = HTML / "ysjx.txt"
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
    lines = raw.splitlines()
    # 定位各篇标题行
    marks = []
    for i, l in enumerate(lines):
        s = l.strip()
        for trad, simp in TITLES:
            if s == trad:
                marks.append((i, simp))
    if len(marks) != 20:
        raise SystemExit(f"expected 20 chapters, got {len(marks)}")
    manifest = []
    all_parts = []
    for idx, (line_no, title) in enumerate(marks, 1):
        end = marks[idx][0] if idx < len(marks) else len(lines)
        body = "".join(l.strip() for l in lines[line_no + 1:end] if l.strip())
        body = re.sub(r"\s+", "", body)
        body = CC.convert(body)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(title + "\n" + body + "\n", encoding="utf-8")
        manifest.append({"index": idx, "title": title, "chars": len(body)})
        all_parts.append(title + "\n" + body)
        print(f"{idx:02d} {title} chars={len(body)}", flush=True)
    full = "\n\n".join(all_parts) + "\n"
    (OUT / "颜氏家训-颜之推_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
