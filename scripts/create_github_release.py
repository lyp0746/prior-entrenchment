# -*- coding: utf-8 -*-
"""守墓 v2（tag 2026-12-16）GitHub release：单一 release，12 件 ASCII 资产。"""
import os, subprocess, sys
import requests

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GIT = os.environ.get("GIT_BIN", r"D:\Git\cmd\git.exe")
REPO = "lyp0746/prior-entrenchment"
BOOK = "守墓"
DATE = "2026-12-16"
ASSETS = [
    ("release/prior-entrenchment-print.pdf", "prior-entrenchment-print.pdf"),
    ("release/prior-entrenchment-ereader.pdf", "prior-entrenchment-ereader.pdf"),
    ("release/prior-entrenchment.epub", "prior-entrenchment.epub"),
    ("release/prior-entrenchment.html", "prior-entrenchment.html"),
    ("release/prior-entrenchment-ereader.html", "prior-entrenchment-ereader.html"),
    ("release/prior-entrenchment.md", "prior-entrenchment.md"),
    ("release/prior-entrenchment-markdown.zip", "prior-entrenchment-markdown.zip"),
    ("release/prior-entrenchment-station.html", "prior-entrenchment-station.html"),
    ("release/prior-entrenchment-cover.svg", "prior-entrenchment-cover.svg"),
    ("release/README.md", "README.md"),
    ("release/proofreading-checklist.md", "proofreading-checklist.md"),
    ("release/CHANGELOG.md", "CHANGELOG.md"),
]

def get_token():
    out = subprocess.run([GIT, "credential", "fill"],
                         input="protocol=https\nhost=github.com\n\n",
                         capture_output=True, text=True,
                         env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    for line in out.stdout.splitlines():
        if line.startswith("password="):
            return line[len("password="):].strip()
    raise SystemExit("no token from git credential helper")

def api(tok, method, url, extra_headers=None, **kw):
    headers = {"Authorization": f"token {tok}",
               "Accept": "application/vnd.github+json",
               "User-Agent": "book-release"}
    if extra_headers:
        headers.update(extra_headers)
    return requests.request(method, url, headers=headers, timeout=900, **kw)

def main():
    tag = DATE
    base = f"https://api.github.com/repos/{REPO}"
    body = ("《守墓》v2 发布包（2026-12-16）。新增第七部 ch25–ch28；七部分 28 章；否证线 56 条；"
            "印刷版 433 页。v1 的 tag 2026-12-14 与其 release 保留不动。\n\n"
            "概念 DOI：10.5281/zenodo.25203644（不变）；版本 DOI 见 Zenodo 记录页。")
    tok = get_token()
    r = api(tok, "GET", f"{base}/releases/tags/{tag}")
    if r.status_code == 200:
        rel = r.json(); print("[reuse]", tag, rel["id"])
    else:
        rr = api(tok, "POST", f"{base}/releases", json={
            "tag_name": tag, "name": f"{BOOK} · {DATE}", "body": body,
            "draft": False, "prerelease": False})
        if rr.status_code not in (200, 201):
            raise SystemExit(f"create failed {rr.status_code} {rr.text[:300]}")
        rel = rr.json(); print("[new]", tag, rel["id"])
    have = {a["name"] for a in rel.get("assets", [])}
    for src, dst in ASSETS:
        p = os.path.join(HERE, src)
        if not os.path.exists(p):
            print("  [skip]", src); continue
        if dst in have:
            print("  [have]", dst); continue
        with open(p, "rb") as fh:
            up = api(tok, "POST",
                     f"https://uploads.github.com/repos/{REPO}/releases/{rel['id']}/assets",
                     params={"name": dst}, data=fh,
                     extra_headers={"Content-Type": "application/octet-stream"})
        print("  ", "ok" if up.status_code in (200, 201) else "FAIL", dst,
              "" if up.status_code in (200, 201) else f"{up.status_code} {up.text[:160]}")
    r2 = api(tok, "GET", f"{base}/releases/tags/{tag}")
    assets = r2.json().get("assets", [])
    print("assets:", len(assets))
    for a in assets:
        print("   -", a["name"], a["size"])

if __name__ == "__main__":
    main()
