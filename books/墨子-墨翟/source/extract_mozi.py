#!/usr/bin/env python3
"""从 mozi.5000yan.com 抓取并整理《墨子》公版全文。

来源：https://mozi.5000yan.com/ （公版全文，附翻译/注释）
产物：source/chapters/ch001.txt … ch046.txt、source/墨子-墨翟_全文.txt、source/manifest.json

说明：先取目录的 46 篇章节链接，再取每篇下的条目页，仅提取
`p.para-yuanwen`（原文）段落；译文、注释、赏析一律不进入语料。
引用请以本地落盘文本为准。
"""
import html
import json
import os
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = "https://mozi.5000yan.com/"
UA = {"User-Agent": "Mozilla/5.0"}
ROOT = os.path.dirname(__file__)
CH = os.path.join(ROOT, "chapters")
PAGES = os.path.join(ROOT, "pages")
os.makedirs(CH, exist_ok=True)
os.makedirs(PAGES, exist_ok=True)


def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=45) as r:
                return r.read().decode("utf-8", "ignore")
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(1.5 * (i + 1))


def strip_tags(s):
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s)


def clean(t):
    t = t.replace("\u00a0", " ")
    t = re.sub(r"[①-⑳]", "", t)
    t = re.sub(r"[ \t]+", "", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def from_para(s):
    cut = s.find('id="note-compare-panel"')
    if cut != -1:
        s = s[:cut]
    out = []
    for p in re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', s, re.S):
        t = clean(strip_tags(p))
        if t and t not in out:
            out.append(t)
    return out


def from_block(s):
    m = re.search(r'<div class="category-block-text"[^>]*>(.*?)</main>', s, re.S)
    if not m:
        return []
    txt = strip_tags(m.group(1))
    mm = re.search(r"【原文】(.*?)(?:【(?:注释|翻译|赏析|解读|译文)】)", txt, re.S)
    body = clean(mm.group(1) if mm else txt)
    return [body] if body else []


def main():
    home = get(BASE)
    chapters = [
        {"title": strip_tags(t).strip(), "url": u}
        for u, t in re.findall(
            r'<a class="chapter-index-link"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', home, re.S
        )
    ]
    print("chapters:", len(chapters))

    def collect(ch):
        s = get(ch["url"])
        arts = []
        for href, body in re.findall(
            r'<a class="la-item-link"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', s, re.S
        ):
            tm = re.search(r'<div class="la-item-title">(.*?)</div>', body, re.S)
            arts.append({
                "title": strip_tags(tm.group(1)).strip() if tm else "",
                "url": href,
            })
        return arts

    with ThreadPoolExecutor(max_workers=8) as ex:
        for ch, arts in zip(chapters, ex.map(collect, chapters)):
            ch["articles"] = arts
    print("total articles:", sum(len(c["articles"]) for c in chapters))

    def dl(a):
        aid = re.search(r"/(\d+)\.html", a["url"]).group(1)
        fp = os.path.join(PAGES, aid + ".html")
        if not os.path.exists(fp) or os.path.getsize(fp) < 2000:
            open(fp, "w", encoding="utf-8").write(get(a["url"]))
        return aid

    with ThreadPoolExecutor(max_workers=10) as ex:
        list(ex.map(dl, [a for c in chapters for a in c["articles"]]))

    manifest, full = [], []
    for i, ch in enumerate(chapters, 1):
        parts = []
        for a in ch["articles"]:
            aid = re.search(r"/(\d+)\.html", a["url"]).group(1)
            s = open(os.path.join(PAGES, aid + ".html"), encoding="utf-8", errors="ignore").read()
            ts = from_para(s)
            if ts:
                parts.append((a["title"], "\n\n".join(ts)))
        if not parts:
            ts = from_block(get(ch["url"]))
            if ts:
                parts.append((ch["title"], "\n\n".join(ts)))
        body = "\n\n".join("【%s】\n%s" % (t, x) for t, x in parts)
        doc = "%s\n\n%s\n" % (ch["title"], body)
        open(os.path.join(CH, "ch%03d.txt" % i), "w", encoding="utf-8").write(doc)
        manifest.append({
            "chapter": i,
            "title": ch["title"],
            "url": ch["url"],
            "chars": len(re.sub(r"\s+", "", body)),
            "file": "chapters/ch%03d.txt" % i,
        })
        full.append(doc)

    open(os.path.join(ROOT, "墨子-墨翟_全文.txt"), "w", encoding="utf-8").write("\n\n".join(full))
    json.dump(manifest, open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("total chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
