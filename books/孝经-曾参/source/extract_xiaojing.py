#!/usr/bin/env python3
"""从 xiaojing.5000yan.com 抓取并整理《孝经》公版全文。

来源：https://xiaojing.5000yan.com/ （公版全文，附注释与白话翻译）
产物：source/chapters/ch001.txt … ch018.txt、source/孝经-曾参_全文.txt、source/manifest.json
说明：首页 novel-chapter-detail 列出 18 章；仅提取 para-yuanwen 原文，注释与译文不进入语料。
"""
import html, json, os, re, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = "https://xiaojing.5000yan.com/"
UA = {"User-Agent": "Mozilla/5.0"}
REPO = "/home/work/distilled-books/books/孝经-曾参/source"
CH = os.path.join(REPO, "chapters")
PAGES = "/tmp/opencode/xj/pages"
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
    t = re.sub(r"[（(]\d+[）)]", "", t)
    t = re.sub(r"[①-⑳]", "", t)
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
    return re.sub(r"\W+", "_", url.replace(BASE, "").strip("/")) or "idx"

def dl(url):
    fp = os.path.join(PAGES, aid_of(url) + ".html")
    if not os.path.exists(fp) or os.path.getsize(fp) < 2000:
        open(fp, "w", encoding="utf-8").write(get(url))
    return fp

home = get(BASE)
items = []
for u, name in re.findall(r'<a[^>]*class="novel-chapter-detail"[^>]*href="([^"]+)"[^>]*title="([^"]*)"', home, re.S):
    name = html.unescape(name).strip()
    if u not in [x[0] for x in items]: items.append((u, name))
print("chapters:", len(items), flush=True)

with ThreadPoolExecutor(max_workers=8) as ex:
    list(ex.map(dl, [u for u, _ in items]))

manifest, full = [], []
for i, (u, name) in enumerate(items, 1):
    ts = from_para(open(dl(u), encoding="utf-8", errors="ignore").read())
    body = "\n".join(ts)
    doc = "%s\n\n%s\n" % (name, body)
    open(os.path.join(CH, "ch%03d.txt" % i), "w", encoding="utf-8").write(doc)
    manifest.append({"chapter": i, "title": name, "url": u, "chars": len(re.sub(r"\s+", "", body)), "file": "chapters/ch%03d.txt" % i})
    full.append(doc)

open(os.path.join(REPO, "孝经-曾参_全文.txt"), "w", encoding="utf-8").write("\n\n".join(full))
json.dump(manifest, open(os.path.join(REPO, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("total chars:", sum(m["chars"] for m in manifest), flush=True)
for m in manifest: print(m["chapter"], m["title"], m["chars"])
