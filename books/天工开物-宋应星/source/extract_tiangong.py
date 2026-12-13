#!/usr/bin/env python3
"""整理《天工开物》公版全文（宋应星，明崇祯十年，1637）。

语料来源：文案快公版古籍全文（底本为公版 EPUB）：
  https://wenankuai.com/books/天工开物
缓存：source/html/tgkw.html（.gitignore 忽略）。

产物：source/chapters/ch001.txt … ch018.txt、source/天工开物-宋应星_全文.txt、source/manifest.json
说明：18 卷（上篇 6、中篇 7、下篇 5）；自序未收（公开源多为节选），正文完整。
版权：明代作品，公版。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

URL = "https://wenankuai.com/books/%E5%A4%A9%E5%B7%A5%E5%BC%80%E7%89%A9"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}


def get():
    cache = HTML / "tgkw.html"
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


def clean(x):
    x = html.unescape(re.sub(r"<[^>]+>", "", x))
    x = x.replace("\ue402", "")
    return re.sub(r"\s+", "", x).strip()


def main():
    raw = get()
    sections = re.findall(
        r'<section id="chapter-(\d+)"><h3>(.*?)</h3>(.*?)</section>', raw, re.S
    )
    if not sections:
        raise SystemExit("no sections parsed")
    manifest = []
    all_parts = []
    for idx, (num, title, body) in enumerate(sections, 1):
        title = clean(title)
        paras = [clean(p) for p in re.findall(r"<p[^>]*>(.*?)</p>", body, re.S)]
        paras = [p for p in paras if p]
        text = "\n".join(paras)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(title + "\n" + text + "\n", encoding="utf-8")
        manifest.append({
            "index": idx,
            "title": title,
            "paragraphs": len(paras),
            "chars": len(text),
        })
        all_parts.append(title + "\n" + text)
        print(f"{idx:02d} {title} paras={len(paras)} chars={len(text)}", flush=True)
    full = "\n\n".join(all_parts) + "\n"
    (OUT / "天工开物-宋应星_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
