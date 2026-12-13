#!/usr/bin/env python3
"""整理《摄影小史》（Little History of Photography, 1931）公开英译本全文。

清单题名《论摄影》；本库以本雅明《摄影小史》为全文语料。
语料来源：Monoskop 公开 PDF（Edmund Jephcott & Kingsley Shorter 英译，收于
Selected Writings, Vol. 2）：
  https://monoskop.org/images/0/0e/Benjamin%5FWalter%5F1931%5F1999%5FLittle%5FHistory%5Fof%5FPhotography.pdf
缓存：source/html/lh.pdf（.gitignore 忽略）。

产物：source/chapters/ch001.txt、source/摄影小史-本雅明_全文.txt、source/manifest.json
说明：PDF 为扫描整理版，含页码、图注与断字；本脚本去页码、并断字，按行合并为连续文本。
引文核验按去空白子串比对。段落结构为近似还原。

版权提示：本雅明 1940 年去世，德文原著已进入公版；所用英译本为公开学术译本，
本库仅作本地个人学习与短引文锚点，不对外分发全文。
"""

import json
import re
import time
from pathlib import Path

import requests
from pypdf import PdfReader

URL = (
    "https://monoskop.org/images/0/0e/"
    "Benjamin%5FWalter%5F1931%5F1999%5FLittle%5FHistory%5Fof%5FPhotography.pdf"
)
OUT = Path(__file__).resolve().parent
CHAPTERS = OUT / "chapters"
HTML = OUT / "html"
CHAPTERS.mkdir(parents=True, exist_ok=True)
HTML.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; distillation/1.0)"}


def get_pdf():
    cache = HTML / "lh.pdf"
    if cache.exists():
        return cache
    last = None
    for attempt in range(4):
        try:
            r = requests.get(URL, timeout=90, headers=HEADERS)
            r.raise_for_status()
            cache.write_bytes(r.content)
            time.sleep(0.05)
            return cache
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise last


def extract_text(pdf_path):
    reader = PdfReader(str(pdf_path))
    return "\n".join((p.extract_text() or "") for p in reader.pages)


def clean(raw):
    # 去页眉（含行内页码）
    t = re.sub(r"Little History of Photography\s*·\s*\d+(?:\s+\d+)?", "", raw)
    # 去软连字符与跨行断字
    t = t.replace("\xad", "")
    t = re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", t)
    # 合并为连续文本
    lines = [l.strip() for l in t.splitlines() if l.strip()]
    flat = " ".join(lines)
    flat = re.sub(r"\s+", " ", flat).strip()
    # 去脚注数字（字母或标点后紧跟的数字）
    flat = re.sub(r"(?<=[a-zA-Z])\d+(?=\s)", "", flat)
    flat = re.sub(r"(?<=[.!?\"”])\d+(?=\s)", "", flat)
    # 清理少量 OCR 噪声
    flat = flat.replace("-\\Xl hat is aura", "What is aura")
    return flat


def main():
    raw = extract_text(get_pdf())
    text = clean(raw)
    (CHAPTERS / "ch001.txt").write_text("摄影小史 Little History of Photography\n" + text + "\n", encoding="utf-8")
    (OUT / "摄影小史-本雅明_全文.txt").write_text(
        "摄影小史 Little History of Photography\n" + text + "\n", encoding="utf-8"
    )
    manifest = [{
        "index": 1,
        "title": "摄影小史 Little History of Photography",
        "year": 1931,
        "paragraphs": 1,
        "chars": len(text),
        "words": len(text.split()),
    }]
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("chars", len(text), "words", len(text.split()))


if __name__ == "__main__":
    main()
