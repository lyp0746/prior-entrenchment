# -*- coding: utf-8 -*-
"""补三栏：A_out / be_years / n_successor（六十行主表 cases_all.csv）。

三栏一律 C 级，且写明：**人工填，可复核，不许当读数用**。

规则（写死，第二个人照这份脚本可复算）：

1. `A_out` —— 外行注意力。
   源：`data/rows_qid.json`（108 人，`pv`）优先，其次 `data/pool_v2.json`（788 行，`pv`）。
   匹配：取 `name` 栏的英文部分（第一个空格之后），去重音、小写、只留 a–z；
   对 `rows_qid.json` 的 `label`／`wiki` 与 `pool_v2.json` 的 `title` 同法归一化后**全名相等**才填。
   取到的值 = `pv`（月均浏览，原始数，四舍五入到整数）。匹配不到写「无」。
   注：手册 §2.1 的 A_out 定义带一个分母（该语种维基当月总浏览），本仓无分母栏，
   故此处记的是**原始月均浏览**，口径差异写进《编码手册》§11 与本栏注。

2. `be_years` —— 开边事件的年份（「边的时点」）。
   只给 `be`≥1 的行填；`be`=0 的行填「—」（不适用）。
   写法：已系定的年份按升序逗号分隔；`be` 个事件里仍有系不定者，末尾加一个「未定」。
   一个也系不定的，只写「未定」。年份取自该行 `note`／`source` 与公开年表（人工填）。

3. `n_successor` —— 后继出发人数（学生／采纳者／后继论文数）。
   能引则引（引处写在括号里），不能引写「未计」。本仓只有少数行有可引数。

重跑：`python analysis/add_columns.py`（幂等；已有值不覆盖，只补空）。
"""
from __future__ import annotations

import csv
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(ROOT, "data", "cases_all.csv")
R108 = os.path.join(ROOT, "data", "rows_qid.json")
POOL = os.path.join(ROOT, "data", "pool_v2.json")

NEW_COLS = ["A_out", "be_years", "n_successor"]


def deacc(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def norm(s):
    s = deacc(s or "")
    s = re.sub(r"\([^)]*\)", "", s)          # 括号注（如 Ivan_Michurin_(biologist)）
    s = s.replace("_", " ")
    return re.sub(r"[^a-z]", "", s.lower())


def en_part(name):
    """姓名栏的英文部分：第一个空格之后；没有空格（华人名）取整个。"""
    return name.split(" ", 1)[1] if " " in name else name


# ---------------------------------------------------------------- 人工栏（C 级）

# be_years：开边事件的年份（按该行 note／source 与公开年表系定）。
# 令牌数 ≤ be；末尾「未定」表示其余事件年份未系定。
BE_YEARS = {
    "桑格": "1953,1975,1977",
    "埃利昂": "1950,1955,1957,1966,1977",
    "马歇尔": "1982,1984",
    "张益唐": "2013",
    "卡里科": "2005",
    "佩雷尔曼": "2002",
    "戴森": "1948,1949,1962,1967",
    "萨根": "1971,1980,1983",
    "费曼": "1948,1953,1961,1969",
    "鲍林": "1932,1939,1951",
    "海森堡": "1925,1927",
    "高斯": "1801,1809,1832",
    "爱因斯坦": "1905,1915,1917",
    "克罗内克": "未定",
    "阿贝尔": "1824,1826",
    "伽罗瓦": "1831",
    "拉马努金": "1913,1916",
    "法拉第": "1821,1831,1833,1845",
    "孟德尔": "1866",
    "陆家羲": "1961,1983",
    "欧拉": "1736,1744,1748,1755,1768,1770",
    "玻尔": "1913,1921,1927,1935",
    "庞加莱": "1884,1890,1895,1904",
    "拉格朗日": "1770,1788,1797",
    "普里戈金": "1967,1977,1996",
    "富勒": "1954,1969,1975",
    "亚历山大": "1977,2002",
    "纳尔逊": "1965",
    "谢尔德雷克": "1981",
    "瓦克斯曼": "1943,未定",
    "米丘林": "未定",
    "陶哲轩": "2004,2006,2007,未定",
    "爱迪生": "1877,1879,1882,1891",
    "牛顿": "1665,1668,1672,1687,1704,未定",
    "束星北": "未定",
    "瓦维洛夫": "1926,未定",
    "塞麦尔维斯": "1847,1861",
    "图灵": "1936,1950,1952",
    "沈括": "1088,未定",
    "祖冲之": "462,469",
    "李时珍": "1578,1596",
    "徐霞客": "1639,未定",
    "徐光启": "1607,1628,1633",
    "李善兰": "1857,1859,1867",
    "侯德榜": "1936,1943",
    "竺可桢": "1936,1973",
    "童第周": "1952,1963",
    "华罗庚": "1938,1958,1965,1972",
    "谈家桢": "1936,1956,1978",
    "冯康": "1965,1978,1984",
    "袁隆平": "1964,1973,1976",
    "汤飞凡": "1955,1956",
    "屠呦呦": "1971,1972",
    "钱学森": "1954,1956,1980",
    "张颖清": "1981",
    "王清任": "1830",
}

# n_successor：后继出发人数。能引则引（括号里写出处与等级），不能引写「未计」。
N_SUCCESSOR = {
    "埃利昂": "学生合写 25 篇（B：维基传记口径，杜克时期）",
    "费曼": "教材采纳 28 版（The Feynman Lectures on Physics，data/textbooks.json；B）",
    "鲍林": "教材采纳 18 版（The Nature of the Chemical Bond，data/textbooks.json；B）",
    "亚历山大": "教材采纳 4 版（A Pattern Language，data/textbooks.json；B）",
    "孟德尔": "1900 年三人独立重发现（de Vries／Correns／Tschermak；B：公开年表）",
    "徐光启": "同书续译 1 人（李善兰 1857 续后九卷，相隔约 250 年；B）",
    "华罗庚": "学生 3 人具名（陈景润、王元、万哲先；B：公开年表）",
}


def main():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
    old_cols = [c for c in rows[0].keys() if c not in NEW_COLS]

    r108 = json.load(open(R108, encoding="utf-8"))
    pool = json.load(open(POOL, encoding="utf-8"))
    m108, mpool = {}, {}
    for x in r108:
        for k in (x.get("label"), (x.get("wiki") or "").replace("_", " ")):
            if k:
                m108.setdefault(norm(k), x)
    for x in pool:
        for k in ((x.get("title") or "").replace("_", " "),):
            if k:
                mpool.setdefault(norm(k), x)

    hit108 = hitpool = miss = 0
    for r in rows:
        cn = r["name"].split(" ")[0]
        key = norm(en_part(r["name"]))

        # 1) A_out（已填不覆盖）
        if not (r.get("A_out") or "").strip():
            a, b = m108.get(key), mpool.get(key)
            if a and a.get("pv") is not None:
                r["A_out"] = str(int(round(float(a["pv"]))))
                hit108 += 1
            elif b and b.get("pv") is not None:
                r["A_out"] = str(int(round(float(b["pv"]))))
                hitpool += 1
            else:
                r["A_out"] = "无"
                miss += 1

        # 2) be_years
        be = int(r["be"]) if str(r["be"]).strip().isdigit() else 0
        if not (r.get("be_years") or "").strip():
            if be == 0:
                r["be_years"] = "—"
            else:
                r["be_years"] = BE_YEARS.get(cn, "未定")

        # 3) n_successor
        if not (r.get("n_successor") or "").strip():
            r["n_successor"] = N_SUCCESSOR.get(cn, "未计")

    cols = old_cols + NEW_COLS
    with open(CSV, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})

    n = len(rows)
    a_fill = sum(1 for r in rows if r["A_out"] not in ("", "无"))
    by_fill = sum(1 for r in rows if r["be_years"] not in ("", "—", "未定"))
    by_und = sum(1 for r in rows if "未定" in r["be_years"])
    ns_fill = sum(1 for r in rows if r["n_successor"] not in ("", "未计"))
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"列数 {len(old_cols)} → {len(cols)}（新增 {','.join(NEW_COLS)}）")
    print(f"A_out      有值 {a_fill}/{n}（rows_qid {hit108}、pool_v2 {hitpool}、无 {miss}）")
    print(f"be_years   有年份 {by_fill}/{n}（含未定 {by_und}；be=0 记「—」）")
    print(f"n_successor 有值 {ns_fill}/{n}（余「未计」）")
    print("等级一律 C：人工填，可复核，不许当读数用。")


if __name__ == "__main__":
    main()
