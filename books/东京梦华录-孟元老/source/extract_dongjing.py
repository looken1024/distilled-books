#!/usr/bin/env python3
"""整理《东京梦华录》公版全文（孟元老，宋）。

语料来源：殆知阁「东京梦华录」公版页：
  https://daizhige.org/史藏/地理/东京梦华录.html
缓存：source/html/dongjing.html（.gitignore 忽略）。

产物：source/chapters/ch001.txt …（序 + 卷一卷十下的 ○ 小节）、
      source/东京梦华录-孟元老_全文.txt、source/manifest.json
说明：按 ○ 小节切分，便于逐节引用；卷次写入标题。
版权：宋代作品，已进入公版。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

URL = "https://daizhige.org/%E5%8F%B2%E8%97%8F/%E5%9C%B0%E7%90%86/%E4%B8%9C%E4%BA%AC%E6%A2%A6%E5%8D%8E%E5%BD%95.html"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}

VOL_RE = re.compile(r"^卷[一二三四五六七八九十]+$")
SEC_RE = re.compile(r"^○\s*(.+)$")


def get():
    cache = HTML / "dongjing.html"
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
    start = raw.find("绍兴丁卯")
    if start < 0:
        raise SystemExit("序 not found")
    start = raw.rfind("<p", 0, start)
    meta = raw.find('<div class="document-meta">')
    end = raw.rfind("</p>", start, meta if meta > start else len(raw))
    body = clean(raw[start:end])

    sections = []
    vol = ""
    title = "序"
    buf = []
    for line in body.splitlines():
        line = line.strip()
        if not line:
            continue
        if VOL_RE.match(line):
            if buf and "".join(buf).strip():
                sections.append((vol, title, "\n".join(buf).strip()))
            vol = line
            title = ""
            buf = []
            continue
        m = SEC_RE.match(line)
        if m:
            if buf and "".join(buf).strip():
                sections.append((vol, title, "\n".join(buf).strip()))
            title = m.group(1).strip()
            buf = []
            continue
        if title == "序" and not vol:
            buf.append(line)
        elif title:
            buf.append(line)
    if buf and "".join(buf).strip():
        sections.append((vol, title, "\n".join(buf).strip()))

    manifest = []
    parts = []
    for idx, (vol, title, text) in enumerate(sections, 1):
        head = f"{vol} {title}".strip()
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(head + "\n" + text + "\n", encoding="utf-8")
        manifest.append({"index": idx, "volume": vol, "title": title, "chars": len(text)})
        parts.append(head + "\n" + text)
        print(f"{idx:02d} {head} chars={len(text)}", flush=True)
    full = "\n\n".join(parts) + "\n"
    (OUT / "东京梦华录-孟元老_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("sections:", len(sections), "total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
