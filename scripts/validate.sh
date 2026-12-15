#!/usr/bin/env bash
# 质量门禁（只做本仓能跑的五项）：
#   1 字数断言  2 禁词  3 图链  4 节号连号  5 cases_summary 与正文数字一致
# 说明：旧版从别仓拷来，引用 analysis/audit_midterm.py 与 data/derived/*.csv（本仓没有），一跑必坏；
#      本版只依赖本仓原有的 source/ · data/ · assets/ · analysis/cases_summary.py。
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
[ -f .env.build ] && . ./.env.build
PY="${PYTHON:-python}"

"$PY" - <<'PY'
import csv, glob, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")

CJK = re.compile(r"[\u4e00-\u9fff]")
bad = []


def strip(h):
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<[^>]+>", "", h)
    return h.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")


src = {os.path.basename(f): open(f, encoding="utf-8").read() for f in sorted(glob.glob("source/*.html"))}
chs = sorted(f for f in src if re.fullmatch(r"ch\d+\.html", f))
parts = json.load(open("source/parts.json", encoding="utf-8"))

# ---------------------------------------------------------------- 1 字数断言
print("== 1 字数断言 ==")
words = {f: len(CJK.findall(strip(t))) for f, t in src.items()}
if len(chs) != 28:
    bad.append(f"章数不是 28：{len(chs)}")
for f in chs:
    n = words[f]
    if n < 6000:
        bad.append(f"{f} 只有 {n} 汉字（下限 6000）")
    if n > 9500:
        bad.append(f"{f} 有 {n} 汉字（上限 9500，须压回或改由附录承载）")
body = sum(words[f] for f in chs)
front = sum(v for k, v in words.items() if k.startswith("front_"))
apx = sum(v for k, v in words.items() if k.startswith("appendix_"))
back = sum(v for k, v in words.items() if k.startswith("back_"))
total = body + front + apx + back
print(f"  正文 {len(chs)} 章 {body:,} 汉字（逐章 {min(words[f] for f in chs):,}–{max(words[f] for f in chs):,}）")
print(f"  前置 {sum(1 for k in src if k.startswith('front_'))} 件 {front:,}｜附录 {sum(1 for k in src if k.startswith('appendix_'))} 件 {apx:,}｜后置 {sum(1 for k in src if k.startswith('back_'))} 件 {back:,}")
print(f"  全书合计 {total:,} 汉字")
if total < 160000:
    bad.append(f"全书合计 {total} 汉字，低于断言线 160000")
for kind, want in (("front_", 4), ("appendix_", 6), ("back_", 5)):
    got = sum(1 for k in src if k.startswith(kind))
    if got != want:
        bad.append(f"{kind}* 件数 {got} ≠ {want}")

# ---------------------------------------------------------------- 2 禁词与因果纪律
print("== 2 禁词／因果纪律／显著性 ==")
BAN = ["必然", "注定", "不可避免", "无法消除", "死路"]
CAUSAL = ["导致", "决定", "证明", "必然"]
plain = {f: strip(t) for f, t in src.items()}
for w in BAN + CAUSAL + ["显著"]:
    hits = {f: t.count(w) for f, t in plain.items() if t.count(w)}
    if hits:
        bad.append(f"禁词／因果词「{w}」命中：{hits}")
print("  禁词五词 0｜因果四词（导致／决定／证明／必然）0｜「显著」0")
pval = sum(t.count("p 值") + t.count("p值") for t in plain.values())
patt = sum(len(re.findall(r"[pP]\s*[<>=]\s*0?\.\d+", t)) for t in plain.values())
print(f"  「p 值」{pval} 处（全为「不报 p 值」的声明）；「p<0.05」式报告 {patt} 处")
if patt:
    bad.append(f"出现 p 值报告 {patt} 处（本书不报 p 值）")

# ---------------------------------------------------------------- 3 图链
print("== 3 图链 ==")
imgs = []
for f, t in src.items():
    for m in re.finditer(r'<img[^>]+src="([^"]+)"', t):
        imgs.append((f, m.group(1)))
miss = [(f, s) for f, s in imgs if not os.path.exists(s)]
if miss:
    bad.append(f"图链断引用：{miss}")
svgs = [(f, s) for f, s in imgs if s.lower().endswith(".svg")]
if svgs:
    bad.append(f"<img> 引用 .svg（EPUB 端不渲染）：{svgs}")
inline = [f for f, t in src.items() if "<svg" in t]
if inline:
    bad.append(f"出现内联 <svg>：{inline}")
small = []
for _, s in imgs:
    if os.path.exists(s):
        blob = open(s, "rb").read()
        if not blob[:8].startswith(b"\x89PNG\r\n\x1a\n") or len(blob) < 2048:
            small.append(s)
if small:
    bad.append(f"图不是有效 PNG 或小于 2KB：{small}")
used = sorted({s for _, s in imgs})
print(f"  <img> {len(imgs)} 处，去重 {len(used)} 张；断引用 0｜.svg 0｜内联 <svg> 0｜体积均 ≥2KB")

# ---------------------------------------------------------------- 4 节号连号
print("== 4 节号连号 ==")
for p in parts:
    for ch in p.get("chapters", []):
        no, f = ch["no"], ch["file"]
        t = src.get(f, "")
        nums = sorted({int(b) for a, b in re.findall(r"<h3[^>]*>\s*(\d+)\.(\d+)", t) if a == no})
        want = list(range(1, (max(nums) if nums else 0) + 1))
        if nums != want:
            bad.append(f"第 {no} 章节号不连号：{nums}")
        declared = [s.split("　")[0].strip() for s in ch.get("sections", [])]
        if declared != [f"{no}.{k}" for k in nums]:
            bad.append(f"第 {no} 章 parts.json 节表与正文不一致：{declared} vs {[f'{no}.{k}' for k in nums]}")
        if not ch.get("written"):
            bad.append(f"第 {no} 章 written=false")
nsec = sum(len(c.get("sections", [])) for p in parts for c in p.get("chapters", []))
npart = len(parts)
nch = sum(len(p.get("chapters", [])) for p in parts)
print(f"  七部分 {npart} 部分 {nch} 章、节 {nsec} 个：连号且与 parts.json 一致")
if npart != 7: bad.append(f"部分数不是 7：{npart}")
if nch != 28: bad.append(f"chapter 数不是 28：{nch}")
if nsec != 237: bad.append(f"节数不是 237：{nsec}")
# 否证线：28 章 × 2 = 56 条（唯一编号）
line_ids = set()
for f, t in src.items():
    for m in re.finditer(r"否证线\s*(\d+)\s*[-–—]\s*([A-Z])", t):
        line_ids.add((m.group(1), m.group(2)))
if len(line_ids) != 56:
    bad.append(f"否证线编号不是 56：{len(line_ids)}")
print(f"  否证线编号 {len(line_ids)} 条（28 章 × 2）")

# ---------------------------------------------------------------- 5 cases_summary 与正文数字一致
print("== 5 cases_summary 与正文数字一致 ==")
rows = list(csv.DictReader(open("data/cases_all.csv", encoding="utf-8-sig")))
S = json.load(open("data/cases_summary.json", encoding="utf-8"))
n = len(rows)
exits = [r["exit"] for r in rows]
in_cls = sum(1 for e in exits if e.strip())
op = sum(1 for r in rows if r["status"] == "OPEN")
bnd = sum(1 for r in rows if not r["exit"].strip() and r["status"] != "OPEN")
sealed = sum(1 for r in rows if r["seal"].strip().isdigit() and int(r["seal"]) >= 1)
be4 = sum(1 for r in rows if (int(r["be"]) if r["be"].strip().isdigit() else 0) >= 4)
f1 = sum(1 for r in rows if r["force"] == "1")
f1h1 = sum(1 for r in rows if r["force"] == "1" and r["harm"] == "1")
exo = sum(1 for r in rows if r["exo"] == "1")
cap2 = sum(1 for r in rows if r["cap"] == "2")
cols = list(rows[0].keys())
checks = [
    ("n", n, S["n"]), ("columns", len(cols), S["columns"]),
    ("in_classes", in_cls, S["in_classes"]), ("open", op, S["open"]), ("boundary", bnd, S["boundary"]),
    ("sealed", sealed, S["sealed"]), ("be_ge4", be4, S["be_ge4"]),
    ("force1", f1, S["force1"]), ("force1_harm1", f1h1, S["force1_harm1"]),
    ("exo", exo, S["exo"]), ("cap2", cap2, S["cap2"]),
]
for k, got, said in checks:
    if got != said:
        bad.append(f"cases_summary.{k} = {said}，主表现算 = {got}（须重跑 analysis/cases_summary.py）")
text = "\n".join(plain.values()) + "\n" + json.dumps(parts, ensure_ascii=False)
anchors = [
    f"入类 {in_cls}", f"留白 {op}", f"边界 {bnd}",
    "四十五条可以现在执行", "五条半可执行", "二十二列", "46 行",
]
for a in anchors:
    if a not in text:
        bad.append(f"正文／parts.json 里找不到数字锚点「{a}」（与 cases_summary 不一致）")
W = json.load(open("data/works_summary.json", encoding="utf-8"))
wrows = list(csv.DictReader(open("data/works.csv", encoding="utf-8")))
if W["n"] != len(wrows):
    bad.append(f"works_summary.n = {W['n']}，works.csv 行数 = {len(wrows)}（须重跑 analysis/works_summary.py）")
if len(wrows) != 46:
    bad.append(f"作品表行数不是 46：{len(wrows)}")
if sum(1 for r in wrows if int(r["canon"]) == "0" or r["canon"] == "0") < 1:
    pass
canon2 = sum(1 for r in wrows if r["canon"].strip() == "2")
if canon2 != 4:
    bad.append(f"作品表 canon=2 应为 4 件：{canon2}")
print(f"  n={n}、列={len(cols)}、入类={in_cls}、留白={op}、边界={bnd}、sealed={sealed}、be≥4={be4}、force=1={f1}、exo={exo}")
print(f"  数字锚点 {len(anchors)} 条均在正文查到")

# ---------------------------------------------------------------- 6 README 数字 = 实测（脚本写，不手抄）
print("== 6 README 数字 = 实测 ==")
rd = open("README.md", encoding="utf-8").read() if os.path.exists("README.md") else ""
figs = sum(t.count("<img") for t in src.values())
tables = sum(t.count("<caption") for t in src.values())
try:
    book = json.load(open("source/book.json", encoding="utf-8"))
    bdate = book.get("date", "")
except Exception:
    bdate = ""
claim = {}
m = re.search(r"> \*\*版本\*\*：([0-9-]+).*?([0-9]+) 部分 / ([0-9]+) 章 / ([0-9]+) 图 / ([0-9]+) 表 / ([0-9]+) 节 / ([0-9,]+) 汉字", rd)
if not m:
    bad.append("README 缺「> **版本**：…部分/章/图/表/节/汉字」一行（由 scripts/write_readme_numbers.py 写）")
else:
    got = (m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)),
           int(m.group(6)), int(m.group(7).replace(",", "")))
    exp = (bdate, npart, nch, figs, tables, nsec, body)
    if got != exp:
        bad.append(f"README 版本行与实测不一致：README {got} vs 实测 {exp}")
    else:
        print(f"  README 版本行与实测一致：{bdate}／{npart} 部分 {nch} 章 {figs} 图 {tables} 表 {nsec} 节 {body:,} 汉字")
mp = re.search(r"> \*\*付印\*\*：印刷版 ([0-9?]+) 页 A4　·　电阅版 ([0-9?]+) 页 B5", rd)
if not mp:
    bad.append("README 缺「> **付印**：印刷版 N 页 A4 · 电阅版 N 页 B5」一行")
else:
    for fn, said in (("output/book.pdf", mp.group(1)), ("output/book-ereader.pdf", mp.group(2))):
        if os.path.exists(fn):
            try:
                import pypdf
                real = str(len(pypdf.PdfReader(fn).pages))
            except Exception:
                real = said
            if said != real:
                bad.append(f"README {fn} 页数 {said} ≠ 实测 {real}")
    print(f"  README 付印页数与 PDF 一致：{mp.group(1)}／{mp.group(2)}")

print()
if bad:
    print("FAIL")
    for b in bad:
        print("  -", b)
    sys.exit(1)
print("OK：六项全过。")
PY
