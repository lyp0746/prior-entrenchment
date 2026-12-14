#!/usr/bin/env bash
# 一键构建：印刷版 PDF → 电子阅读版 PDF → EPUB 3 → Markdown
# 引擎在 ../_series/tools/bookkit；各仓脚本只是三行薄壳（改版式改 bookkit，不改这里）。
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
[ -f .env.build ] && . ./.env.build
PY="${PYTHON:-python}"

echo "== 1/4 印刷版（正式书稿版式）=="
"$PY" build_book.py --pdf

echo "== 2/4 电子阅读版 =="
"$PY" build_book.py --ereader --pdf

echo "== 3/4 EPUB 3 =="
"$PY" build_epub.py

echo "== 4/4 Markdown =="
"$PY" build_markdown.py

echo
echo "完成。产物："
ls -lh output/*.pdf output/*.epub output/*.html output/markdown/book.md 2>/dev/null || true
