#!/usr/bin/env python3
"""从 zhouli.5000yan.com 抓取并整理《周礼》公版全文。

来源：https://zhouli.5000yan.com/ （公版全文，附注释与白话翻译）
产物：source/chapters/ch001.txt … ch006.txt、source/周礼-周公_全文.txt、source/manifest.json
说明：首页按 6 官列出 368 篇；每篇页用 la-item-link 列原文条目；仅提取 para-yuanwen 原文，注释与译文不进入语料。
"""
import html, json, os, re, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = "https://zhouli.5000yan.com/"
UA = {"User-Agent": "Mozilla/5.0"}
REPO = "/home/work/distilled-books/books/周礼-周公/source"
CH = os.path.join(REPO, "chapters")
PAGES = "/tmp/opencode/zl/pages"
os.makedirs(CH, exist_ok=True); os.makedirs(PAGES, exist_ok=True)

def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=45) as r:
                return r.read().decode("utf-8", "ignore")
        except Exception:
            if i == tries - 1: raise
            time.sleep(1.5 * (i + 1))

def strip_tags(s):
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s)

def clean(t):
    t = t.replace("\u00a0", " ")
    t = re.sub(r"\[\d+\]", "", t)
    t = re.sub(r"〔\d+〕", "", t)
    t = re.sub(r"[①-⑳]", "", t)
    t = re.sub(r"^[0-9]+[．.]\s*", "", t)
    t = re.sub(r"[ \t]+", "", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()

def from_para(s):
    cut = s.find('id="note-compare-panel"')
    if cut != -1: s = s[:cut]
    out = []
    for p in re.findall(r'<p class="para-yuanwen"[^>]*>(.*?)</p>', s, re.S):
        t = clean(strip_tags(p))
        if t and t not in out: out.append(t)
    if not out:
        m = re.search(r'【原文】</strong>(?:\s*</div>)?\s*<div[^>]*>\s*&nbsp;\s*</div>\s*<div[^>]*>(.*?)</div>', s, re.S)
        if m:
            t = clean(strip_tags(m.group(1)))
            if t and t not in out: out.append(t)
    return out

def aid_of(url):
    m = re.search(r"/(\d+)\.html$", url)
    if m: return m.group(1)
    return re.sub(r"\W+", "_", url.replace(BASE, "").strip("/")) or "idx"

def dl(url):
    fp = os.path.join(PAGES, aid_of(url) + ".html")
    if not os.path.exists(fp) or os.path.getsize(fp) < 2000:
        open(fp, "w", encoding="utf-8").write(get(url))
    return fp

home = get(BASE)
sections = {}
for idx, sec in enumerate(re.findall(r'<section class="book-section">(.*?)</section>', home, re.S)):
    vt = re.search(r'<h2 class="book-section-title">(.*?)</h2>', sec, re.S)
    title = strip_tags(vt.group(1)).strip() if vt else "周礼续篇"
    subs = []
    for u, t in re.findall(r'<li>\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>\s*</li>', sec, re.S):
        subs.append({"url": u, "title": strip_tags(t).strip()})
    if subs: sections[title] = subs
print("sections:", len(sections), "volumes:", sum(len(s) for s in sections.values()), flush=True)

chapter_urls = {}
for title, subs in sections.items():
    urls = []
    for sub in subs:
        s = open(dl(sub["url"]), encoding="utf-8", errors="ignore").read()
        for u in re.findall(r'<a[^>]*class="la-item-link"[^>]*href="([^"]+)"', s, re.S):
            if re.search(r"/\d+\.html$", u) and u not in urls: urls.append(u)
        if not urls: urls = [sub["url"]]
    chapter_urls[title] = urls
all_urls = [u for urls in chapter_urls.values() for u in urls]
print("articles:", len(all_urls), flush=True)

with ThreadPoolExecutor(max_workers=14) as ex:
    list(ex.map(dl, all_urls))

manifest, full = [], []
for i, (title, urls) in enumerate(chapter_urls.items(), 1):
    parts = []
    for u in urls:
        ts = from_para(open(dl(u), encoding="utf-8", errors="ignore").read())
        if ts: parts.append((aid_of(u), "\n".join(ts)))
    body = "\n\n".join("【%s】\n%s" % (t, x) for t, x in parts)
    doc = "%s\n\n%s\n" % (title, body)
    open(os.path.join(CH, "ch%03d.txt" % i), "w", encoding="utf-8").write(doc)
    manifest.append({"chapter": i, "title": title, "url": BASE, "chars": len(re.sub(r"\s+", "", body)), "file": "chapters/ch%03d.txt" % i})
    full.append(doc)

open(os.path.join(REPO, "周礼-周公_全文.txt"), "w", encoding="utf-8").write("\n\n".join(full))
json.dump(manifest, open(os.path.join(REPO, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("total chars:", sum(m["chars"] for m in manifest), flush=True)
for m in manifest: print(m["chapter"], m["title"], m["chars"])
