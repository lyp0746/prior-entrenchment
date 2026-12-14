# -*- coding: utf-8 -*-
"""一次算出四十一例（并表后为全表）的全部计数 → data/cases_summary.json。

规则：只读 data/cases_all.csv（并表后的主表，含 华人行）；
     华人 = 姓名字段含中文名的行（本书口径：具名档案行中有中文姓名者）。
"""
import csv
import json
import os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "data", "cases_all.csv")
OUT = os.path.join(ROOT, "data", "cases_summary.json")

# 华人名单（姓名字段的中文名部分）；口径写死：只算入表的具名档案行。
CN_NAMES = ("沈括", "祖冲之", "李时珍", "徐霞客", "徐光启", "李善兰", "侯德榜", "竺可桢",
            "童第周", "华罗庚", "谈家桢", "冯康", "袁隆平", "汤飞凡", "屠呦呦", "钱学森",
            "杨光先", "张颖清", "王清任", "束星北", "陆家羲", "张益唐", "陶哲轩")


def is_cn(name):
    """姓名以 CN_NAMES 中的中文名开头者为准（非按是否含汉字：西人译名也含汉字）。"""
    return any(name.startswith(n) for n in CN_NAMES)


def load():
    with open(SRC, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def i(v):
    v = (v or "").strip()
    return int(v) if v.isdigit() else None


def main():
    rows = load()
    n = len(rows)
    ex = Counter(r["exit"] or "空白" for r in rows)
    st = Counter(r["status"] for r in rows)
    disc = Counter(r["disc"] for r in rows)
    duty = Counter(r["duty"] for r in rows)
    absd = Counter(r["abs"] for r in rows)
    grade = Counter(r["grade"] for r in rows)
    ext = Counter(r["exo_type"] or "—" for r in rows)

    sealed = [r for r in rows if i(r["seal"]) is not None and i(r["seal"]) >= 1]
    be4 = [r for r in rows if (i(r["be"]) or 0) >= 4]
    force1 = [r for r in rows if r["force"] == "1"]
    both = [r for r in rows if r["force"] == "1" and r["harm"] == "1"]
    exo1 = [r for r in rows if r["exo"] == "1"]
    cap2 = [r for r in rows if r["cap"] == "2"]
    open_rows = [r for r in rows if r["status"] == "OPEN"]
    boundary = [r for r in rows if not r["exit"] and r["status"] != "OPEN"]
    be_vals = Counter(i(r["be"]) for r in rows)
    be_of_sealed = sorted(i(r["be"]) for r in sealed)

    def names(rs, k=12):
        return [r["name"].split(" ")[0] for r in rs][:k]

    def quote_ok(v):
        """引文栏「有值」：非空且不写「待核」（待核按空计，与第 20 章表 20.1 同口径）。"""
        v = (v or "").strip()
        return bool(v) and "待核" not in v

    # 三栏新增（C 级，人工填，可复核，不许当读数用）
    a_out = sum(1 for r in rows if (r.get("A_out") or "").strip() not in ("", "无"))
    by_und = sum(1 for r in rows if "未定" in (r.get("be_years") or ""))
    by_na = sum(1 for r in rows if (r.get("be_years") or "").strip() == "—")
    by_yr = sum(1 for r in rows if (r.get("be_years") or "").strip() not in ("", "—") and "未定" not in r["be_years"])
    ns_val = sum(1 for r in rows if (r.get("n_successor") or "").strip() not in ("", "未计"))

    cols = list(rows[0].keys())
    nonempty = {c: sum(1 for r in rows if str(r[c]).strip()) for c in cols}
    data = {
        "n": n,
        "columns": len(cols),
        "nonempty": nonempty,
        "cn_names": [r["name"].split(" ")[0] for r in rows if is_cn(r["name"])],
        "huaren": sum(1 for r in rows if is_cn(r["name"])),
        "huaren_share": round(sum(1 for r in rows if is_cn(r["name"])) / n, 4),
        "exit": {k: ex.get(k, 0) for k in ["1", "2", "3", "4", "5a", "5b", "空白"]},
        "in_classes": sum(ex.get(k, 0) for k in ["1", "2", "3", "4", "5a", "5b"]),
        "status": dict(st),
        "boundary": len(boundary),
        "open": len(open_rows),
        "disc": dict(disc),
        "duty": {k: duty.get(k, 0) for k in ["0", "1", "2"]},
        "abs": {k: absd.get(k, 0) for k in ["0", "1"]},
        "grade": dict(grade),
        "exo": len(exo1),
        "exo_type": {k: ext.get(k, 0) for k in ["A", "B"]},
        "cap2": len(cap2),
        "sealed": len(sealed),
        "sealed_rows": names(sealed),
        "be_ge4": len(be4),
        "be_ge4_rows": names(be4),
        "be_ge4_sealed": sum(1 for r in be4 if i(r["seal"]) >= 1),
        "be_max_of_sealed": max(be_of_sealed) if be_of_sealed else None,
        "force1": len(force1),
        "force1_harm1": len(both),
        "force1_rows": names(force1),
        "force1_seal0": sum(1 for r in force1 if i(r["seal"]) == 0),
        "sealed_force0": sum(1 for r in sealed if r["force"] == "0"),
        "duty2_sealed": sum(1 for r in rows if r["duty"] == "2" and i(r["seal"]) >= 1),
        "be_dist": {str(k): v for k, v in sorted(be_vals.items())},
        "quotes": {"self": sum(1 for r in rows if quote_ok(r["quote_self"])),
                   "other": sum(1 for r in rows if quote_ok(r["quote_other"]))},
        "new_cols": {
            "A_out": {"filled": a_out, "无": n - a_out},
            "be_years": {"year_only": by_yr, "with_undetermined": by_und, "not_applicable_be0": by_na},
            "n_successor": {"filled": ns_val, "未计": n - ns_val},
            "grade": "C（人工填，可复核，不许当读数用）",
        },
        "by_exit_names": {k: names([r for r in rows if r["exit"] == k]) for k in ["1", "2", "3", "4", "5a", "5b"]},
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in data.items()
                      if k not in ("by_exit_names", "nonempty", "cn_names")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
