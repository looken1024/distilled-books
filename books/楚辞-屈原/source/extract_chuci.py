#!/usr/bin/env python3
"""整理《楚辞》公版全文（屈原等；18 篇目 / 45 个原文条目页）。

语料来源：5000言《楚辞》全文翻译及解读（公版）：
  https://chuci.5000yan.com/
说明：从目录页发现篇目分类页，收集各篇的原文条目页（数字 ID），
      抓取 <div class="poem-verse"> 内的原文 <p> 段，跳过白话导读与注释编号。
      条目自带的注释编号 [1][2] 按底原样去除，仅保留正文。
产物：source/chapters/ch001.txt … ch045.txt、source/楚辞-屈原_全文.txt、source/manifest.json
版权：战国时期作品，已进入公版。
"""

import html
import json
import re
import time
import urllib.request
from pathlib import Path

BASE = "https://chuci.5000yan.com/"
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}


def get(url, cache_name):
    cache = HTML / cache_name
    if cache.exists() and cache.stat().st_size > 1000:
        return cache.read_text(encoding="utf-8", errors="ignore")
    last = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            text = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "ignore")
            cache.write_text(text, encoding="utf-8")
            return text
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last


def clean(fragment):
    t = html.unescape(re.sub(r"<[^>]+>", "", fragment))
    t = re.sub(r"\[\d+\]", "", t)
    return re.sub(r"\s+", "", t)


def dedupe(paras):
    n = len(paras)
    if n % 2 == 0 and n >= 2 and paras[: n // 2] == paras[n // 2 :]:
        return paras[: n // 2]
    return paras


def extract(text):
    paras = [clean(p) for p in re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', text, flags=re.S)]
    paras = [p for p in paras if p]
    if paras:
        return dedupe(paras)

    start = text.find('<div class="poem-verse">')
    if start >= 0:
        i, depth, end = start, 0, -1
        while True:
            o, c = text.find("<div", i), text.find("</div>", i)
            if o < 0 and c < 0:
                break
            if o >= 0 and (c < 0 or o < c):
                depth += 1
                i = o + 4
            else:
                depth -= 1
                i = c + 6
                if depth == 0:
                    end = i
                    break
        if end > 0:
            block = text[start:end]
            block = re.sub(r"</?(?:div|p|br)[^>]*>", "\n", block)
            block = html.unescape(block)
            out = []
            for line in block.split("\n"):
                line = re.sub(r"\[\d+\]", "", line)
                line = re.sub(r"\s+", "", line)
                if line:
                    out.append(line)
            if out:
                return dedupe(out)

    m = re.search(r'<article class="reading-content[^>]*>(.*?)</article>', text, flags=re.S)
    if m:
        out = []
        for p in re.findall(r"<p[^>]*>(.*?)</p>", m.group(1), flags=re.S):
            x = clean(p)
            if not x:
                continue
            if x.startswith("翻译"):
                break
            out.append(x)
        if out:
            return dedupe(out)
    return []


def main():
    home = get(BASE, "home.html")
    cats = []
    for h in re.findall(r'href=["\'](https://chuci\.5000yan\.com/[a-z0-9-]+/)["\']', home):
        if h not in cats:
            cats.append(h)
    print("category pages:", len(cats))

    entries = []
    for cat in cats:
        slug = cat.rstrip("/").split("/")[-1]
        page = get(cat, f"cat-{slug}.html")
        ids = sorted(set(re.findall(r'href=["\']https://chuci\.5000yan\.com/(\d+)\.html["\']', page)), key=int)
        for pid in ids:
            entries.append((slug, pid))
    print("article pages:", len(entries))

    manifest = []
    parts = []
    for idx, (slug, pid) in enumerate(entries, start=1):
        text = get(f"{BASE}{pid}.html", f"{pid}.html")
        paras = extract(text)
        body = "\n".join(paras)
        title_match = re.search(r"<title>(.*?)</title>", text, flags=re.S)
        title = re.sub(r"\s+", "", html.unescape(title_match.group(1))) if title_match else ""
        (CHAPTERS / f"ch{idx:03d}.txt").write_text(f"# {title}\n\n{body}\n", encoding="utf-8")
        manifest.append({"index": idx, "section": slug, "page_id": pid, "title": title, "blocks": len(paras), "chars": len(body)})
        parts.append(f"## 第{idx}篇 {title}\n\n{body}")
        print(f"ch{idx:03d} [{slug}] page={pid} blocks={len(paras)} chars={len(body)} {title[:30]}")
    (OUT / "楚辞-屈原_全文.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("total chars:", sum(m["chars"] for m in manifest), "empty:", sum(1 for m in manifest if m["chars"] == 0))


if __name__ == "__main__":
    main()
