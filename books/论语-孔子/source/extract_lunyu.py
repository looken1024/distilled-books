#!/usr/bin/env python3
"""从 lunyu.5000yan.com 抓取并整理《论语》公版全文。

来源：https://lunyu.5000yan.com/ （公版全文，附翻译解读）
产物：source/chapters/ch001.txt … ch020.txt、source/论语-孔子_全文.txt、source/manifest.json
说明：仅提取 `p.para-yuanwen`（原文）段落，译文与解读不进入语料；去掉章号前缀。
"""
import html, json, os, re, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = "https://lunyu.5000yan.com/"
UA = {"User-Agent": "Mozilla/5.0"}
REPO = "/home/work/distilled-books/books/论语-孔子/source"
CH = os.path.join(REPO, "chapters")
PAGES = "/tmp/opencode/ly/pages"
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
        t = re.sub(r"^\d+\.\d+\s*", "", t)
        if t and t not in out: out.append(t)
    return out

home = get(BASE)
sections = {}
for sec in re.findall(r'<section class="book-section">(.*?)</section>', home, re.S):
    vt = re.search(r'<h2 class="book-section-title">(.*?)</h2>', sec, re.S)
    title = strip_tags(vt.group(1)).strip() if vt else "论语"
    arts = []
    for u, t in re.findall(r'<li><a[^>]*href="([^"]+)"[^>]*>(.*?)</a></li>', sec, re.S):
        arts.append({"url": u, "title": strip_tags(t).strip()})
    if arts: sections[title] = arts
print("sections:", len(sections), "articles:", sum(len(a) for a in sections.values()))

def dl(a):
    aid = re.search(r'/([\d-]+)\.html', a["url"]).group(1)
    fp = os.path.join(PAGES, aid + ".html")
    if not os.path.exists(fp) or os.path.getsize(fp) < 2000:
        open(fp, "w", encoding="utf-8").write(get(a["url"]))
    return aid

allarts = [a for arts in sections.values() for a in arts]
with ThreadPoolExecutor(max_workers=10) as ex:
    list(ex.map(dl, allarts))

manifest, full = [], []
for i, (title, arts) in enumerate(sections.items(), 1):
    parts = []
    for a in arts:
        aid = re.search(r'/([\d-]+)\.html', a["url"]).group(1)
        s = open(os.path.join(PAGES, aid + ".html"), encoding="utf-8", errors="ignore").read()
        ts = from_para(s)
        if ts: parts.append((aid, "\n".join(ts)))
    body = "\n\n".join("【%s】\n%s" % (t, x) for t, x in parts)
    doc = "%s\n\n%s\n" % (title, body)
    open(os.path.join(CH, "ch%03d.txt" % i), "w", encoding="utf-8").write(doc)
    manifest.append({"chapter": i, "title": title, "url": BASE, "chars": len(re.sub(r"\s+", "", body)), "file": "chapters/ch%03d.txt" % i})
    full.append(doc)

open(os.path.join(REPO, "论语-孔子_全文.txt"), "w", encoding="utf-8").write("\n\n".join(full))
json.dump(manifest, open(os.path.join(REPO, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("total chars:", sum(m["chars"] for m in manifest))
for m in manifest: print(m["chapter"], m["title"], m["chars"])
