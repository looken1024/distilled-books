#!/usr/bin/env python3
"""从 chuanxilu.5000yan.com 抓取并整理《传习录》公版校订全文。

来源：https://chuanxilu.5000yan.com/ （标注“已校订”的公版全文）
产物：source/chapters/ch001.txt … ch023.txt、source/传习录-王阳明_全文.txt、source/manifest.json

说明：本脚本保留作为来源可追溯记录。抓取时先取三卷目录，再取各篇文章页，
仅提取 `p.para-yuanwen`（原文）段落；单篇页（徐爱跋、钱德洪序等）提取
`div.category-block-text` 中【原文】与下一节标题之间的文字。译文、注释、
赏析一律不进入语料。引用请以本地落盘文本为准。
"""
import html
import json
import os
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = "https://chuanxilu.5000yan.com/"
UA = {"User-Agent": "Mozilla/5.0"}
ROOT = os.path.join(os.path.dirname(__file__), "chapters")
os.makedirs(ROOT, exist_ok=True)


def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=40) as r:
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
    paras = re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', s, re.S)
    out = []
    for p in paras:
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
    body = mm.group(1) if mm else txt
    body = clean(body)
    return [body] if body else []


def main():
    home = get(BASE)
    sections = []
    for sec in re.findall(r'<section class="book-section">(.*?)</section>', home, re.S):
        vt = re.search(r'<h2 class="book-section-title">(.*?)</h2>', sec, re.S)
        if not vt:
            continue
        vol = strip_tags(vt.group(1)).strip()
        chs = re.findall(r'<li><a[^>]*href="([^"]+)"[^>]*>(.*?)</a></li>', sec, re.S)
        for u, t in chs:
            sections.append({"volume": vol, "title": strip_tags(t).strip(), "url": u})

    chapters = []
    for ch in sections:
        page = get(ch["url"])
        links = re.findall(r'<a class="la-item-link"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', page, re.S)
        arts = []
        if links:
            for href, body in links:
                tm = re.search(r'<div class="la-item-title">(.*?)</div>', body, re.S)
                title = strip_tags(tm.group(1)).strip() if tm else ""
                art = get(href)
                ts = from_para(art)
                if ts:
                    arts.append((title, "\n\n".join(ts)))
        else:
            ts = from_block(page)
            if ts:
                arts.append((ch["title"], "\n\n".join(ts)))
        chapters.append({"volume": ch["volume"], "title": ch["title"], "url": ch["url"], "arts": arts})

    manifest, full = [], []
    for i, c in enumerate(chapters, 1):
        body = "\n\n".join("【%s】\n%s" % (t, x) for t, x in c["arts"])
        doc = "%s·%s\n\n%s\n" % (c["volume"], c["title"], body)
        fp = os.path.join(ROOT, "ch%03d.txt" % i)
        open(fp, "w", encoding="utf-8").write(doc)
        manifest.append({
            "chapter": i,
            "title": "%s·%s" % (c["volume"], c["title"]),
            "url": c["url"],
            "chars": len(re.sub(r"\s+", "", body)),
            "file": "chapters/ch%03d.txt" % i,
        })
        full.append(doc)

    base = os.path.dirname(__file__)
    open(os.path.join(base, "传习录-王阳明_全文.txt"), "w", encoding="utf-8").write("\n\n".join(full))
    json.dump(manifest, open(os.path.join(base, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("chapters:", len(manifest), "chars:", sum(m["chars"] for m in manifest))


if __name__ == "__main__":
    main()
