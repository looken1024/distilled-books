#!/usr/bin/env python3
"""整理《商君书》公版全文（商鞅及其后学，战国）。

语料来源：5000言「已校订」公版全文：
  https://shangjunshu.5000yan.com/
缓存：source/html/<slug>.html（.gitignore 忽略）。

产物：source/chapters/ch001.txt … ch026.txt、source/商君书-商鞅_全文.txt、source/manifest.json
说明：26 篇，其中《刑约第十六》《御盗第二十一》原文亡佚，仅存篇目。
版权：先秦作品，公版。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

BASE = "https://shangjunshu.5000yan.com/"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}

CHAPTERS_LIST = [
    ("gengfa", "更法第一"),
    ("kenling", "垦令第二"),
    ("nongzhan", "农战第三"),
    ("quqiang", "去强第四"),
    ("shuomin", "说民第五"),
    ("suandi", "算地第六"),
    ("kaisai", "开塞第七"),
    ("yiyan", "壹言第八"),
    ("cuofa", "错法第九"),
    ("zhanfa", "战法第十"),
    ("liben", "立本第十一"),
    ("bingshou", "兵守第十二"),
    ("jinling", "靳令第十三"),
    ("xiuquan", "修权第十四"),
    ("laimin", "徕民第十五"),
    ("xingyue", "刑约第十六（原文亡）"),
    ("shangxing", "赏刑第十七"),
    ("huace", "画策第十八"),
    ("jingnei", "境内第十九"),
    ("ruomin", "弱民第二十"),
    ("yudao", "御盗第二十一（原文亡）"),
    ("wainei", "外内第二十二"),
    ("junchen", "君臣第二十三"),
    ("jinshi", "禁使第二十四"),
    ("shenfa", "慎法第二十五"),
    ("dingfen", "定分第二十六"),
]


def get(slug):
    cache = HTML / f"{slug}.html"
    if cache.exists():
        return cache.read_text(encoding="utf-8", errors="ignore")
    last = None
    for attempt in range(4):
        try:
            r = requests.get(BASE + slug + ".html", timeout=60, headers=HEADERS)
            r.raise_for_status()
            r.encoding = "utf-8"
            cache.write_text(r.text, encoding="utf-8")
            time.sleep(0.03)
            return r.text
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last


def clean(x):
    x = html.unescape(re.sub(r"<[^>]+>", "", x))
    return re.sub(r"\s+", "", x).strip()


def main():
    manifest = []
    all_parts = []
    for idx, (slug, title) in enumerate(CHAPTERS_LIST, 1):
        raw = get(slug)
        paras = [clean(p) for p in re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', raw, re.S)]
        # 页面含「原文」与「带注原文」两套，去带注版本（含〔数字〕注号）
        paras = [p for p in paras if p and not re.search(r"〔\d+〕", p)]
        if not paras:
            body = "（原文亡佚，仅存篇目）"
        else:
            body = "\n".join(paras)
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(title + "\n" + body + "\n", encoding="utf-8")
        manifest.append({
            "index": idx,
            "title": title,
            "paragraphs": len(paras),
            "chars": len(body),
        })
        all_parts.append(title + "\n" + body)
        print(f"{idx:02d} {title} paras={len(paras)} chars={len(body)}", flush=True)
    full = "\n\n".join(all_parts) + "\n"
    (OUT / "商君书-商鞅_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
