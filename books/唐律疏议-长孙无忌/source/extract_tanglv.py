#!/usr/bin/env python3
"""整理《唐律疏议》公版全文（长孙无忌等，唐；30 卷 502 条）。

语料来源：殆知阁「唐律疏议」公版页：
  https://daizhige.org/史藏/政书/唐律疏议.html
缓存：source/html/tanglv.html（.gitignore 忽略）。

产物：source/chapters/ch001.txt … ch030.txt（按 ●卷 切分）、
      source/唐律疏议-长孙无忌_全文.txt、source/manifest.json
说明：保留「律条—疏议—问答」结构；仅作历史法律文献与方法研究，不构成法律意见。
版权：唐代作品，已进入公版。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

URL = "https://daizhige.org/%E5%8F%B2%E8%97%8F/%E6%94%BF%E4%B9%A6/%E5%94%90%E5%BE%8B%E7%96%8F%E8%AE%AE.html"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}

VOL_RE = re.compile(r"●\s*卷([一二三四五六七八九十]+)")


def get():
    cache = HTML / "tanglv.html"
    if cache.exists():
        return cache.read_text(encoding="utf-8", errors="ignore")
    last = None
    for attempt in range(4):
        try:
            r = requests.get(URL, timeout=120, headers=HEADERS)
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
    if s < 0 or e < 0:
        raise SystemExit("pre block not found")
    body = clean(raw[s + len("<pre><code>"):e])

    marks = list(VOL_RE.finditer(body))
    sections = []
    for i, m in enumerate(marks):
        j = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        sections.append((m.group(1), body[m.end():j].strip()))
    if not sections:
        raise SystemExit("no volumes")

    manifest = []
    parts = []
    for idx, (vol, text) in enumerate(sections, 1):
        head = f"卷{vol}"
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(head + "\n" + text + "\n", encoding="utf-8")
        manifest.append({"index": idx, "volume": head, "chars": len(text)})
        parts.append(head + "\n" + text)
        print(f"{idx:02d} {head} chars={len(text)}", flush=True)
    full = "\n\n".join(parts) + "\n"
    (OUT / "唐律疏议-长孙无忌_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("sections:", len(manifest), "total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
