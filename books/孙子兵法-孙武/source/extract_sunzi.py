import html
import json
import os
import re

ROOT = "/home/ubuntu/hermes/outputs/孙子兵法-孙武/source"
s = open(os.path.join(ROOT, "index.html"), encoding="utf-8", errors="ignore").read()

pattern = re.compile(
    r'<h2 class="book-section-title">【([^】]+)】</h2>\s*'
    r'<ul class="book-chapters book-chapters--text">\s*<li><a[^>]*>(.*?)</a></li>',
    re.S,
)


def clean(fragment):
    fragment = re.sub(r"<br\s*/?>", "\n", fragment, flags=re.I)
    fragment = re.sub(r"<[^>]+>", "", fragment)
    return html.unescape(fragment).strip()


ch_dir = os.path.join(ROOT, "chapters")
os.makedirs(ch_dir, exist_ok=True)
parts = []
manifest = []
for idx, (title, body_html) in enumerate(pattern.findall(s), 1):
    body = clean(body_html)
    doc = "第%d篇 %s\n\n%s\n" % (idx, title.strip(), body)
    fp = os.path.join(ch_dir, "ch%03d.txt" % idx)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(doc)
    parts.append(doc)
    manifest.append({
        "chapter": idx,
        "title": "第%d篇 %s" % (idx, title.strip()),
        "chars": len(body),
        "file": "chapters/ch%03d.txt" % idx,
    })

with open(os.path.join(ROOT, "孙子兵法-孙武_全文.txt"), "w", encoding="utf-8") as f:
    f.write("\n\n".join(parts))
with open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)
print("chapters:", len(manifest), "chars:", sum(m["chars"] for m in manifest))
