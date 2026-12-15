# -*- coding: utf-8 -*-
"""图 1-1　守墓相图：60 例档案
左：be（开边事件数） × 退场方式，marker 大小 = force
右：seal（封边级别） × force 的 2×2/2×3 站位与人数
数据：data/cases_all.csv（C 级人工编码，类型表而非抽样）
"""
import collections, csv, glob, json, os, random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Noto Sans CJK SC", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(ROOT, "data", "cases_all.csv"), encoding="utf-8-sig")))
rows_all = list(rows)          # 全表（右幅 seal×force 站位用全表）
rows = [r for r in rows if r["exit"]]   # 左幅只画入六类（纵轴是六种走法）
SUM = json.load(open(os.path.join(ROOT, "data", "cases_summary.json"), encoding="utf-8"))
N, SEALED, INCLS, F1N = SUM["n"], SUM["sealed"], SUM["in_classes"], SUM["force1"]

ORDER = ["2", "1", "3", "5b", "4", "5a"]
NAME = {"1": "开边·终身", "2": "开边·收尾", "3": "越界·孤立",
        "4": "封边·沉默", "5a": "单边封边·假性高原", "5b": "元封边·长尾"}
COL = {"1": "#2b6cb0", "2": "#38a169", "3": "#805ad5",
       "4": "#dd6b20", "5a": "#c53030", "5b": "#8b0000"}

fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.6), dpi=160,
                               gridspec_kw={"width_ratios": [2.1, 1]})
random.seed(7)
for i, e in enumerate(ORDER):
    sub = [r for r in rows if r["exit"] == e]
    xs = [int(r["be"]) + random.uniform(-.22, .22) for r in sub]
    ys = [i + random.uniform(-.26, .26) for _ in sub]
    ss = [60 + 110 * int(r["force"]) for r in sub]
    ax.scatter(xs, ys, s=ss, c=COL[e], edgecolors="black", linewidths=.7, alpha=.92, zorder=3)
    for x, y, r in zip(xs, ys, sub):
        ax.annotate(r["name"].split()[0][:6], (x, y), fontsize=6.6,
                    xytext=(5, 3), textcoords="offset points", color="#2d3748")
ax.set_yticks(range(len(ORDER)))
ax.set_yticklabels([f"{NAME[e]}\nn={sum(1 for r in rows if r['exit']==e)}" for e in ORDER], fontsize=8.6)
ax.set_xlabel("be　开边事件数（行动集扩张计数）", fontsize=10)
ax.set_title(f"图 1-1　守墓相图（{N} 例，类型表）\n点径＝force；seal≥1 全部落在 n=4/5a/5b 三行", fontsize=11)
ax.set_xlim(-1, 6.6)
ax.grid(alpha=.15, linestyle=":")
ax.invert_yaxis()

# 右：seal × force 人数
import collections
c = collections.Counter((int(r["seal"]), int(r["force"])) for r in rows_all)
for seal in (0, 1, 2):
    for f in (0, 1):
        n = c.get((seal, f), 0)
        if n == 0:
            continue
        ax2.scatter(seal, f, s=140 + 130 * n, c=COL["5a"] if f else COL["1"],
                    edgecolors="black", linewidths=.8, alpha=.9, zorder=3)
        ax2.annotate(str(n), (seal, f), ha="center", va="center", fontsize=10, color="white", fontweight="bold")
ax2.set_xticks([0, 1, 2]); ax2.set_xticklabels(["0 未封", "1 单边", "2 元封边"], fontsize=8.5)
ax2.set_yticks([0, 1]); ax2.set_yticklabels(["force=0", "force=1"], fontsize=8.5)
ax2.set_xlim(-.6, 2.6); ax2.set_ylim(-.6, 1.6)
ax2.set_title(f"右　seal × force 的站位（{N} 例全表，圆面积＝人数）", fontsize=10)
ax2.grid(alpha=.15, linestyle=":")
plt.tight_layout()
out = os.path.join(ROOT, "assets", "charts", "fig01_1.png")
plt.savefig(out, dpi=200)
print("saved", out)

# ---------------------------------------------------------------- 图 2-1、图 3-1

def fig02_1():
    """图 2-1　一个峰，一条边：左为构造示意（量单峰 vs 累积开边），
    右为全表 be × 退场方式，按 seal 着色（封边者 be 上界 3）。"""
    import collections
    rows2 = list(csv.DictReader(open(os.path.join(ROOT, "data", "cases_all.csv"), encoding="utf-8-sig")))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.6, 5.2), dpi=160,
                                 gridspec_kw={"width_ratios": [1, 1.15]})
    # 左：构造示意
    xs = [0, 5, 10, 15, 19, 25, 32, 40, 50, 58]
    q = [10, 26, 48, 58, 54, 42, 33, 27, 23, 21]
    a1.plot(xs, q, "-o", color="#2b6cb0", lw=2, ms=3.5, label="量（产出／被引）")
    cxs = [0, 6, 6, 15, 15, 22, 22, 30, 30, 37, 37, 45, 45, 58]
    cys = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
    a1.plot(cxs, [v * 4.2 + 4 for v in cys], "--", color="#b8862f", lw=2, label="累积开边事件 be")
    a1.axvline(19, color="#888", ls=":", lw=1)
    a1.annotate("峰", (19, 58), xytext=(21, 62), fontsize=10, color="#2b6cb0")
    a1.annotate("峰之后台阶仍在上", (37, 25), xytext=(28, 14), fontsize=9, color="#b8862f")
    a1.set_xlabel("首次独立产出之后的年数（示意）", fontsize=9.5)
    a1.set_ylabel("量 / 累积开边", fontsize=9.5)
    a1.set_title("左　一个峰，一条边（构造示意，等级 C）", fontsize=10.5)
    a1.legend(fontsize=8.2, loc="upper right", frameon=False)
    a1.grid(alpha=.15, ls=":")
    a1.set_ylim(0, 72)
    # 右：全表按 seal 着色
    ORDER = ["1", "2", "3", "4", "5a", "5b"]
    NAME = {"1": "开边·终身", "2": "开边·收尾", "3": "越界·孤立",
            "4": "封边·沉默", "5a": "单边封边·假性高原", "5b": "元封边·长尾"}
    SC = {0: "#2b6cb0", 1: "#dd6b20", 2: "#8b0000"}
    import random
    random.seed(11)
    for i, e in enumerate(ORDER):
        sub = [r for r in rows2 if r["exit"] == e]
        for r in sub:
            a2.scatter(int(r["be"]) + random.uniform(-.2, .2), i + random.uniform(-.24, .24),
                       s=85, c=SC[int(r["seal"])], edgecolors="black", linewidths=.6, alpha=.9, zorder=3)
    a2.set_yticks(range(len(ORDER)))
    a2.set_yticklabels([f"{NAME[e]}\nn={sum(1 for r in rows2 if r['exit']==e)}" for e in ORDER], fontsize=8.4)
    a2.set_xlabel("be　开边事件数", fontsize=9.5)
    a2.set_xlim(-1, 6.8)
    a2.invert_yaxis()
    a2.axvline(3.5, color="#888", ls=":", lw=1)
    a2.annotate(f"be≥4：图上 {sum(1 for r in rows2 if r['exit'] and int(r['be'])>=4)} 人（全表 {SUM['be_ge4']} 人），无一封边", (3.55, 0.42), fontsize=8.2, color="#2b6cb0")
    a2.annotate(f"seal≥1：{SEALED} 人，be 上界 {SUM['be_max_of_sealed']}", (-0.7, 4.9), fontsize=8.6, color="#8b0000")
    a2.set_title(f"右　入六类的 {INCLS} 例：颜色＝seal（蓝 0／橙 1／深红 2）", fontsize=10.5)
    a2.grid(alpha=.15, ls=":")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig02_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)


def fig03_1():
    """图 3-1　全表的体量：左为 be 的分布，右为八学科的人数（入类／不入类）。"""
    import collections
    rows3 = list(csv.DictReader(open(os.path.join(ROOT, "data", "cases_all.csv"), encoding="utf-8-sig")))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.4, 4.9), dpi=160,
                                 gridspec_kw={"width_ratios": [1, 1.2]})
    cnt = collections.Counter(int(r["be"]) for r in rows3)
    ks = sorted(cnt)
    a1.bar(ks, [cnt[k] for k in ks], color="#2b6cb0", width=.62, edgecolor="black", linewidth=.6)
    for k in ks:
        a1.annotate(str(cnt[k]), (k, cnt[k]), ha="center", va="bottom", fontsize=8.6)
    a1.set_xticks(ks)
    a1.set_xlabel("be　开边事件数", fontsize=9.5)
    a1.set_ylabel("人数", fontsize=9.5)
    a1.set_title(f"左　{len(rows3)} 例 be 的分布（" + "、".join(f"{k}×{v}" for k, v in zip(ks, [cnt[k] for k in ks])) + "）", fontsize=10)
    a1.set_ylim(0, max(cnt.values()) + 4)
    a1.grid(alpha=.15, ls=":", axis="y")
    DISC = [("math", "数学"), ("life", "生命"), ("phys", "物理"), ("chem", "化学"),
            ("arch", "建筑"), ("cs", "计算机"), ("eng", "工程"), ("clinical", "临床")]
    inb = [sum(1 for r in rows3 if r["disc"] == d and r["exit"]) for d, _ in DISC]
    outb = [sum(1 for r in rows3 if r["disc"] == d and not r["exit"]) for d, _ in DISC]
    ypos = list(range(len(DISC)))
    a2.barh(ypos, inb, color="#38a169", edgecolor="black", linewidth=.5, label=f"入六类（{INCLS}）")
    a2.barh(ypos, outb, left=inb, color="#cbd5e0", edgecolor="black", linewidth=.5, label=f"不入类（{len(rows3) - INCLS}）")
    a2.set_yticks(ypos)
    a2.set_yticklabels([n for _, n in DISC], fontsize=8.8)
    a2.invert_yaxis()
    a2.set_xlabel("人数", fontsize=9.5)
    a2.set_title(f"右　学科层 D：{len(rows3)} 例的构成（偏在数学与生命）", fontsize=10)
    a2.legend(fontsize=8.2, loc="lower right", frameon=False)
    a2.grid(alpha=.15, ls=":", axis="x")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig03_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)




# ---------------------------------------------------------------- 图 4-1、5-1、6-1

def fig04_1():
    """图 4-1　分层假象（784 人二次抽样，n=783）：左为总体与三层的 rho，
    右为三层的中位浏览与中位条目数（对数轴）。数据：data/pool_v2.json + pool_v2_summary.csv"""
    import json, statistics
    summ = list(csv.DictReader(open(os.path.join(ROOT, "data", "pool_v2_summary.csv"), encoding="utf-8-sig")))
    pool = [x for x in json.load(open(os.path.join(ROOT, "data", "pool_v2.json"), encoding="utf-8"))
            if x.get("pv") is not None]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.4, 5.0), dpi=160,
                                 gridspec_kw={"width_ratios": [1.05, 1]})
    CN = {"ALL": "全体（不可报）", "elite": "精英层", "mid": "中段层", "edge": "边缘层"}
    rho = {r["layer"]: float(r["rho_top_pv"]) for r in summ}
    nn = {r["layer"]: int(r["n"]) for r in summ}
    order = ["ALL", "elite", "mid", "edge"]
    vals = [rho[k] for k in order]
    cols = ["#c53030", "#2b6cb0", "#2b6cb0", "#2b6cb0"]
    a1.bar(range(4), vals, color=cols, width=.62, edgecolor="black", linewidth=.7)
    a1.axhline(0, color="#333", lw=.8)
    for i, k in enumerate(order):
        v = rho[k]
        a1.annotate(f"{v:+.3f}\nn={nn[k]}", (i, v), ha="center",
                    va="bottom" if v >= 0 else "top", fontsize=8.6,
                    xytext=(0, 6 if v >= 0 else -22), textcoords="offset points")
    a1.set_xticks(range(4))
    a1.set_xticklabels([CN[k] for k in order], fontsize=9)
    a1.set_ylabel("ρ（顶奖数 × 母语维基浏览）", fontsize=9.5)
    a1.set_ylim(-0.13, 0.32)
    a1.set_title("左　总体一个数，分层三个数（n=783）", fontsize=10.5)
    a1.grid(alpha=.15, ls=":", axis="y")
    layers = ["elite", "mid", "edge"]
    pv = [statistics.median([x["pv"] for x in pool if x["stratum"] == s]) for s in layers]
    sites = [statistics.median([x["sites"] for x in pool if x["stratum"] == s]) for s in layers]
    xs = range(3)
    a2.bar([x - .18 for x in xs], pv, width=.34, color="#38a169", edgecolor="black",
           linewidth=.6, label="中位浏览（月均）")
    a2.bar([x + .18 for x in xs], sites, width=.34, color="#805ad5", edgecolor="black",
           linewidth=.6, label="中位条目数 sitelinks")
    a2.set_yscale("log")
    for i in xs:
        a2.annotate(f"{pv[i]:,.0f}", (i - .18, pv[i]), ha="center", va="bottom", fontsize=8)
        a2.annotate(f"{sites[i]:.0f}", (i + .18, sites[i]), ha="center", va="bottom", fontsize=8)
    a2.set_xticks(list(xs))
    a2.set_xticklabels(["精英层", "中段层", "边缘层"], fontsize=9)
    a2.set_ylabel("对数轴", fontsize=9.5)
    a2.set_title("右　三层的两条痕迹：浏览与条目数", fontsize=10.5)
    a2.legend(fontsize=8, frameon=False, loc="upper right")
    a2.grid(alpha=.15, ls=":", axis="y")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig04_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)


def fig05_1():
    """图 5-1　善的三条通道与一条反面（构造示意，等级 C）。"""
    from matplotlib.patches import FancyBboxPatch, FancyArrow
    fig, ax = plt.subplots(figsize=(11.6, 5.4), dpi=160)
    ax.set_xlim(0, 12); ax.set_ylim(0, 6.4); ax.axis("off")

    def box(x, y, w, h, txt, fc, ec="#333", fs=10):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.12",
                                    linewidth=1.0, edgecolor=ec, facecolor=fc, zorder=2))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=fs, zorder=3)

    box(0.4, 4.55, 2.5, 1.15, "学生\n（合写／学位／独立产出）", "#eef4fb")
    box(0.4, 3.05, 2.5, 1.15, "工具\n（方法／仪器／开源）", "#eef7f0")
    box(0.4, 1.55, 2.5, 1.15, "讲座\n（讲稿／教材／演讲）", "#fff8e1")
    box(8.4, 1.55, 3.2, 4.15, "别人从那出发\n\n判据：能不能\n数出「从那出发的人」\n\n（本书 C 级）", "#faf6ec", ec="#b8862f", fs=10)
    for y in (5.1, 3.6, 2.1):
        ax.annotate("", xy=(8.3, y), xytext=(3.0, y),
                    arrowprops=dict(arrowstyle="-|>", lw=2.0, color="#2b6cb0"))
    ax.text(5.6, 5.42, "把东西放到别人手边", ha="center", fontsize=9.5, color="#2b6cb0")
    ax.annotate("", xy=(2.9, 0.62), xytext=(8.4, 0.62),
                arrowprops=dict(arrowstyle="-|>", lw=2.2, color="#c53030"))
    ax.text(5.6, 0.85, "反面：以善之名把「出发」收回到自己名下（force／harm ≥ 1）",
            ha="center", fontsize=9.5, color="#c53030")
    ax.text(0.4, 0.12, "图 5-1　交出去的手：三条通道与一条反面。构造示意，等级 C；样本行见表 5.1、表 5.2。判定只看箭头方向，不看语气。",
            fontsize=9, color="#555")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig05_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)


def fig06_1():
    """图 6-1　真→善→美的排序（构造示意，等级 C）：同一条判据在三个时间尺度上的三次读数。"""
    from matplotlib.patches import FancyBboxPatch
    fig, ax = plt.subplots(figsize=(11.6, 5.6), dpi=160)
    ax.set_xlim(0, 12); ax.set_ylim(0, 6.6); ax.axis("off")

    def box(x, y, w, h, fc, ec="#333"):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.12",
                                    linewidth=1.0, edgecolor=ec, facecolor=fc, zorder=2))

    rows = [
        (5.0, "真", "别人能不能从那出发", "一次事件（可复现的一次）", "#eef4fb", "#2b6cb0"),
        (3.2, "善", "真的有人从那出发了", "一代人（学生／工具／讲法）", "#eef7f0", "#2e7d32"),
        (1.4, "美", "时间过去之后还在，还能用", "数十年到百年（Δt2 中位≈30 年）", "#faf6ec", "#b8862f"),
    ]
    for y, name, crit, scale, fc, ec in rows:
        box(0.5, y, 1.5, 1.25, fc, ec)
        ax.text(1.25, y + 0.62, name, ha="center", va="center", fontsize=17, color=ec)
        box(2.4, y, 5.4, 1.25, fc, ec)
        ax.text(5.1, y + 0.84, crit, ha="center", va="center", fontsize=11, color="#1a1a1a")
        ax.text(5.1, y + 0.34, scale, ha="center", va="center", fontsize=9.5, color="#555")
        box(8.4, y, 3.0, 1.25, "#ffffff", "#bbb")
    ax.text(9.9, 5.62, "调换 → 形式偏好\n（海森堡／高斯）", ha="center", va="center", fontsize=9, color="#8b0000")
    ax.text(9.9, 3.82, "调换 → 名义\n（瓦克斯曼）", ha="center", va="center", fontsize=9, color="#8b0000")
    ax.text(9.9, 2.02, "调换 → 只由作者定义\n（谢尔德雷克）", ha="center", va="center", fontsize=9, color="#8b0000")
    for ytop, ybot in ((4.98, 4.49), (3.18, 2.69)):
        ax.annotate("", xy=(5.1, ybot), xytext=(5.1, ytop),
                    arrowprops=dict(arrowstyle="-|>", lw=2.0, color="#333"))
    ax.text(5.35, 4.62, "导出", fontsize=9, color="#333", va="center")
    ax.text(5.35, 2.82, "导出", fontsize=9, color="#333", va="center")
    ax.text(0.5, 0.35, "图 6-1　排序：同一条判据的三次读数；顺序不可调换，三者不可分割（构造示意，等级 C）。右栏为调换顺序后的坏形态，各行档案样本见表 6.3。",
            fontsize=9, color="#555")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig06_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)




# ---------------------------------------------------------------- 图 7-1、8-1、9-1、10-1、11-1

def _cases():
    import csv as _csv
    return list(_csv.DictReader(open(os.path.join(ROOT, "data", "cases_all.csv"), encoding="utf-8-sig")))


def _cn(name):
    return name.split()[0][:6]


def fig07_1():
    """图 7-1　左：duty×seal 的交叉（全表）；右：seal=0 与 seal≥1 两组的 be 分布。"""
    import collections
    rows = _cases()
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.4, 5.0), dpi=160,
                                 gridspec_kw={"width_ratios": [1, 1.1]})
    labs = {"0": "duty=0 无", "1": "duty=1 生活型", "2": "duty=2 权力型"}
    order = ["0", "1", "2"]
    cols = {"0": "#cbd5e0", "1": "#dd6b20", "2": "#c53030"}
    bot = [0, 0, 0]
    for sv in ("0", "1", "2"):
        vals = [sum(1 for r in rows if r["duty"] == d and r["seal"] == sv) for d in order]
        a1.bar(range(3), vals, bottom=bot, color=cols[sv], width=.6,
               edgecolor="black", linewidth=.6, label=f"seal={sv}")
        for i, v in enumerate(vals):
            if v:
                a1.annotate(str(v), (i, bot[i] + v / 2), ha="center", va="center", fontsize=8.4,
                            color="white" if sv != "0" else "#333")
        bot = [b + v for b, v in zip(bot, vals)]
    a1.set_xticks(range(3))
    a1.set_xticklabels([labs[d] for d in order], fontsize=9)
    a1.set_ylabel("人数", fontsize=9.5)
    _d2 = [r for r in rows if r["duty"] == "2"]
    _d2s = sum(1 for r in _d2 if int(r["seal"]) >= 1)
    _d1 = [r for r in rows if r["duty"] == "1"]
    _d1n = sum(1 for r in _d1 if int(r["seal"]) == 0)
    a1.set_title(f"左　duty × seal（{len(rows)} 例）\n权力型 {len(_d2)} 行里 {_d2s} 行封边；生活型 {len(_d1)} 行里 {_d1n} 行未封", fontsize=10)
    a1.legend(fontsize=8, frameon=False, loc="upper right")
    a1.grid(alpha=.15, ls=":", axis="y")
    g0 = collections.Counter(int(r["be"]) for r in rows if r["seal"] == "0")
    g1 = collections.Counter(int(r["be"]) for r in rows if int(r["seal"]) >= 1)
    ks = sorted(set(list(g0) + list(g1)))
    w = .38
    a2.bar([k - w / 2 for k in ks], [g0.get(k, 0) for k in ks], width=w, color="#2b6cb0",
           edgecolor="black", linewidth=.5, label=f"seal=0（{sum(1 for r in rows if r['seal']=='0')} 行）")
    a2.bar([k + w / 2 for k in ks], [g1.get(k, 0) for k in ks], width=w, color="#8b0000",
           edgecolor="black", linewidth=.5, label=f"seal≥1（{SEALED} 行）")
    for k in ks:
        if g0.get(k, 0):
            a2.annotate(str(g0[k]), (k - w / 2, g0[k]), ha="center", va="bottom", fontsize=8)
        if g1.get(k, 0):
            a2.annotate(str(g1[k]), (k + w / 2, g1[k]), ha="center", va="bottom", fontsize=8)
    a2.set_xticks(ks)
    a2.set_xlabel("be　开边事件数", fontsize=9.5)
    a2.set_ylabel("人数", fontsize=9.5)
    a2.set_title(f"右　两组的 be 分布：封边组上界 {SUM['be_max_of_sealed']}，其中 {sum(1 for r in rows if int(r['seal'])>=1 and int(r['be'])==0)} 行为 0", fontsize=10)
    a2.legend(fontsize=8, frameon=False)
    a2.grid(alpha=.15, ls=":", axis="y")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig07_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)


def fig08_1():
    """图 8-1　封边者：行=人（按 seal、be 排），横轴=be，颜色=退场，点径=force。"""
    rows = [r for r in _cases() if int(r["seal"]) >= 1]
    rows.sort(key=lambda r: (int(r["seal"]), int(r["be"]), r["name"]))
    fig, ax = plt.subplots(figsize=(11.2, 5.6), dpi=160)
    COL = {"4": "#dd6b20", "5a": "#c53030", "5b": "#8b0000"}
    for i, r in enumerate(rows):
        ax.plot([0, int(r["be"])], [i, i], color="#cbd5e0", lw=1.2, zorder=1)
        ax.scatter(int(r["be"]), i, s=120 + 170 * int(r["force"]), c=COL[r["exit"]],
                   edgecolors="black", linewidths=.7, zorder=3)
        ax.annotate(f"seal={r['seal']}　force={r['force']}　exit={r['exit']}",
                    (3.62, i), fontsize=8.8, va="center", ha="left", color="#333")
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([_cn(r["name"]) for r in rows], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlim(-0.2, 4.9)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xlabel("be　开边事件数", fontsize=9.5)
    ax.set_title(f"图 8-1　{len(rows)} 位封边者（{len(_cases())} 例中的 {len(rows)} 行）：橙=4 封边·沉默，红=5a，深红=5b；点径=force", fontsize=10.4)
    ax.grid(alpha=.15, ls=":", axis="x")
    n1 = sum(1 for r in rows if r["seal"] == "1")
    ax.axhline(n1 - 0.5, color="#888", ls="--", lw=1)
    ax.annotate("seal=1（单边封边）", (-0.15, -0.75), fontsize=8.8, color="#1a365d")
    ax.annotate("seal=2（元封边）", (-0.15, n1 + 0.15), fontsize=8.8, color="#8b0000")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig08_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)


def fig09_1():
    """图 9-1　元封边（seal=2）与越界（exit=3）：行=人，横轴=be，颜色=退场。"""
    rows = [r for r in _cases() if r["seal"] == "2" or r["exit"] == "3"]
    rows.sort(key=lambda r: (0 if r["seal"] == "2" else 1, int(r["be"]), r["name"]))
    fig, ax = plt.subplots(figsize=(11.0, 5.2), dpi=160)
    COL = {"3": "#805ad5", "5a": "#c53030", "5b": "#8b0000"}
    for i, r in enumerate(rows):
        ax.plot([0, int(r["be"])], [i, i], color="#cbd5e0", lw=1.2, zorder=1)
        ax.scatter(int(r["be"]), i, s=120 + 170 * int(r["force"]), c=COL[r["exit"]],
                   edgecolors="black", linewidths=.7, zorder=3)
        ax.annotate(f"seal={r['seal']}　force={r['force']}　exit={r['exit']}",
                    (3.62, i), fontsize=8.8, va="center", ha="left", color="#333")
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([_cn(r["name"]) for r in rows], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlim(-0.2, 4.9)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xlabel("be　开边事件数", fontsize=9.5)
    ax.set_title(f"图 9-1　换图与越界（{len(_cases())} 例中的 {len(rows)} 行）：紫=3 越界·孤立，红=5a，深红=5b；点径=force", fontsize=10.2)
    ax.grid(alpha=.15, ls=":", axis="x")
    _n2 = sum(1 for r in rows if r["seal"] == "2")
    ax.axhline(_n2 - 0.5, color="#888", ls="--", lw=1)
    ax.annotate("元封边（seal=2）", (-0.15, -0.72), fontsize=8.8, color="#8b0000")
    ax.annotate("越界·孤立（seal=0）", (-0.15, _n2 + 0.1), fontsize=8.8, color="#5b3f9e")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig09_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)


def fig10_1():
    """图 10-1　左：六类人数；右：边界行的五条理由。"""
    rows = _cases()
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.6, 5.0), dpi=160,
                                 gridspec_kw={"width_ratios": [1.25, 1]})
    NAME = {"1": "1 开边·终身", "2": "2 开边·收尾", "3": "3 越界·孤立",
            "4": "4 封边·沉默", "5a": "5a 假性高原", "5b": "5b 元封边·长尾"}
    ORDER = ["1", "2", "3", "4", "5a", "5b"]
    cnt = [sum(1 for r in rows if r["exit"] == e) for e in ORDER]
    col = {"1": "#2b6cb0", "2": "#38a169", "3": "#805ad5",
           "4": "#dd6b20", "5a": "#c53030", "5b": "#8b0000"}
    a1.bar(range(6), cnt, color=[col[e] for e in ORDER], width=.66,
           edgecolor="black", linewidth=.6)
    for i, v in enumerate(cnt):
        a1.annotate(str(v), (i, v), ha="center", va="bottom", fontsize=9.5)
    a1.set_xticks(range(6))
    a1.set_xticklabels([NAME[e] for e in ORDER], fontsize=8.4, rotation=18, ha="right")
    a1.set_ylabel("人数", fontsize=9.5)
    a1.set_ylim(0, max(cnt) + 2.2)
    a1.set_title(f"左　入六类 {sum(cnt)} 行：开边三行 {cnt[0]+cnt[1]+cnt[2]}，封边三行 {cnt[3]+cnt[4]+cnt[5]}", fontsize=10.4)
    a1.grid(alpha=.15, ls=":", axis="y")
    REASON = [("早夭或早逝", sum(1 for r in rows if r["exo_type"] == "A" and r["status"] in ("早夭", "早逝"))),
              ("外生", sum(1 for r in rows if r["exo_type"] == "A" and r["status"] == "外生")),
              ("force=1 而\nseal=0", sum(1 for r in rows if r["force"] == "1" and r["seal"] == "0")),
              ("权力型俗务\n顶掉研究", sum(1 for r in rows if r["status"] == "边界" and r["duty"] == "2")),
              ("被拒", sum(1 for r in rows if r["status"] == "边界" and r["duty"] != "2" and not (r["force"] == "1" and r["seal"] == "0")))]
    a2.barh(range(len(REASON)), [v for _, v in REASON], color="#718096",
            edgecolor="black", linewidth=.6)
    for i, (_, v) in enumerate(REASON):
        a2.annotate(str(v), (v, i), ha="left", va="center", fontsize=9.5, xytext=(3, 0),
                    textcoords="offset points")
    a2.set_yticks(range(len(REASON)))
    a2.set_yticklabels([n for n, _ in REASON], fontsize=8.6)
    a2.invert_yaxis()
    a2.set_xlim(0, max(v for _, v in REASON) + 2.2)
    a2.set_xlabel("人数", fontsize=9.5)
    a2.set_title(f"右　边界 {sum(v for _, v in REASON)} 行：五条理由（另在世 {sum(1 for r in rows if r['status']=='OPEN')} 行为留白）", fontsize=10.4)
    a2.grid(alpha=.15, ls=":", axis="x")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig10_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)


def fig11_1():
    """图 11-1　前置核查的两道闸：全表的分流（real counts）。"""
    from matplotlib.patches import FancyBboxPatch
    rows = _cases()
    n = len(rows)
    exo1 = sum(1 for r in rows if r["exo"] == "1")
    cap2 = sum(1 for r in rows if r["cap"] == "2")
    exo0 = n - exo1
    inb = sum(1 for r in rows if r["exo"] == "0" and r["exit"])
    rest_blank = exo0 - inb
    fig, ax = plt.subplots(figsize=(11.6, 5.6), dpi=160)
    ax.set_xlim(0, 12); ax.set_ylim(0, 6.6); ax.axis("off")

    def box(x, y, w, h, txt, fc, ec="#333", fs=9.5):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.1",
                                    linewidth=1.0, edgecolor=ec, facecolor=fc, zorder=2))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=fs, zorder=3)

    box(0.3, 2.6, 1.8, 1.5, f"{n} 行\n档案", "#eef4fb", "#2b6cb0", 10.5)
    box(2.9, 2.6, 2.4, 1.5, "闸 1a：exo\n外生隔离", "#fff8e1", "#b8860b", 10)
    box(6.2, 4.3, 2.4, 1.4, f"exo=1：{exo1} 行\n→ 停（记 exo）", "#f0fff4", "#2e7d32", 9.6)
    box(6.2, 2.6, 2.4, 1.5, f"闸 1b：cap\n领会缺失", "#fff8e1", "#b8860b", 10)
    box(6.2, 0.7, 2.4, 1.4, f"cap=2：{cap2} 行\n→ 出编码", "#f7e9f7", "#8e5a9c", 9.6)
    box(9.4, 2.6, 2.3, 1.5, f"exo=0：{exo0} 行\n→ 续判\n入类 {inb}／余 {rest_blank}", "#f4f4f4", "#333", 9.2)
    ax.annotate("", xy=(2.85, 3.35), xytext=(2.15, 3.35),
                arrowprops=dict(arrowstyle="-|>", lw=1.8, color="#333"))
    ax.annotate("", xy=(6.15, 5.0), xytext=(5.35, 3.6),
                arrowprops=dict(arrowstyle="-|>", lw=1.8, color="#2e7d32"))
    ax.annotate("", xy=(6.15, 3.35), xytext=(5.35, 3.35),
                arrowprops=dict(arrowstyle="-|>", lw=1.8, color="#333"))
    ax.annotate("", xy=(7.4, 2.18), xytext=(7.4, 2.55),
                arrowprops=dict(arrowstyle="-|>", lw=1.8, color="#8e5a9c"))
    ax.annotate("", xy=(9.35, 3.35), xytext=(8.65, 3.35),
                arrowprops=dict(arrowstyle="-|>", lw=1.8, color="#333"))
    ax.text(0.3, 0.15, f"图 11-1　两道闸在本样本上的分流（{n} 行，逐行点算）：exo=1 {exo1} 行停在第 1a 步；cap=2 {cap2} 行；余 {exo0} 行续判。cap 全为 0 是一个空栏，不是好消息。",
            fontsize=9, color="#555")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig11_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)




# ---------------------------------------------------------------- 图 12-1、13-1、14-1、15-1

def fig12_1():
    """图 12-1　流数法一百年的时间轴：1696/1742/1812/1816/1817，两个口径 121 年与 75 年。"""
    fig, ax = plt.subplots(figsize=(11.8, 4.8), dpi=160)
    up = [(1696, "1696　洛必达《无穷小分析》\n（法式记号的第一本教科书）", (0, 30)),
          (1742, "1742　麦克劳林《流数论》\n（英国流数记号）", (0, 30))]
    dn = [(1812, "1812　剑桥分析学会（三名本科生）", -14, -26),
          (1816, "1816　拉克鲁瓦译本", -14, -66),
          (1817, "1817　皮科克改记号（L≥2 达成）", -14, -106)]
    ax.annotate("", xy=(1696, 0), xytext=(1817, 0),
                arrowprops=dict(arrowstyle="-|>", lw=1.4, color="#333"))
    for y, lab, off in up:
        ax.plot([y], [0], marker="o", ms=8, color="#2b6cb0", zorder=3)
        ax.annotate(lab, (y, 0), xytext=off, textcoords="offset points", ha="center",
                    va="bottom", fontsize=8.4, color="#1a365d")
    for y, lab, dx, dy in dn:
        ax.plot([y], [0], marker="o", ms=8, color="#2b6cb0", zorder=3)
        ax.annotate(lab, (y, 0), xytext=(dx, dy), textcoords="offset points", ha="right",
                    va="top", fontsize=8.4, color="#1a365d",
                    arrowprops=dict(arrowstyle="-", lw=.7, color="#888"))
    ax.annotate("", xy=(1696, 1.55), xytext=(1817, 1.55),
                arrowprops=dict(arrowstyle="<->", lw=2.0, color="#c53030"))
    ax.text(1756, 1.65, "跨区口径：121 年（1696 → 1817）", ha="center", fontsize=9.8, color="#c53030")
    ax.annotate("", xy=(1742, -2.55), xytext=(1817, -2.55),
                arrowprops=dict(arrowstyle="<->", lw=2.0, color="#2e7d32"))
    ax.text(1795, -2.85, "区内口径：75 年（1742 → 1817）", ha="center", fontsize=9.8, color="#2e7d32")
    ax.text(1682, 2.15, "两个口径相差 46 年（同一段历史，两个数）", fontsize=9, color="#555")
    ax.set_xlim(1676, 1846)
    ax.set_ylim(-3.3, 2.6)
    ax.set_yticks([])
    ax.set_xticks([1700, 1720, 1740, 1760, 1780, 1800, 1820])
    ax.set_xlabel("年份", fontsize=9.5)
    ax.set_title("图 12-1　一百年的流数法：一条轴，两个口径（手册 §5.2 已核基准，等级 B）", fontsize=10.6)
    ax.grid(alpha=.15, ls=":", axis="x")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig12_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)


def fig13_1():
    """图 13-1　三个 Δt 的量级区间（对数轴）。数据：手册 §5.2。"""
    fig, ax = plt.subplots(figsize=(11.2, 4.4), dpi=160)
    bands = [("Δt1 科学接受", 3, 14, "#2b6cb0", None),
             ("Δt2 建制化", 5, 32, "#b8862f", 30),
             ("Δt3 学区滞后", 75, 121, "#c53030", 75)]
    for i, (lab, lo, hi, col, pt) in enumerate(bands):
        ax.plot([lo, hi], [2 - i, 2 - i], lw=11, color=col, alpha=.55, solid_capstyle="butt")
        ax.annotate(f"{lo}–{hi} 年", (hi, 2 - i), xytext=(6, 0), textcoords="offset points",
                    va="center", fontsize=9, color=col)
        if pt is not None:
            ax.plot([pt], [2 - i], marker="v", ms=8, color="black")
            ax.annotate(f"{pt}{'（中位）' if lab.startswith('Δt2') else '（区内基准）'}",
                        (pt, 2 - i), xytext=(0, 14), textcoords="offset points",
                        ha="center", va="bottom", fontsize=8.4, color="#333")
    ax.set_yticks([2, 1, 0])
    ax.set_yticklabels([b[0] for b in bands], fontsize=9.4)
    ax.set_xscale("log")
    ax.set_xlim(2, 400)
    ax.set_xticks([3, 5, 10, 14, 30, 75, 121])
    ax.set_xticklabels(["3", "5", "10", "14", "30", "75", "121"], fontsize=8.6)
    ax.set_xlabel("年（对数轴）", fontsize=9.5)
    ax.set_title("图 13-1　三个 Δt 的量级（手册 §5.2，等级 B）：三带在对数轴上分开，不可混算", fontsize=10.4)
    ax.grid(alpha=.15, ls=":", axis="x")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig13_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)


def fig14_1():
    """图 14-1　108 人：月均浏览（对数轴）与 h 的散点，标注纳什与埃姆斯。"""
    rows = list(csv.DictReader(open(os.path.join(ROOT, "data", "dataset_n108_v2.csv"), encoding="utf-8-sig")))
    pts = [(r, float(r["pv"]), float(r["h"])) for r in rows if r["pv"] and r["h"]]
    fig, ax = plt.subplots(figsize=(10.8, 5.4), dpi=160)
    COL = {"elite": "#2b6cb0", "mid": "#b8862f", "edge": "#8b0000"}
    for s, c in COL.items():
        sub = [(x, y) for r, x, y in pts if r["stratum"] == s]
        ax.scatter([p[0] for p in sub], [p[1] for p in sub], s=42, c=c, alpha=.72,
                   edgecolors="black", linewidths=.4, label=f"{s}（n={len(sub)}）")
    for r, x, y in pts:
        if r["label"] in ("John Nash", "Bruce Ames"):
            cn = {"John Nash": "纳什 Nash", "Bruce Ames": "埃姆斯 Ames"}[r["label"]]
            ax.annotate(f"{cn}\nh={int(y)}, pv={x:,.0f}", (x, y), fontsize=9,
                        xytext=(-90 if r["label"] == "John Nash" else 12, 30),
                        textcoords="offset points",
                        arrowprops=dict(arrowstyle="-", lw=.8, color="#333"))
    ax.set_xscale("log")
    ax.set_xlabel("母语维基月均浏览（对数轴）　—　外行注意力 A_out", fontsize=9.6)
    ax.set_ylabel("h　—　产出指标", fontsize=9.6)
    ax.set_title("图 14-1　两把尺子把同两个人对调（108 人，等级 B）", fontsize=10.6)
    ax.legend(fontsize=8, frameon=False, loc="upper right")
    ax.grid(alpha=.15, ls=":")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig14_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)


def fig15_1():
    """图 15-1　exo=1 各行：A 截断型与 B 障碍型的分流与处置。"""
    rows = [r for r in _cases() if r["exo"] == "1"]
    rows.sort(key=lambda r: (0 if r.get("exo_type") == "A" else 1, r.get("exo_type"),
                             r["status"], r["name"]))
    fig, ax = plt.subplots(figsize=(11.2, 5.4), dpi=160)
    COL = {"A": "#c53030", "B": "#2b6cb0"}
    for i, r in enumerate(rows):
        t = r.get("exo_type", "")
        ax.plot([0, 1.15], [i, i], color="#e2e8f0", lw=1.1, zorder=1)
        ax.scatter(1.15, i, s=150, c=COL.get(t, "#718096"), edgecolors="black",
                   linewidths=.6, zorder=3)
        ax.annotate(f"type {t}　status {r['status']}　exit {r['exit'] or '（空）'}",
                    (1.45, i), fontsize=8.8, va="center", color="#333")
    nA = sum(1 for r in rows if r.get("exo_type") == "A")
    ax.axhline(nA - 0.5, color="#888", ls="--", lw=1)
    ax.annotate("A 截断型：第 1 步即止，不入六类，exit 不填", (-0.05, -0.85),
                fontsize=9, color="#c53030")
    ax.annotate("B 障碍型：是障碍不是截断，仍可入类", (-0.05, nA + 0.05),
                fontsize=9, color="#2b6cb0")
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([_cn(r["name"]) for r in rows], fontsize=9)
    ax.set_ylim(len(rows) + 0.6, -1.5)
    ax.set_xlim(-0.2, 4.6)
    ax.set_xticks([])
    ax.set_title(f"图 15-1　{len(rows)} 行 exo=1 的分流（data/cases_all.csv 的 exo_type 栏，等级 C）", fontsize=10.5)
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig15_1.png")
    plt.savefig(out, dpi=200)
    plt.close(fig)
    print("saved", out)




# ---------------------------------------------------------------- 图 16-1 ~ 20-1

def fig16_1():
    """图 16-1　左：seal×force 实测 2×2；右：force=1 各行上 force 与 harm 同现。"""
    import collections
    rows = _cases()
    c = collections.Counter((int(r["seal"]) >= 1, r["force"] == "1") for r in rows)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.2, 5.0), dpi=160,
                                 gridspec_kw={"width_ratios": [1.05, 1]})
    cells = [[c[(True, True)], c[(True, False)]], [c[(False, True)], c[(False, False)]]]
    _sel_f = [r for r in rows if int(r["seal"]) >= 1 and r["force"] == "1"]
    _sel_0 = [r for r in rows if int(r["seal"]) >= 1 and r["force"] == "0"]
    _unsel_1 = [r for r in rows if int(r["seal"]) == 0 and r["force"] == "1"]
    _unsel_0 = [r for r in rows if int(r["seal"]) == 0 and r["force"] == "0"]
    names = [[f"{len(_sel_f)} 行（5a）\n" + "·".join(_cn(r["name"]) for r in _sel_f[:4]) + "\n" + "·".join(_cn(r["name"]) for r in _sel_f[4:]),
              f"{len(_sel_0)} 行（4 类＋5b）\n" + "·".join(_cn(r["name"]) for r in _sel_0[:4]) + "\n" + "·".join(_cn(r["name"]) for r in _sel_0[4:])],
             [f"{len(_unsel_1)} 行（边界）\n" + "·".join(_cn(r["name"]) for r in _unsel_1),
              f"{len(_unsel_0)} 行（常格）"]]
    for i in range(2):
        for j in range(2):
            v = cells[i][j]
            col = "#fde2e2" if (i == 0 and j == 0) else "#eef4fb" if v else "#f7f7f7"
            a1.add_patch(plt.Rectangle((j, 1 - i), 1, 1, facecolor=col, edgecolor="#333", lw=1))
            a1.text(j + 0.5, 1 - i + 0.62, str(v), ha="center", va="center", fontsize=20)
            a1.text(j + 0.5, 1 - i + 0.26, names[i][j], ha="center", va="center", fontsize=7.4, color="#333")
    a1.set_xlim(0, 2); a1.set_ylim(0, 2); a1.set_xticks([]); a1.set_yticks([])
    a1.set_xlabel("← force=1（动用位置）　　　force=0 →", fontsize=9.4)
    a1.set_ylabel("← seal≥1（关了自己那条边）\nseal=0 →", fontsize=9.4)
    a1.set_title(f"左　{len(rows)} 例实测 2×2：seal × force（C 级）", fontsize=10.4)
    f1 = [r for r in rows if r["force"] == "1"]
    hh = sum(1 for r in f1 if r["harm"] == "1")
    a2.bar([0], [len(f1)], color="#c53030", width=.5, edgecolor="black", linewidth=.6, label="force=1 的行")
    a2.bar([1], [hh], color="#dd6b20", width=.5, edgecolor="black", linewidth=.6, label="其中 harm=1")
    a2.text(0, len(f1) + .15, f"{len(f1)}", ha="center", fontsize=11)
    a2.text(1, hh + .15, f"{hh}", ha="center", fontsize=11)
    a2.set_xticks([0, 1]); a2.set_xticklabels(["force=1", "force=1 且 harm=1"], fontsize=9)
    a2.set_ylim(0, len(f1) + 2); a2.set_ylabel("行数", fontsize=9.5)
    a2.set_title(f"右　两栏在 {len(f1)} 行上完全同现（{hh}/{len(f1)}）：本样本无法分开测量", fontsize=10.4)
    a2.legend(fontsize=8, frameon=False)
    a2.grid(alpha=.15, ls=":", axis="y")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig16_1.png")
    plt.savefig(out, dpi=200); plt.close(fig); print("saved", out)


def fig17_1():
    """图 17-1　四个尺度：单位、时间尺度与「本仓有没有栏」。"""
    from matplotlib.patches import FancyBboxPatch
    have = {"个人": "有 6 栏", "学派": "无栏", "机构": "无栏", "国家": "有 2 栏"}
    tcol = {"个人": "#eef4fb", "学派": "#fff8e1", "机构": "#fff8e1", "国家": "#eef7f0"}
    fig, ax = plt.subplots(figsize=(11.8, 5.4), dpi=160)
    ax.set_xlim(0, 12); ax.set_ylim(0, 6.4); ax.axis("off")
    rows = [("个人", "人（一生）", "一生", "#2b6cb0"),
            ("学派", "一支人（师承链）", "十年", "#b8862f"),
            ("机构", "一个评议与教材体系", "Δt₂ 中位约 30 年", "#b8862f"),
            ("国家", "一片地方的出版链", "Δt₃ 区内 75 年 / 断代窗", "#2e7d32")]
    for i, (nm, unit, tm, col) in enumerate(rows):
        y = 5.0 - i * 1.35
        ax.add_patch(FancyBboxPatch((0.4, y), 1.6, 1.0, boxstyle="round,pad=0.05,rounding_size=0.1",
                                    facecolor=tcol[nm], edgecolor=col, lw=1.2))
        ax.text(1.2, y + 0.5, nm, ha="center", va="center", fontsize=15, color=col)
        ax.text(2.3, y + 0.68, f"单位：{unit}", fontsize=9.6, color="#1a1a1a")
        ax.text(2.3, y + 0.30, f"时间：{tm}", fontsize=9.2, color="#555")
        ok = have[nm].startswith("有")
        ax.add_patch(FancyBboxPatch((8.6, y + 0.1), 3.1, 0.8,
                                    boxstyle="round,pad=0.05,rounding_size=0.1",
                                    facecolor="#eef7f0" if ok else "#fde2e2",
                                    edgecolor="#2e7d32" if ok else "#c53030", lw=1.0))
        ax.text(10.15, y + 0.5, f"本仓：{have[nm]}", ha="center", va="center", fontsize=9.6,
                color="#2e7d32" if ok else "#c53030")
    ax.text(0.4, 0.35, "图 17-1　四个尺度：只有两个尺度在本书的档案里有栏　（个人 6 栏；国家 2 栏；学派、机构 0 栏）　等级 C",
            fontsize=9.2, color="#555")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig17_1.png")
    plt.savefig(out, dpi=200); plt.close(fig); print("saved", out)


def fig18_1():
    """图 18-1　左：作者四栏点数（手册 §9.1）；右：一条越界记录的四个必填字段。"""
    from matplotlib.patches import FancyBboxPatch
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.4, 5.0), dpi=160,
                                 gridspec_kw={"width_ratios": [1, 1.1]})
    bars = [("边界 3\n以势压人", 3, "高"), ("边界 4\n代价转嫁", 2, "中"),
            ("边界 1\n不可证伪", 1, "低")]
    a1.bar([0, 1, 2], [b[1] for b in bars], color=["#c53030", "#dd6b20", "#38a169"],
           width=.6, edgecolor="black", linewidth=.6)
    for i, (nm, v, lab) in enumerate(bars):
        a1.text(i, v + .08, lab, ha="center", fontsize=11)
    a1.bar([3], [1.0], color="#cbd5e0", width=.6, hatch="///", edgecolor="#555", linewidth=.6)
    a1.text(3, 1.08, "待定", ha="center", fontsize=11)
    a1.set_xticks(range(4))
    a1.set_xticklabels([b[0] for b in bars] + ["边界 2\n根基击穿\n仍死守"], fontsize=8.2)
    a1.set_ylabel("点数（高／中／低／待定）", fontsize=9.4)
    a1.set_ylim(0, 3.8)
    a1.set_title("左　作者四栏点数（手册 §9.1 原文）", fontsize=10.4)
    a1.grid(alpha=.15, ls=":", axis="y")
    a2.axis("off"); a2.set_xlim(0, 10); a2.set_ylim(0, 6.4)
    fields = [("① 定规者", "谁定那条判据／动用位置（force／harm）"),
              ("② 承受者", "账落在谁身上（失去什么、哪一年）"),
              ("③ 五类位置", "定规／承受／执行／受益／在场"),
              ("④ 回归条件", "什么条件下这一点不再成立")]
    for i, (h1, h2) in enumerate(fields):
        y = 4.9 - i * 1.35
        a2.add_patch(FancyBboxPatch((0.3, y), 9.2, 1.05, boxstyle="round,pad=0.05,rounding_size=0.1",
                                    facecolor="#faf6ec", edgecolor="#b8862f", lw=1.0))
        a2.text(0.7, y + 0.66, h1, fontsize=10.4, color="#7a5a1e")
        a2.text(0.7, y + 0.28, h2, fontsize=9.2, color="#333")
    a2.text(0.3, 0.15, "右　一条越界记录的四个必填字段（★规则：只标某年某文某段论证，不标这个人；必带回归条件；只追加）",
            fontsize=8.8, color="#555")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig18_1.png")
    plt.savefig(out, dpi=200); plt.close(fig); print("saved", out)


def fig19_1():
    """图 19-1　左：788 行的奖项结构（旧口径可复算）；右：硬国家奖 25 人（14 同行奖=0／11 同行奖>0）+ 全样本基线 43.7%。"""
    import json as _json
    import csv as _csv
    d = _json.load(open(os.path.join(ROOT, "data", "pool_v2.json"), encoding="utf-8"))
    aw = [x for x in d if x.get("n_awards", 0) > 0]
    both = sum(1 for x in aw if x.get("n_top", 0) > 0 or x.get("n_member", 0) > 0)
    none = sum(1 for x in aw if x.get("n_top", 0) == 0 and x.get("n_member", 0) == 0)
    noa = len(d) - len(aw)
    clean = list(_csv.DictReader(open(os.path.join(ROOT, "data", "pool_v2_awards_clean.csv"), encoding="utf-8-sig")))
    n_hard = len(clean)
    n_nopeer = sum(1 for r in clean if int(r["n_peer"]) == 0)
    n_peer = n_hard - n_nopeer
    AW = list(_csv.DictReader(open(os.path.join(ROOT, "data", "pool_v2_awards.csv"), encoding="utf-8-sig")))
    ded = {}
    for r in AW:
        ded.setdefault(r["title"], r)
    base = sum(1 for r in ded.values() if int(r["n_peer"]) == 0) / len(ded) * 100
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.4, 5.0), dpi=160,
                                 gridspec_kw={"width_ratios": [1.1, 1]})
    labs = ["有奖且同行认可在场", "有奖而同行认可缺位", "无奖"]
    vals = [both, none, noa]
    cols = ["#38a169", "#c53030", "#cbd5e0"]
    a1.bar(range(3), vals, color=cols, width=.62, edgecolor="black", linewidth=.6)
    for i, v in enumerate(vals):
        a1.text(i, v + 8, f"{v}", ha="center", fontsize=10.5)
    a1.set_xticks(range(3)); a1.set_xticklabels(labs, fontsize=8.8)
    a1.set_ylabel("人数", fontsize=9.5); a1.set_ylim(0, 700)
    a1.set_title("左　788 行的奖项结构（旧口径：任何奖，pool_v2.json 复算，B）\n有奖 679 人中 597 人同行认可在场", fontsize=9.8)
    a1.grid(alpha=.15, ls=":", axis="y")
    a2.bar([0, 1], [n_nopeer, n_peer], color=["#c53030", "#38a169"], width=.6,
           edgecolor="black", linewidth=.6)
    a2.text(0, n_nopeer + .25, f"{n_nopeer}（{n_nopeer/n_hard*100:.0f}%）", ha="center", fontsize=10)
    a2.text(1, n_peer + .25, f"{n_peer}（{n_peer/n_hard*100:.0f}%）", ha="center", fontsize=10)
    a2.axhline(base / 100 * n_hard, color="#555", ls="--", lw=1.2)
    a2.text(1.42, base / 100 * n_hard, f"全样本基线 {base:.1f}%", fontsize=8.6, color="#555", va="bottom")
    a2.set_xticks([0, 1])
    a2.set_xticklabels(["同行奖 = 0\n（含李森科·米丘林）", "同行奖 > 0\n（柯尔莫哥洛夫·萨哈罗夫·\n卡皮察等）"], fontsize=8.2)
    a2.set_ylabel("人数", fontsize=9.5); a2.set_ylim(0, n_hard * 0.85)
    a2.set_title(f"右　硬国家奖 {n_hard} 人（新口径 n_hard，去重 728 人，B）", fontsize=9.8)
    a2.grid(alpha=.15, ls=":", axis="y")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig19_1.png")
    plt.savefig(out, dpi=200); plt.close(fig); print("saved", out)


def fig20_1():
    """图 20-1　左：全表 × 22 列的有值计数；右：本仓仍没有的六栏。"""
    rows = _cases()
    cols = list(rows[0].keys())
    EMPTY = {"", "待核", "无", "未计", "—", "未定"}

    def cnt_of(c):
        return sum(1 for r in rows if str(r[c]).strip() not in EMPTY)

    cnt = {c: cnt_of(c) for c in cols}
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 5.6), dpi=160,
                                 gridspec_kw={"width_ratios": [1.25, 1]})
    order = sorted(cols, key=lambda c: cnt[c])
    a1.barh(range(len(order)), [cnt[c] for c in order],
            color=["#c53030" if cnt[c] < len(rows) else "#2b6cb0" for c in order],
            edgecolor="black", linewidth=.5)
    a1.set_yticks(range(len(order)))
    a1.set_yticklabels(order, fontsize=7.2)
    for i, c in enumerate(order):
        a1.text(cnt[c] + 0.6, i, f"{cnt[c]}", va="center", fontsize=7.2)
    a1.set_xlim(0, len(rows) + 7)
    a1.set_xlabel(f"有值行数（{len(rows)} 行）", fontsize=9.4)
    a1.set_title(f"左　{len(cols)} 列的有值计数：红＝不满\n"
                 f"（exit {cnt['exit']}、exo_type {cnt['exo_type']}、quote_self {cnt['quote_self']}、"
                 f"quote_other {cnt['quote_other']}；A_out {cnt['A_out']}、be_years {cnt['be_years']}、"
                 f"n_successor {cnt['n_successor']}；cap {cnt['cap']} 但全为 0）", fontsize=9.4)
    a1.grid(alpha=.15, ls=":", axis="x")
    miss = ["学区", "学派开放度", "异常次数", "独立复现", "代价承担方", "跨年代教科书位置"]
    a2.barh(range(len(miss)), [0] * len(miss), color="#cbd5e0", edgecolor="#333", linewidth=.6)
    a2.set_yticks(range(len(miss)))
    a2.set_yticklabels(miss, fontsize=8.6)
    for i, _ in enumerate(miss):
        a2.text(0.15, i, "0（本仓无此栏）", va="center", fontsize=8.4, color="#c53030")
    a2.set_xlim(0, len(rows) + 2)
    a2.set_xlabel("有值行数", fontsize=9.4)
    a2.set_title("右　六项缺栏：一栏也没有\n（原九项：A_out／后继出发人数／边的时点已补，C）", fontsize=9.6)
    a2.grid(alpha=.15, ls=":", axis="x")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig20_1.png")
    plt.savefig(out, dpi=200); plt.close(fig); print("saved", out)


# ---------------------------------------------------------------- 图 21-1 ~ 24-1

def fig21_1():
    """图 21-1　左：五十六条否证线 28×2 的三档落位；右：按部分的条数（实数，可复算）。"""
    RED = {("12", "B"), ("16", "B"), ("17", "A"), ("17", "B"), ("22", "B"), ("23", "B")}
    AMBER = {("14", "B"), ("19", "A"), ("27", "A"), ("28", "A"), ("28", "B")}
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(14.4, 5.6), dpi=160,
                                 gridspec_kw={"width_ratios": [3.4, 1]})
    for i in range(28):
        ch = str(i + 1)
        for j, sfx in enumerate(("A", "B")):
            k = (ch, sfx)
            if k in RED:
                fc, ec, tc = "#fde2e2", "#c53030", "#8b0000"
            elif k in AMBER:
                fc, ec, tc = "#fff6d6", "#b8862f", "#7a5a12"
            else:
                fc, ec, tc = "#e8eef5", "#8aa0b8", "#1a365d"
            ax.add_patch(plt.Rectangle((i - .44, 1 - j - .38), .88, .76,
                                       facecolor=fc, edgecolor=ec, lw=.9))
            ax.text(i, 1 - j, f"{ch}-{sfx}", ha="center", va="center", fontsize=6.0, color=tc)
    ax.set_xlim(-0.7, 27.7); ax.set_ylim(-0.75, 1.75)
    ax.set_xticks(range(28))
    ax.set_xticklabels([str(i + 1) for i in range(28)], fontsize=6.8)
    ax.set_yticks([1, 0]); ax.set_yticklabels(["A 线", "B 线"], fontsize=9)
    ax.set_xlabel("章", fontsize=9.5)
    ax.set_title("图 21-1　五十六条否证线：28 章 × 2 条\n灰＝可执行 45；浅黄＝半可执行 5（14-B、19-A、27-A、28-A、28-B）；红＝因缺栏不可执行 6",
                 fontsize=9.6)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(length=0)

    # 右幅：按部分的实数（由上面的分类直接点算，可复算）
    parts = [("一\n1–3 章", 1, 3), ("二\n4–6 章", 4, 6), ("三\n7–11 章", 7, 11),
             ("四\n12–15 章", 12, 15), ("五\n16–20 章", 16, 20), ("六\n21–24 章", 21, 24),
             ("七\n25–28 章", 25, 28)]
    ys = range(len(parts))
    ex, am, no = [], [], []
    for _, a, b in parts:
        c1 = c2 = c3 = 0
        for c in range(a, b + 1):
            for s in ("A", "B"):
                k = (str(c), s)
                if k in RED:
                    c3 += 1
                elif k in AMBER:
                    c2 += 1
                else:
                    c1 += 1
        ex.append(c1); am.append(c2); no.append(c3)
    bx.barh(list(ys), ex, color="#cbd5e0", edgecolor="#555", label="可执行")
    bx.barh(list(ys), am, left=ex, color="#f6e3a1", edgecolor="#555", label="半可执行")
    bx.barh(list(ys), no, left=[a + b for a, b in zip(ex, am)], color="#f0a8a8", edgecolor="#555", label="不可执行")
    for i in ys:
        bx.text(ex[i] + am[i] + no[i] + 0.2, i, f"{ex[i]}/{am[i]}/{no[i]}", va="center", fontsize=7.6)
    bx.set_yticks(list(ys)); bx.set_yticklabels([p[0] for p in parts], fontsize=7.8)
    bx.invert_yaxis()
    bx.set_xlim(0, 15)
    bx.set_xlabel("条数（实/半/不可）", fontsize=8.8)
    bx.set_title("右　按部分：实数点算", fontsize=9.6)
    bx.legend(fontsize=7, loc="lower right", frameon=False)
    bx.grid(alpha=.15, ls=":", axis="x")
    plt.tight_layout()
    out = os.path.join(ROOT, "assets", "charts", "fig21_1.png")
    plt.savefig(out, dpi=200); plt.close(fig); print("saved", out)


def fig22_1():
    """图 22-1　四种干预各改哪一个变量：四格实数（data/cases_all.csv，复算得）。"""
    rows = _cases()
    n = len(rows)
    cc = collections.Counter
    be = cc(int(r["be"]) for r in rows)
    seal = cc(int(r["seal"]) for r in rows)
    duty = cc(int(r["duty"]) for r in rows)
    fh = cc((int(r["force"]), int(r["harm"])) for r in rows)
    d2 = [r for r in rows if int(r["duty"]) == 2]
    d2s = sum(1 for r in d2 if int(r["seal"]) >= 1)

    fig, axes = plt.subplots(2, 2, figsize=(12.4, 7.0), dpi=160)
    (a, b), (c, d) = axes

    ks = sorted(be)
    a.bar(ks, [be[k] for k in ks], color="#2b6cb0", edgecolor="black", linewidth=.5)
    for k in ks:
        a.text(k, be[k] + 0.4, str(be[k]), ha="center", fontsize=8)
    a.set_title("① 延迟专业化 → be（开边事件数）　n=%d 行" % n, fontsize=10)
    a.set_xlabel("be", fontsize=9); a.set_ylabel("行数", fontsize=9)
    a.set_ylim(0, max(be.values()) + 4)

    ks = sorted(seal)
    b.bar(ks, [seal[k] for k in ks], color=["#8aa0b8", "#dd6b20", "#c53030"][:len(ks)],
          edgecolor="black", linewidth=.5)
    for k in ks:
        b.text(k, seal[k] + 0.6, str(seal[k]), ha="center", fontsize=8)
    b.set_xticks(ks); b.set_xticklabels(["0 未封", "1 单边", "2 元封边"][:len(ks)], fontsize=8.5)
    b.set_title("seal（认不认，0/1/2）　seal≥1 共 %d 行；④ 体面退场也改不到这一栏" % sum(v for k, v in seal.items() if k >= 1), fontsize=10)
    b.set_ylabel("行数", fontsize=9); b.set_ylim(0, max(seal.values()) + 8)

    fh_keys = [(0, 0), (1, 0), (0, 1), (1, 1)]
    c.bar(range(4), [fh.get(k, 0) for k in fh_keys], color="#2e7d32", edgecolor="black", linewidth=.5)
    for i, k in enumerate(fh_keys):
        c.text(i, fh.get(k, 0) + 0.6, str(fh.get(k, 0)), ha="center", fontsize=8)
    c.set_xticks(range(4))
    c.set_xticklabels(["force0\nharm0", "force1\nharm0", "force0\nharm1", "force1\nharm1"], fontsize=8)
    c.set_title("force × harm（2×2）　② 资助人而非项目动的是机构，不动这两栏", fontsize=10)
    c.set_ylabel("行数", fontsize=9); c.set_ylim(0, max(fh.values()) + 8)

    kd = sorted(duty)
    d.bar(kd, [duty[k] for k in kd], color="#805ad5", edgecolor="black", linewidth=.5)
    for k in kd:
        d.text(k, duty[k] + 0.6, str(duty[k]), ha="center", fontsize=8)
    d.set_xticks(kd); d.set_xticklabels(["0 无", "1 生活型", "2 权力型"][:len(kd)], fontsize=8.5)
    d.set_title("duty（俗务）　duty=2 八行里 %d 行 seal≥1（%d/%d）　③ 抽签制改的是排序" % (d2s, d2s, len(d2)), fontsize=10)
    d.set_ylabel("行数", fontsize=9); d.set_ylim(0, max(duty.values()) + 6)

    fig.suptitle("图 22-1　四种干预各改哪一个变量：四格实数（第一格 be、第三格 force×harm 可被执行；seal 那一格无一命中）",
                 fontsize=11)
    fig.text(0.5, 0.005, "数据 data/cases_all.csv（n=60）复算；分类为构造（C），四格读数为 A（可复算）。",
             ha="center", fontsize=8.4, color="#555")
    plt.tight_layout(rect=(0, 0.03, 1, 0.97))
    out = os.path.join(ROOT, "assets", "charts", "fig22_1.png")
    plt.savefig(out, dpi=200); plt.close(fig); print("saved", out)


def fig23_1():
    """图 23-1　慎独的三层：用 seal/force/harm 三栏把十四行封边者分开（实数）。"""
    rows = _cases()
    sealed = [r for r in rows if int(r["seal"]) >= 1]
    f0 = [r for r in sealed if int(r["force"]) == 0]
    f1 = [r for r in sealed if int(r["force"]) == 1]
    fig, (a, b) = plt.subplots(1, 2, figsize=(12.8, 5.2), dpi=160,
                               gridspec_kw={"width_ratios": [1, 1.5]})
    a.bar([0, 1], [len(f0), len(f1)], color=["#2b6cb0", "#c53030"],
          edgecolor="black", linewidth=.6, width=.6)
    a.text(0, len(f0) + 0.2, str(len(f0)), ha="center", fontsize=11)
    a.text(1, len(f1) + 0.2, str(len(f1)), ha="center", fontsize=11)
    a.set_xticks([0, 1])
    a.set_xticklabels(["force=0、harm=0\n层一＋层二（账落自己／那条边）",
                       "force=1、harm=1\n层三（账落别人）"], fontsize=8.6)
    a.set_ylabel("行数（seal≥1 共 %d 行）" % len(sealed), fontsize=9)
    a.set_ylim(0, max(len(f0), len(f1)) + 2)
    a.set_title("左　三层在数据上是两栏", fontsize=10)
    a.grid(alpha=.15, ls=":", axis="y")

    b.axis("off")
    b.set_xlim(0, 1); b.set_ylim(0, 1)
    b.text(0.0, 0.94, "force=0、harm=0（%d 行）" % len(f0), fontsize=9.6, color="#1a365d")
    b.text(0.02, 0.83, "　".join(r["name"].split()[0] for r in f0), fontsize=9.2)
    b.text(0.0, 0.66, "force=1、harm=1（%d 行）" % len(f1), fontsize=9.6, color="#8b0000")
    b.text(0.02, 0.55, "　".join(r["name"].split()[0] for r in f1), fontsize=9.2)
    b.text(0.0, 0.36,
           "层一（真信）与层二（时代遗憾）在数据上同栏：\n"
           "两栏都是 seal≥1、force=0、harm=0。\n"
           "两者之分靠「有声望而不用位置」这一栏——\n"
           "本仓无此栏（附录 F G-2／G-3）。\n"
           "层三那一栏另有 force=1 而 seal=0 的两行（爱迪生、牛顿），\n"
           "不在本图：它们不入六类，落在边界。", fontsize=8.8, color="#333", va="top")
    b.set_title("右　十四行的行名", fontsize=10)

    fig.suptitle("图 23-1　慎独的三层：用 seal／force／harm 三栏把十四行封边者分开（实数，可复算）", fontsize=11)
    fig.text(0.5, 0.01, "数据 data/cases_all.csv（n=60）复算，读数为 A；三层之分为本书构造（C）。",
             ha="center", fontsize=8.4, color="#555")
    plt.tight_layout(rect=(0, 0.04, 1, 0.95))
    out = os.path.join(ROOT, "assets", "charts", "fig23_1.png")
    plt.savefig(out, dpi=200); plt.close(fig); print("saved", out)


def fig24_1():
    """图 24-1　能交出去的三个交接面：本书自己的实物与实数（从 source/ 与 data/ 复算）。"""
    import re
    rows = _cases()
    def count(pattern, files):
        n = 0
        for f in files:
            n += len(re.findall(pattern, open(f, encoding="utf-8").read()))
        return n
    srcs = sorted(glob.glob(os.path.join(ROOT, "source", "*.html")))
    chs = [f for f in srcs if re.search(r"ch\d+\.html$", f)]
    n_sec = sum(len(re.findall(r"<h3[^>]*>\s*\d+\.\d+", open(f, encoding="utf-8").read())) for f in chs)
    n_tab = sum(len(re.findall(r'<caption class="cap">', open(f, encoding="utf-8").read())) for f in srcs)
    n_fig = len(set(re.findall(r"图\s*(\d+-\d+)", "".join(open(f, encoding="utf-8").read() for f in srcs))))
    n_line = len({m for f in chs for m in re.findall(r"否证线\s*(\d+-[AB])", open(f, encoding="utf-8").read())})
    items = [
        ("章", len(chs)), ("节", n_sec), ("表", n_tab), ("图", n_fig),
        ("否证线", n_line), ("档案行", len(rows)),
        ("档案栏", len(rows[0].keys())), ("自我更正（《编码手册》§10）", 14),
        ("残差（§8）", 3),
    ]
    labels = [a for a, _ in items]
    vals = [b for _, b in items]
    fig, ax = plt.subplots(figsize=(11.4, 5.6), dpi=160)
    y = range(len(items))
    ax.barh(list(y), vals, color="#2b6cb0", edgecolor="black", linewidth=.5)
    for i, v in enumerate(vals):
        ax.text(v + 1.2, i, str(v), va="center", fontsize=9)
    ax.set_yticks(list(y)); ax.set_yticklabels(labels, fontsize=9)
    ax.invert_yaxis()
    ax.set_xlim(0, max(vals) + 24)
    ax.set_xlabel("件数（逐项可复算）", fontsize=9.5)
    ax.set_title("图 24-1　能交出去的东西：本书自己的实物与实数\n"
                 "留过程（桑格 35 本笔记，1944–1983，A）· 留否证线（56 条：45 可执行／5 半／6 不可执行）· 留回归条件（附录 F：五种）",
                 fontsize=10.2)
    ax.grid(alpha=.15, ls=":", axis="x")
    fig.text(0.5, 0.01, "复算：章／节／表／图／否证线由 source/ 点算；档案行与栏由 data/cases_all.csv 点算（A）；"
             "「三件交接物」的划分为本书构造（C）。", ha="center", fontsize=8.2, color="#555")
    plt.tight_layout(rect=(0, 0.04, 1, 1))
    out = os.path.join(ROOT, "assets", "charts", "fig24_1.png")
    plt.savefig(out, dpi=200); plt.close(fig); print("saved", out)


# ------------------------------------------------------------------ 第七部（ch25–ch28）四图

def _works():
    return list(csv.DictReader(open(os.path.join(ROOT, "data", "works.csv"), encoding="utf-8")))


def _year_of(era):
    """把 era 字段粗转成公元年（只用于排时间轴，C：示意）。"""
    s = era.replace("—", "-").replace("–", "-").strip()
    if "前" in s:
        digits = "".join(ch for ch in s.split("前")[1] if ch.isdigit())
        if "世纪" in s:
            c = int(digits[:1]) if digits else 6
            return -(c * 100)
        return -int(digits or 500)
    if "世纪" in s:
        d = "".join(ch for ch in s if ch.isdigit())
        c = int(d[:2]) if len(d) >= 2 else int(d or 10)
        return c * 100 - 50
    head = s.split("-")[0]
    d = "".join(ch for ch in head if ch.isdigit())
    if not d:
        return 1900
    return int(d[:4])


def fig25_1():
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.6), dpi=160,
                                   gridspec_kw={"width_ratios": [1.25, 1]})
    # 左：七区阶梯（自上而下 S0→S5）
    zones = [
        ("S0　真空球形鸡", "怎么切都一样", "#718096"),
        ("S1　上界（统计力学）", "κ>1 · 容量击穿", "#2b6cb0"),
        ("S2　选择", "σ>1（约定区）", "#38a169"),
        ("S3　反身", "ρ>1、θ≤θ*", "#d69e2e"),
        ("S4a　反馈迟滞", "ρ>1、θ>θ*、A=0（可互换）", "#dd6b20"),
        ("S4b　锁定迟滞", "ρ>1、θ>θ*、A=1（不可互换）", "#dd6b20"),
        ("S5　下界（文学／美学）", "M=1 · 并列 · 无共同量度", "#c53030"),
    ]
    n = len(zones)
    for i, (name, sig, col) in enumerate(zones):
        y = n - 1 - i
        ax.add_patch(plt.Rectangle((0.06, y - 0.34), 0.80, 0.68, fc="#f7fafc",
                                   ec=col, lw=1.6))
        ax.text(0.09, y + 0.12, name, fontsize=9.6, fontweight="bold", va="center")
        ax.text(0.09, y - 0.18, sig, fontsize=8.0, va="center", color="#4a5568")
    ax.annotate("上界", xy=(0.02, n - 1.7), xytext=(0.02, n - 1.7), fontsize=8.6,
                color="#2b6cb0", ha="center", va="center")
    ax.annotate("下界", xy=(0.02, 0.2), xytext=(0.02, 0.2), fontsize=8.6,
                color="#c53030", ha="center", va="center")
    ax.text(0.5, -0.95, "本书四站：人层封边 seal（第8—10章）→ 共同体守墓·Δt（第12—14章）\n"
                        "→ 作品层范本 canon（第26—27章）→ 下界 S5 并列（第25章）",
            fontsize=8.2, ha="center", color="#2d3748")
    ax.text(0.5, -1.55, "上下是可不可比，不是高低（《真空球》第3章 §3.1–3.2）",
            fontsize=7.8, ha="center", color="#555")
    ax.set_xlim(0, 0.94); ax.set_ylim(-1.9, n - 0.2); ax.axis("off")
    ax.set_title("左：七区的阶梯（《真空球》§2.3／第3章）", fontsize=9.6)

    # 右：六分量 → 六核心（表 25.2 的图）
    pairs = [("Π　切法", "看见", "S"), ("K　容量与预算", "记住", "S"),
             ("T　时间算子", "跟上", "S"), ("π　选择压力", "选择", "S"),
             ("M　语义层", "讲述", "S"), ("R　反身映射", "临界", "C")]
    for i, (left, right, src) in enumerate(pairs):
        y = len(pairs) - 1 - i
        col = "#c53030" if src == "C" else "#2b6cb0"
        ax2.text(0.02, y, left, fontsize=9.2, va="center")
        ax2.annotate("", xy=(0.42, y), xytext=(0.31, y),
                     arrowprops=dict(arrowstyle="->", color=col, lw=1.6))
        ax2.text(0.46, y, right, fontsize=10.6, va="center", fontweight="bold", color=col)
        ax2.text(0.70, y, ("基模型 S" if src == "S" else "本书构造 C"), fontsize=7.6,
                 va="center", color="#555")
    ax2.text(0.02, -1.05, "去掉 X（可观察状态）后剩六个分量；对应为本书读法（C）。\n"
                          "前五对可回查《真空球》THEORY §1；第六对（临界—R）是本书构造，不写成定理。",
             fontsize=7.8, color="#444")
    ax2.set_xlim(0, 1); ax2.set_ylim(-1.5, len(pairs) - 0.2); ax2.axis("off")
    ax2.set_title("右：六分量 → 六核心（表 25.2）", fontsize=9.6)

    fig.text(0.5, 0.01, "等级：左幅为《真空球》原文（B／C，转引）；右幅前五对为转引（C，本书读法），第六对为本书构造（C）。",
             ha="center", fontsize=8.0, color="#555")
    plt.tight_layout(rect=(0, 0.04, 1, 1))
    out = os.path.join(ROOT, "assets", "charts", "fig25_1.png")
    plt.savefig(out, dpi=200); plt.close(fig); print("saved", out)


def _timeline(ax, rows, title):
    cmap = {"0": "#38a169", "1": "#dd6b20", "2": "#c53030"}
    for r in rows:
        x = _year_of(r["era"])
        y = int(r["be"]) + (0.12 if r["canon"] == "2" else 0)
        ax.scatter(x, y, s=46 + 60 * int(r["canon"]), c=cmap[r["canon"]],
                   edgecolors="black", linewidths=.5, alpha=.9, zorder=3)
        ax.annotate(r["work"], (x, y), fontsize=6.4, xytext=(3, 3),
                    textcoords="offset points", color="#2d3748")
    ax.set_xlabel("公元年（粗转，仅排先后，C）", fontsize=8.6)
    ax.set_ylabel("作品层开边 be（C）", fontsize=8.6)
    ax.set_yticks([0, 1, 2]); ax.set_ylim(-0.4, 2.75)
    ax.grid(alpha=.18, ls=":", axis="both")
    ax.set_title(title, fontsize=9.6)


def fig26_1():
    rows = [r for r in _works() if r["line"] == "中"]
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.4), dpi=160,
                                   gridspec_kw={"width_ratios": [1.7, 1]})
    _timeline(ax, rows, "左：中国线十四件（作品层编码，data/works.csv，C；事实 B）")
    from collections import Counter
    c = Counter(r["canon"] for r in rows)
    labs = ["canon=0\n未定本", "canon=1\n成范本", "canon=2\n唯一格式"]
    vals = [c.get("0", 0), c.get("1", 0), c.get("2", 0)]
    cols = ["#38a169", "#dd6b20", "#c53030"]
    ax2.bar(labs, vals, color=cols, edgecolor="black", linewidth=.5)
    for i, v in enumerate(vals):
        ax2.text(i, v + 0.1, str(v), ha="center", fontsize=9)
    ax2.set_ylabel("件数", fontsize=8.6)
    ax2.set_title("右：十四件的作品层封边（canon）", fontsize=9.6)
    ax2.grid(alpha=.15, ls=":", axis="y")
    fig.text(0.5, 0.01, "等级：作品层编码为本书构造（C，人工判）；每件事实为可核记录（B）。十四件只作类型示例，不作抽样。",
             ha="center", fontsize=8.0, color="#555")
    plt.tight_layout(rect=(0, 0.04, 1, 1))
    out = os.path.join(ROOT, "assets", "charts", "fig26_1.png")
    plt.savefig(out, dpi=200); plt.close(fig); print("saved", out)


def fig27_1():
    rows = [r for r in _works() if r["line"] in ("西", "类型", "合流")]
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.4), dpi=160,
                                   gridspec_kw={"width_ratios": [1.7, 1]})
    _timeline(ax, rows, "左：西方线二十件＋类型八件＋合流四件（data/works.csv，C；事实 B）")
    from collections import Counter
    groups = [("西", "#2b6cb0"), ("类型", "#805ad5"), ("合流", "#718096")]
    bottoms = [0, 0, 0]
    keys = ["0", "1", "2"]
    for gi, (ln, _) in enumerate(groups):
        c = Counter(r["canon"] for r in rows if r["line"] == ln)
        for k, col in zip(keys, ["#38a169", "#dd6b20", "#c53030"]):
            ax2.bar(gi, c.get(k, 0), bottom=bottoms[gi], color=col,
                    edgecolor="black", linewidth=.4, label=k if gi == 0 else None)
            bottoms[gi] += c.get(k, 0)
    ax2.set_xticks(range(3)); ax2.set_xticklabels(["西 20", "类型 8", "合流 4"], fontsize=8.8)
    ax2.set_ylabel("件数", fontsize=8.6)
    ax2.legend(title="canon", fontsize=7.4, title_fontsize=7.6)
    ax2.set_title("右：三条线各自的作品层封边", fontsize=9.6)
    ax2.grid(alpha=.15, ls=":", axis="y")
    fig.text(0.5, 0.01, "等级：作品层编码为本书构造（C，人工判）；每件事实为可核记录（B）。三线只作类型示例，不作抽样。",
             ha="center", fontsize=8.0, color="#555")
    plt.tight_layout(rect=(0, 0.04, 1, 1))
    out = os.path.join(ROOT, "assets", "charts", "fig27_1.png")
    plt.savefig(out, dpi=200); plt.close(fig); print("saved", out)


def fig28_1():
    fig, ax = plt.subplots(figsize=(12.2, 5.8), dpi=160)
    ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
    # 三阶段环
    stage = ["一、旧范式固化\n余威犹在", "二、后起之秀\n漫长抗争（中间相）", "三、权威消亡\n新派全盛", "四、新派也\n开始固化"]
    pos = [(1.4, 4.4), (4.2, 4.9), (7.0, 4.4), (8.9, 2.4)]
    for i, ((x, y), lab) in enumerate(zip(pos, stage)):
        ax.text(x, y, lab, fontsize=9.2, ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.45", fc="#edf2f7", ec="#4a5568", lw=1))
    arrows = [((2.4, 4.65), (3.3, 4.8)), ((5.4, 4.8), (6.0, 4.65)),
              ((7.6, 4.0), (8.6, 3.1))]
    for a, b in arrows:
        ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="->", color="#4a5568", lw=1.4))
    ax.text(9.05, 3.55, "循环 ↓ 回到第一格", fontsize=8.0, color="#555")

    # 两临界点
    ax.annotate("", xy=(1.3, 2.2), xytext=(1.3, 3.6), arrowprops=dict(arrowstyle="->", color="#c53030", lw=1.4))
    ax.text(1.5, 2.85, "β1：临界点一（旧范式开始松动）", fontsize=8.4, color="#c53030")
    ax.annotate("", xy=(6.4, 2.2), xytext=(6.4, 3.6), arrowprops=dict(arrowstyle="->", color="#c53030", lw=1.4))
    ax.text(6.6, 2.85, "β2：临界点二（新派全盛）", fontsize=8.4, color="#c53030")
    ax.plot([1.3, 6.4], [2.2, 2.2], color="#c53030", lw=2)
    ax.text(3.85, 1.85, "中间相：一段，不是一个点（β2/β1 = λ_n/λ_2，命题 18.1）",
            fontsize=9.0, ha="center", color="#c53030")

    # 六量×一序
    ax.text(0.3, 0.95, "六量（基模型六分量 → 六核心）：Π 看见｜K 记住｜T 跟上｜π 选择｜M 讲述｜R 临界",
            fontsize=8.8, color="#2d3748")
    ax.text(0.3, 0.45, "一序（《守墓》给的是序，不是给六量分三维）：真 → 善 → 美　（同一把尺在三个时间尺度上的读数）",
            fontsize=8.8, color="#2d3748")
    ax.text(0.3, 5.55, "图：两临界点之间的一段 · 三阶段循环 · 六量 × 一序（本书构造 C，不写成定理）",
            fontsize=9.4, fontweight="bold")
    out = os.path.join(ROOT, "assets", "charts", "fig28_1.png")
    plt.savefig(out, dpi=200); plt.close(fig); print("saved", out)


if __name__ == "__main__":
    fig02_1()
    fig03_1()
    fig04_1()
    fig05_1()
    fig06_1()
    fig07_1()
    fig08_1()
    fig09_1()
    fig10_1()
    fig11_1()
    fig12_1()
    fig13_1()
    fig14_1()
    fig15_1()
    fig16_1()
    fig17_1()
    fig18_1()
    fig19_1()
    fig20_1()
    fig21_1()
    fig22_1()
    fig23_1()
    fig24_1()
    fig25_1()
    fig26_1()
    fig27_1()
    fig28_1()
