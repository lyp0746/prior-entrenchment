#!/usr/bin/env bash
# 组装可发布交付包：release/ 下放主文件 ＋ MANIFEST.txt ＋ SHA256SUMS。
# 先构建（scripts/build.sh），再拷主文件、写清单、算哈希；release/ 只放读者可见内容。
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
[ -f .env.build ] && . ./.env.build
PY="${PYTHON:-python}"
BASE="${BASE:-prior-entrenchment}"

echo "== 构建最新产物 =="
bash scripts/build.sh >/dev/null

REL="$ROOT/release"
rm -rf "$REL"; mkdir -p "$REL"
copy() { if [ -f "$1" ]; then cp "$1" "$2"; echo "  + $(basename "$2")"; fi; }

copy output/book.pdf          "$REL/$BASE-print.pdf"
copy output/book-ereader.pdf  "$REL/$BASE-ereader.pdf"
copy output/book.epub         "$REL/$BASE.epub"
copy output/book.html         "$REL/$BASE.html"
copy output/book-ereader.html "$REL/$BASE-ereader.html"
copy output/markdown/book.md  "$REL/$BASE.md"
# 工作台（单文件）：ASCII 名（GitHub 资产用）与中文名（交付目录用）同源两份
copy assets/$BASE-station.html "$REL/$BASE-station.html"
copy assets/$BASE-station.html "$REL/守墓.html"
copy assets/svg/cover.svg "$REL/$BASE-cover.svg"

if [ -d output/markdown ]; then
  mkdir -p "$REL/$BASE-markdown"; cp -r output/markdown/. "$REL/$BASE-markdown/"
  "$PY" - "release/$BASE-markdown.zip" "output/markdown" <<'PY'
import os, sys, zipfile
out, src = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(src):
        for f in files:
            p = os.path.join(root, f); z.write(p, os.path.relpath(p, src))
PY
  echo "  + $BASE-markdown.zip"
fi

copy README.md         "$REL/README.md"
copy 校对清单.md        "$REL/校对清单.md"
copy 校对清单.md        "$REL/proofreading-checklist.md"   # ASCII 名：GitHub 资产用（与中文名同源）
copy versions/CHANGELOG.md "$REL/CHANGELOG.md"

# 页数：从 PDF 里数（不手抄）
PAGES="$("$PY" - <<'PY'
try:
    import pypdf
    print(len(pypdf.PdfReader("output/book.pdf").pages))
except Exception:
    import re
    try:
        d = open("output/book.pdf", "rb").read()
        c = [int(x) for x in re.findall(rb"/Count\s+(\d+)", d)]
        print(max(c) if c else "?")
    except FileNotFoundError:
        print("?")
PY
)"
PAGES_B5="$("$PY" - <<'PY'
try:
    import pypdf
    print(len(pypdf.PdfReader("output/book-ereader.pdf").pages))
except Exception:
    print("?")
PY
)"

cat > "$REL/MANIFEST.txt" <<EOF
守墓 —— 发布包清单（${BASE}）
========================================
$BASE-print.pdf     印刷版 PDF（页数 $PAGES）
$BASE-ereader.pdf   电子阅读版 PDF（B5，页数 $PAGES_B5）
$BASE.epub          EPUB 3（28 张 PNG＋封面，无 SVG／无内联）
$BASE.html          网页版（单文件，图已 base64 内联）
$BASE.md            合并 Markdown
$BASE-markdown/     分文件 Markdown
$BASE-station.html  单文件工作台（读／图／沙盘／裁决／问；断网可用）
README.md           书的结构、怎么重建、怎么复算
校对清单.md          逐项现值与判据
proofreading-checklist.md  同上（ASCII 名，GitHub 资产用）
CHANGELOG.md        版本流水（versions/CHANGELOG.md 副本）
MANIFEST.txt        本清单
SHA256SUMS          逐文件 SHA256

页面数为构建期实数（上列 print PDF），不手抄。
不含：analysis/ 脚本的一份拷贝（脚本在仓库里）、data/ 原始数据、source/ 源文件、*.py。
数据与脚本入口：analysis/{add_columns.py, cases_summary.py, works_summary.py, make_figures.py}；数据 data/{cases_all.csv, cases_summary.json, works.csv, works_summary.json}。
EOF

# 清单自检：目录里未列出的文件补进 MANIFEST（清单与实物不许不一致）
REL_PY="$REL"
"$PY" - "$REL_PY" <<'PY'
import os, sys
rel = sys.argv[1]
mf = os.path.join(rel, "MANIFEST.txt")
text = open(mf, encoding="utf-8").read()
missing = [f for f in sorted(os.listdir(rel)) if f not in ("MANIFEST.txt", "SHA256SUMS") and f not in text]
if missing:
    with open(mf, "a", encoding="utf-8") as f:
        f.write("\n（自动补充：以下文件亦在本包内）\n")
        for m in missing:
            f.write("%-30s %s\n" % (m, "见文件本身"))
PY

# SHA256SUMS（不含自身）
"$PY" - "$REL_PY" <<'PY'
import hashlib, os, sys
rel = sys.argv[1]
lines = []
for root, _, files in os.walk(rel):
    for f in sorted(files):
        if f == "SHA256SUMS":
            continue
        p = os.path.join(root, f)
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        lines.append("%s  %s" % (h, os.path.relpath(p, rel).replace("\\", "/")))
open(os.path.join(rel, "SHA256SUMS"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
print("SHA256SUMS:", len(lines), "files")
PY

BAD=$(find "$REL" -type f \( -name '*.py' -o -name '*.json' -o -name '*.xlsx' -o -name '*.csv' \) || true)
[ -n "$BAD" ] && { echo "ERROR: 发布包含非发布内容："; echo "$BAD"; exit 1; }
echo "== release/ 已生成 =="; ls -lh "$REL"
