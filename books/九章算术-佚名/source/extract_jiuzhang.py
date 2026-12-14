#!/usr/bin/env python3
"""整理《九章算术》公版全文（不详作者；刘徽注）。

语料来源：殆知阁「九章算经点校」公版页：
  https://daizhige.org/子藏/算法/九章算经.html
缓存：source/html/index.html（.gitignore 忽略）。

产物：source/chapters/ch001.txt（提要）… ch011.txt（卷九）、
      source/九章算术-佚名_全文.txt、source/manifest.json

说明：提要 + 刘徽序 + 九卷 246 题；繁体转简体（opencc），「荅」统一为「答」。
版权：汉代作品，公版。
"""

import html
import json
import re
import time
from pathlib import Path

import opencc
import requests

URL = "https://daizhige.org/%E5%AD%90%E8%97%8F/%E7%AE%97%E6%B3%95/%E4%B9%9D%E7%AB%A0%E7%AE%97%E7%BB%8F.html"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}
CC = opencc.OpenCC("t2s")


def get():
    cache = HTML / "index.html"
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


def extract_text(raw):
    m = re.search(r'<div class="text-content"[^>]*>(.*?)</div>', raw, re.S)
    body = m.group(1) if m else raw
    body = body.replace("<br>", "\n").replace("<br/>", "\n").replace("<br />", "\n")
    body = html.unescape(re.sub(r"<[^>]+>", "", body))
    body = re.sub(r"[ \t\r\u3000]+", "", body)
    lines = [l.strip() for l in body.splitlines() if l.strip()]
    return "\n".join(lines)


def main():
    text = extract_text(get())
    # 去掉目录与尾部重复：取第二到第三个「九章算术提要」之间
    idxs = [m.start() for m in re.finditer("九章算术提要", text)]
    start = idxs[1] if len(idxs) > 1 else 0
    end = idxs[2] if len(idxs) > 2 else len(text)
    body = text[start:end]
    # 以卷标题切分
    marks = [(m.start(), m.group(0)) for m in re.finditer(r"九章算术卷第[一二三四五六七八九]", body)]
    if not marks:
        raise SystemExit("no volume headings")
    sections = []
    pre = body[:marks[0][0]]
    # 提要 + 刘徽序
    if pre.strip():
        sections.append(("提要·刘徽序", pre))
    for i, (pos, title) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(body)
        sections.append((title, body[pos:end]))
    # 去目录残片：同标题保留最长内容
    best = {}
    for title, content in sections:
        if len(content) < 50:
            continue
        if title not in best or len(content) > len(best[title]):
            best[title] = content
    sections = list(best.items())
    manifest = []
    all_parts = []
    for idx, (title, content) in enumerate(sections, 1):
        content = CC.convert(content).replace("荅", "答")
        title = CC.convert(title)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(title + "\n" + content + "\n", encoding="utf-8")
        manifest.append({"index": idx, "title": title, "chars": len(content)})
        all_parts.append(title + "\n" + content)
        print(f"{idx:02d} {title} chars={len(content)}", flush=True)
    full = "\n\n".join(all_parts) + "\n"
    (OUT / "九章算术-佚名_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
