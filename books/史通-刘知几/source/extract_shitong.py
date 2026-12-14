#!/usr/bin/env python3
"""整理《史通》公版全文（刘知几，唐；存 49 篇）。

语料来源：殆知阁「史通」公版页：
  https://daizhige.org/史藏/史评/史通.html
缓存：source/html/shitong.html（.gitignore 忽略）。

产物：source/chapters/ch001.txt … ch050.txt（原序 + 内篇 36 + 外篇 13）、
      source/史通-刘知几_全文.txt、source/manifest.json
说明：正文已为简体；内篇《体统》《纰缪》《弛张》三篇早已亡佚，不在今存 49 篇内。
版权：唐代作品，已进入公版。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

URL = "https://daizhige.org/%E5%8F%B2%E8%97%8F/%E5%8F%B2%E8%AF%84/%E5%8F%B2%E9%80%9A.html"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}

HEADINGS = ["原序"] + [
    f"内篇 {n}" for n in [
        "六家第一", "二体第二", "载言第三", "本纪第四", "世家第五", "列传第六",
        "表历第七", "书志第八", "论赞第九", "序例第十", "题目第十一", "断限第十二",
        "编次第十三", "称谓第十四", "采撰第十五", "载文第十六", "补注第十七",
        "因习第十八", "邑里第十九", "言语第二十", "浮词第二十一", "叙事第二十二",
        "品藻第二十三", "直书第二十四", "曲笔第二十五", "鉴识第二十六", "探赜第二十七",
        "摸拟第二十八", "书事第二十九", "人物第三十", "覈才第三十一", "序传第三十二",
        "烦省第三十三", "杂述第三十四", "辨职第三十五", "自叙第三十六",
    ]
] + [
    f"外篇 {n}" for n in [
        "史官建置第一", "古今正史第二", "疑古第三", "惑经第四", "申左第五",
        "点繁第六", "杂说上第七", "杂说中第八", "杂说下第九",
        "汉书五行志错误第十", "汉书五行志杂驳第十一", "暗惑第十二", "忤时第十三",
    ]
]


def get():
    cache = HTML / "shitong.html"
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
    first = raw.find("原序")
    start = raw.find("原序", first + 2)
    meta = raw.find('<div class="document-meta">')
    end = raw.rfind("</p>", start, meta if meta > start else len(raw))
    if start < 0 or end < 0:
        raise SystemExit("body not found")
    body = clean(raw[start:end])

    pos = []
    cursor = 0
    for h in HEADINGS:
        i = body.find(h, cursor)
        if i < 0:
            i = body.find(h.replace(" ", ""), cursor)
        if i < 0:
            raise SystemExit(f"heading not found: {h}")
        pos.append((h, i))
        cursor = i + len(h)

    manifest = []
    parts = []
    for idx, (h, i) in enumerate(pos, 1):
        j = pos[idx][1] if idx < len(pos) else len(body)
        seg = body[i + len(h):j].strip()
        seg = re.sub(r"\n+", "\n", seg)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(h + "\n" + seg + "\n", encoding="utf-8")
        manifest.append({"index": idx, "title": h, "chars": len(seg)})
        parts.append(h + "\n" + seg)
        print(f"{idx:02d} {h} chars={len(seg)}", flush=True)
    full = "\n\n".join(parts) + "\n"
    (OUT / "史通-刘知几_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("sections:", len(manifest), "total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
