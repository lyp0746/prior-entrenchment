# -*- coding: utf-8 -*-
"""把华人 B 表（data/huaren_cases.csv）并回主表 data/cases_all.csv，并补四类华人实例的三行。

一次性脚本（2026-12-14 已执行）。并表后 data/huaren_cases.csv 已删（其 20 行现已在主表内，4 行与主表重复）；
重跑需先从版本库取回该文件。主表当前 n=60，本脚本以「原 41 行」为断言，重跑前请先回滚。
输出：data/cases_all.csv（列：原 18 栏 + source，共 19 栏）
"""
import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN = os.path.join(ROOT, "data", "cases_all.csv")
SUPP = os.path.join(ROOT, "data", "huaren_cases.csv")

COLS = ["name", "years", "disc", "duty", "abs", "be", "seal", "force", "harm", "cap",
        "exo", "exo_type", "exit", "status", "grade", "quote_self", "quote_other", "note", "source"]

# B 表 16 位新增者：把 exit_class / judge / source 映射到主表栏
EXTRA_THREE = [
    # 5a：杨光先（清初历法之争）
    dict(name="杨光先 Yang Guangxian", years="1597-1669", disc="phys", duty=2, abs=0, be=0, seal=1,
         force=1, harm=1, cap=0, exo=0, exo_type="", exit="5a", status="闭环", grade="B", quote_self="",
         quote_other="",
         note="清初历法之争：1665 年任钦天监监正、复用旧历、废时宪；1668 年复测、1669 年被革职。seal=1（复测已证西法更准而不认）／force=1（以官位处置西法诸人）／harm=1（汤若望案中钦天监官员五人处斩，汤若望、南怀仁等被囚或被杖）／be=0（复旧历未扩张行动集）",
         source="《清史稿》相关传与康熙朝实录（公开记录，B；一手档案待核）"),
    # 5b：张颖清（生物全息律）
    dict(name="张颖清 Zhang Yingqing", years="1947-2004", disc="life", duty=1, abs=0, be=1, seal=2,
         force=0, harm=0, cap=0, exo=0, exo_type="", exit="5b", status="闭环", grade="B", quote_self="",
         quote_other="",
         note="1980 年代提出生物全息律／全息胚学说（be=1）；1990 年代受到公开批评；2004 年去世。seal=2（宣布主流生物学的前提有误）／force=0、harm=0（未动用评审、经费与行政）→ 5b 元封边·长尾",
         source="公开年表与争论文献（B；年份与文本待一手核）"),
    # 3：王清任（《医林改错》）
    dict(name="王清任 Wang Qingren", years="1768-1831", disc="clinical", duty=1, abs=0, be=2, seal=0,
         force=0, harm=0, cap=0, exo=0, exo_type="", exit="3", status="闭环", grade="B", quote_self="",
         quote_other="同代医家讥其「于杀人场上学医道」（转述，待一手）",
         note="《医林改错》（1830 刊，一手存世）：以亲见尸体的实地观察纠正脏腑旧说（be=2）；其说未入当时教材主流（A_in 低）、force=0、seal=0（未拒认已独立复现的结果，当时无此类结果）→ 3 越界·孤立",
         source="《医林改错》（1830，一手存世，B）"),
]


def load(p):
    with open(p, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def main():
    main_rows = load(MAIN)
    assert len(main_rows) == 41, len(main_rows)
    supp = load(SUPP)
    out = []
    for r in main_rows:
        rr = {c: r.get(c, "") for c in COLS}
        rr.setdefault("source", "")
        rr["source"] = r.get("source", "主表原行（快照 2026-12-14）")
        out.append(rr)
    n_add = 0
    for r in supp:
        if r.get("in_main") == "是":
            continue
        ec = r["exit_class"]
        exo, exo_type, exit_v, status = 0, "", "", "闭环"
        if ec == "A":
            exo, exo_type, exit_v, status = 1, "A", "", "外生"
        elif ec == "OPEN":
            exit_v, status = "", "OPEN"
        else:
            exit_v = ec
        be = int(r["be"])
        seal = int(r["seal"])
        if "钱学森" in r["name"]:
            # 用户口径：seal=1、force=0、be 高 → exit=4；等级 B/C（本节记 C，事实为 B）
            be, seal, exit_v, status = 3, 1, "4", "闭环"
        out.append(dict(name=r["name"], years=r["years"].replace("–", "-"), disc=r["disc"],
                        duty=r["duty"], abs=r["abs"], be=be, seal=seal, force=r["force"], harm=0,
                        cap=0, exo=exo, exo_type=exo_type, exit=exit_v, status=status,
                        grade=r["grade"], quote_self="", quote_other="", note=r["judge"],
                        source=r["source"]))
        n_add += 1
    for e in EXTRA_THREE:
        out.append(dict(e))
        n_add += 1
    with open(MAIN, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(out)
    print("merged rows:", len(out), "added:", n_add)


if __name__ == "__main__":
    main()
