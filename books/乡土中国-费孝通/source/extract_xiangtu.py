#!/usr/bin/env python3
"""抓取并整理《乡土中国》正文（费孝通，1947）。

语料来源：
1. 财新博客谭娟转载页（含 1984 年重刊序言 + 14 篇正文）：
   https://tanjuan.blog.caixin.com/archives/42716
   页面缓存：source/html/caixin.html（.gitignore 忽略，不入库）
2. 后记（1948，上海观察社版）：source/houji_doosho.txt（doosho 精校文本）

产物：source/chapters/ch001.txt … ch016.txt、source/乡土中国-费孝通_全文.txt、source/manifest.json
说明：仅取正文段，去掉网页导航、推荐阅读、版权声明；按“章标题 + 正文”落盘，按段落去重。

注意：《乡土中国》为 1947 年作品，作者 2005 年去世，尚未进入公版；
本库仅作本地个人学习与短引文锚点，不对外分发全文。
"""

import html
import json
import re
import time
from pathlib import Path

import requests

OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML = OUT / "html"
HTML.mkdir(parents=True, exist_ok=True)
CAIXIN_URL = "https://tanjuan.blog.caixin.com/archives/42716"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}


def get_caixin():
    cache = HTML / "caixin.html"
    if cache.exists():
        return cache.read_text(encoding="utf-8", errors="ignore")
    last = None
    for attempt in range(4):
        try:
            r = requests.get(CAIXIN_URL, timeout=60, headers=HEADERS)
            r.raise_for_status()
            r.encoding = "utf-8"
            cache.write_text(r.text, encoding="utf-8")
            time.sleep(0.03)
            return r.text
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last



def clean_lines(raw_html):
    s = re.sub(r"<script.*?</script>", "", raw_html, flags=re.S)
    s = re.sub(r"<style.*?</style>", "", s, flags=re.S)
    s = html.unescape(re.sub(r"<[^>]+>", "\n", s))
    s = re.sub(r"[ \t\r]+", "", s)
    return [l.strip() for l in s.split("\n") if l.strip()]


def load_caixin():
    return clean_lines(get_caixin())


def main():
    lines = load_caixin()

    # 重刊序言：从“旧著《乡土中国》重刊序言”到“以下为《乡土中国》全文”
    p_start = lines.index("旧著《乡土中国》重刊序言")
    p_end = lines.index("以下为《乡土中国》全文")
    preface = [x for x in lines[p_start + 1:p_end] if not x.startswith("[subtitle")]
    preface_text = "\n".join(preface)

    # 14 篇正文：定位“N：标题”标题行
    heads = []
    for i, l in enumerate(lines):
        m = re.match(r"^(\d{1,2})：(.+)$", l)
        if m:
            heads.append((i, int(m.group(1)), m.group(2)))
    body_end = next(i for i, l in enumerate(lines) if l == "话题：")

    chapters = []
    for k, (i, n, name) in enumerate(heads):
        j = heads[k + 1][0] if k + 1 < len(heads) else body_end
        body = [x for x in lines[i + 1:j] if not x.startswith("[subtitle")]
        chapters.append({"n": n, "title": name, "paras": body, "chars": len("".join(body))})

    # 后记
    houji_lines = load_houji()
    houji_title = "后记"
    houji_body = houji_lines[1:]
    houji_chars = len("".join(houji_body))

    manifest = []
    idx = 0

    # ch001 重刊序言
    idx += 1
    write_chapter(idx, "重刊序言", preface_text.split("\n"))
    manifest.append({
        "index": idx, "title": "重刊序言", "year": 1984,
        "source": "caixin", "paragraphs": len(preface),
        "chars": len(preface_text.replace("\n", "")),
    })

    for c in chapters:
        idx += 1
        write_chapter(idx, c["title"], c["paras"])
        manifest.append({
            "index": idx, "title": c["title"], "year": 1947,
            "source": "caixin", "paragraphs": len(c["paras"]), "chars": c["chars"],
        })

    idx += 1
    write_chapter(idx, houji_title, houji_body)
    manifest.append({
        "index": idx, "title": houji_title, "year": 1948,
        "source": "doosho", "paragraphs": len(houji_body), "chars": houji_chars,
    })

    full_parts = []
    for m in manifest:
        t = (CHAPTERS / f"ch{m['index']:03d}.txt").read_text(encoding="utf-8").strip()
        full_parts.append(t)
    full = "\n\n".join(full_parts) + "\n"
    (OUT / "乡土中国-费孝通_全文.txt").write_text(full, encoding="utf-8")
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    total = sum(m["chars"] for m in manifest)
    print("chapters:", len(manifest))
    for m in manifest:
        print(f"{m['index']:02d} {m['title']} paras={m['paragraphs']} chars={m['chars']}")
    print("total chars:", total)


def load_houji():
    lines = (OUT / "houji_doosho.txt").read_text(encoding="utf-8").splitlines()
    return [l.strip() for l in lines if l.strip()]


def write_chapter(idx, title, paras):
    text = title + "\n" + "\n".join(paras) + "\n"
    (CHAPTERS / f"ch{idx:03d}.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
