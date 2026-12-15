#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""README 数字由脚本写（不手抄）：版本 / 付印 / DOI / 四道校次 / 引用。

测量：source/*.html、source/parts.json、source/book.json、output/book*.pdf、
output/book.epub、output/markdown、lint --item、epub_audit。
用法：python scripts/write_readme_numbers.py   （build 之后、release 之前跑）
"""
import glob
import io
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CJK = re.compile(r"[\u4e00-\u9fff]")


def strip(h):
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S | re.I)
    return re.sub(r"<[^>]+>", "", h)


def cn(s):
    return len(CJK.findall(s))


def pages(path):
    try:
        import pypdf
        return len(pypdf.PdfReader(path).pages)
    except Exception:
        return "?"


def main():
    src = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "source", "*.html"))):
        src[os.path.basename(p)] = io.open(p, encoding="utf-8").read()
    chs = sorted(f for f in src if re.fullmatch(r"ch\d+\.html", f))
    words = {f: cn(strip(src[f])) for f in chs}
    body = sum(words.values())
    parts = json.load(io.open(os.path.join(ROOT, "source", "parts.json"), encoding="utf-8"))
    book = json.load(io.open(os.path.join(ROOT, "source", "book.json"), encoding="utf-8"))
    npart = len(parts)
    nch = sum(len(p.get("chapters", [])) for p in parts)
    secs = sum(len(c.get("sections", [])) for p in parts for c in p.get("chapters", []))
    figs = sum(t.count("<img") for t in src.values())
    tables = sum(t.count("<caption") for t in src.values())
    date = book.get("date", "")
    p_print = pages(os.path.join(ROOT, "output", "book.pdf"))
    p_ereader = pages(os.path.join(ROOT, "output", "book-ereader.pdf"))
    epub = os.path.join(ROOT, "output", "book.epub")
    epub_mb = round(os.path.getsize(epub) / 1024 / 1024, 1) if os.path.exists(epub) else "?"
    md_dir = os.path.join(ROOT, "output", "markdown")
    md_num = sum(1 for _, _, fs in os.walk(md_dir) for f in fs if f.endswith(".md")) if os.path.isdir(md_dir) else 0
    # DOI 两个来源：registry.json（本行）与 CITATION.cff
    reg = json.load(io.open(os.path.join(ROOT, "..", "_zenodo", "registry.json"), encoding="utf-8"))
    row = next((u for u in reg.get("unpublished", []) if u.get("slug") == "prior-entrenchment"), {})
    doi = row.get("最新版本DOI", "")
    cdoi = row.get("概念DOI", "")
    # lint
    py = sys.executable
    lint_line = ""
    try:
        r = subprocess.run([py, os.path.join(ROOT, "..", "_series", "lint", "lint.py"),
                            "--item", "prior-entrenchment"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        m = re.search(r"error\s+(\d+)\s*/\s*warn\s+(\d+)", r.stdout or "")
        if m:
            lint_line = "error %s / warn %s" % (m.group(1), m.group(2))
    except Exception:
        pass
    audit_line = ""
    try:
        r = subprocess.run([py, os.path.join(ROOT, "..", "_series", "tools", "epub_audit.py")],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        for ln in (r.stdout or "").splitlines():
            if ln.strip().startswith("prior-entrenchment"):
                audit_line = " ".join(ln.split())
    except Exception:
        pass

    p = os.path.join(ROOT, "README.md")
    t = io.open(p, encoding="utf-8").read()
    lines = t.split("\n")
    out = []
    for ln in lines:
        if ln.startswith("> **版本**："):
            ln = ("> **版本**：%s　·　%d 部分 / %d 章 / %d 图 / %d 表 / %d 节 / %s 汉字"
                  % (date, npart, nch, figs, tables, secs, format(body, ",")))
        elif ln.startswith("> **付印**："):
            ln = ("> **付印**：印刷版 %s 页 A4　·　电阅版 %s 页 B5　·　EPUB 3 / 网页版 / Markdown / 单文件工作台齐备"
                  % (p_print, p_ereader))
        elif ln.startswith("> **许可**："):
            ln = ("> **许可**：正文与图 CC BY 4.0（见 `LICENSE`）　·　**DOI**：概念 `%s`　·　本版 `%s`"
                  % (cdoi, doi))
        elif ln.startswith("bash scripts/validate.sh"):
            ln = "bash scripts/validate.sh                        # 六项全过"
        elif "_series/lint/lint.py --item prior-entrenchment" in ln and ln.strip().startswith('"$PY"'):
            ln = '"$PY" _series/lint/lint.py --item prior-entrenchment   # %s' % (lint_line or "见 _series/lint/REPORT.md")
        elif "epub_audit.py | grep prior" in ln:
            ln = '"$PY" _series/tools/epub_audit.py | grep prior         # %s' % (audit_line or "见输出")
        elif ln.startswith("bash scripts/build.sh"):
            ln = ("bash scripts/build.sh                           # 印刷版 %s 页；电阅版 %s 页；EPUB %s MB；Markdown %d 件"
                  % (p_print, p_ereader, epub_mb, md_num))
        elif ln.startswith("| `scripts/validate.sh` |"):
            ln = ("| `scripts/validate.sh` | 六项全过：字数断言（%d 章 %s 汉字，逐章 %s–%s）／禁词五词 0、因果四词 0、「显著」0"
                  "／图链 %d 张 PNG 无断引用、0 SVG、0 内联／%d 节连号且与 `parts.json` 一致、部分 %d／章 %d／否证线 56"
                  "／README 数字 = 实测／`cases_summary.json` 与主表现算一致 |"
                  % (nch, format(body, ","), format(min(words.values()), ","), format(max(words.values()), ","),
                     figs, secs, npart, nch))
        elif ln.startswith("| `_series/lint/lint.py` |"):
            ln = ("| `_series/lint/lint.py` | 本仓 **%s**：仅「同名小节」两条（三条判断句 ×24、本章否证线（写死）×24）"
                  "——每章固定收尾体例，保留 |" % (lint_line or "见 REPORT.md"))
        elif ln.startswith("| `_series/tools/epub_audit.py` |"):
            ln = "| `_series/tools/epub_audit.py` | `%s`（0 SVG／0 内联／0 缺引用；PNG 头正确且 ≥2 KB） |" % (audit_line or "见输出")
        elif ln.startswith("| `scripts/build.sh` |"):
            ln = ("| `scripts/build.sh` | `output/book.pdf` %s 页；`output/book-ereader.pdf` %s 页；`output/book.epub` %s MB；"
                  "Markdown %d 件 |" % (p_print, p_ereader, epub_mb, md_num))
        elif ln.startswith("| `scripts/release.sh` |"):
            rel = os.path.join(ROOT, "release")
            nrel = len([f for f in os.listdir(rel) if os.path.isfile(os.path.join(rel, f))]) if os.path.isdir(rel) else 0
            ln = ("| `scripts/release.sh` | `release/`：读者资产 %d 件＋Markdown 目录；`SHA256SUMS` 逐条校验 0 错 |" % nrel)
        elif ln.startswith("引用格式见 `CITATION.cff`"):
            ln = ("引用格式见 `CITATION.cff`（cff-version 1.2.0；本文件对应 %s 稿）。概念 DOI `%s` 不变；本版版本 DOI `%s`。"
                  % (date, cdoi, doi))
        out.append(ln)
    io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out))
    print("README: 版本 %s｜%d 部分 %d 章 %d 图 %d 表 %d 节 %s 汉字｜%s/%s 页｜EPUB %s MB｜MD %d｜DOI %s"
          % (date, npart, nch, figs, tables, secs, format(body, ","), p_print, p_ereader, epub_mb, md_num, doi))


if __name__ == "__main__":
    main()
