import html
import json
import os
import re

ROOT = "/home/ubuntu/hermes/outputs/论持久战-毛泽东/source"
s = open(os.path.join(ROOT, "cand_weiyinfu.html"), encoding="utf-8", errors="ignore").read()
main = re.search(r"<main>(.*?)</main>", s, re.S).group(1)


def clean(fragment):
    fragment = re.sub(r"<br\s*/?>", "\n", fragment, flags=re.I)
    fragment = re.sub(r"<[^>]+>", "", fragment)
    return html.unescape(fragment).replace("\u3000", " ").strip()


parts = re.split(r"<h2[^>]*>(.*?)</h2>", main, flags=re.S)
ch_dir = os.path.join(ROOT, "chapters")
os.makedirs(ch_dir, exist_ok=True)
docs = []
manifest = []
for i in range(1, len(parts), 2):
    title = clean(parts[i])
    body_html = parts[i + 1]
    paras = [clean(p) for p in re.findall(r"<p[^>]*>(.*?)</p>", body_html, re.S)]
    paras = [p for p in paras if p]
    body = "\n\n".join(paras)
    idx = len(docs) + 1
    doc = "第%d节 %s\n\n%s\n" % (idx, title, body)
    with open(os.path.join(ch_dir, "ch%03d.txt" % idx), "w", encoding="utf-8") as f:
        f.write(doc)
    docs.append(doc)
    manifest.append({"chapter": idx, "title": title, "chars": len(body), "file": "chapters/ch%03d.txt" % idx})

with open(os.path.join(ROOT, "论持久战-毛泽东_全文.txt"), "w", encoding="utf-8") as f:
    f.write("\n\n".join(docs))
with open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)
print("sections:", len(manifest), "chars:", sum(m["chars"] for m in manifest))
