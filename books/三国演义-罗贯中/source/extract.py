import glob
import html
import json
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
HTML_DIR = os.path.join(BASE, "html")
CH_DIR = os.path.join(BASE, "chapters")
os.makedirs(CH_DIR, exist_ok=True)


def clean(fragment):
    fragment = re.sub(r"<br\s*/?>", "\n", fragment, flags=re.I)
    fragment = re.sub(r"<[^>]+>", "", fragment)
    return html.unescape(fragment).strip()


manifest = []
full_parts = []
for fp in sorted(glob.glob(os.path.join(HTML_DIR, "*.html"))):
    sid = int(os.path.basename(fp).split(".")[0])
    chapter = sid - 964
    raw = open(fp, encoding="utf-8", errors="ignore").read()
    art = re.search(r'<article class="reading-content[^"]*"[^>]*>(.*?)</article>', raw, re.S)
    if not art:
        print("NO ARTICLE", sid)
        continue
    title_m = re.search(r'<h1 class="title-expand-text">(.*?)</h1>', raw, re.S)
    desc_m = re.search(r'<div class="article-description">(.*?)</div>', raw, re.S)
    title = clean(title_m.group(1)) if title_m else ""
    desc = clean(desc_m.group(1)) if desc_m else ""
    paras = [clean(p) for p in re.findall(r"<p[^>]*>(.*?)</p>", art.group(1), re.S)]
    paras = [p for p in paras if p]
    body = "\n\n".join(paras)
    doc = title + "\n\n" + (("【白话提要】" + desc + "\n\n") if desc else "") + body + "\n"
    out = os.path.join(CH_DIR, "ch%03d.txt" % chapter)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    full_parts.append(doc)
    manifest.append({
        "chapter": chapter,
        "source_id": sid,
        "title": title,
        "paragraphs": len(paras),
        "chars": len(body),
        "file": os.path.relpath(out, BASE),
    })

with open(os.path.join(BASE, "三国演义_全文.txt"), "w", encoding="utf-8") as f:
    f.write("\n\n".join(full_parts))

manifest.sort(key=lambda x: x["chapter"])
with open(os.path.join(BASE, "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)

print("chapters:", len(manifest))
print("total chars:", sum(m["chars"] for m in manifest))
