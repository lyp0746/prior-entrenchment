# 守墓

《守墓：先验固化与真善美的排序》 / *Grave-Keeping: Prior Entrenchment and the Order of Truth, Goodness, and Beauty*

作者：李毅芃｜版本：2026-12-14｜许可：CC BY 4.0（见 `LICENSE`）

> 本仓属作者同一母题的系列之外的一册，尚未并入合集。系列件数、页数与 DOI 以
> `_zenodo/registry.json` 与 `release/MANIFEST.txt` 为准——**正文与说明里不写死这些数**。

---

## 1 这本书做什么

年龄不是解释项，只是先验固化的代理。本书把「科学是年轻人的游戏」拆成可核的机制：
**强先验 · 单峰 · 封边 · 退场**。

- 核心判据一条：**行动集是否扩张**（别人能不能做以前做不到的事）。
- 核心因变量一个：**退场方式**（六类：开边·终身／开边·收尾／越界·孤立／封边·沉默／单边封边·假性高原／元封边·长尾）。
- 核心命题两句：**单峰不致命，封边才致命**；**权力不是封边的原因，权力是封边之后仍能看上去在产出的原因**。
- 排序：**真 → 善 → 美**，顺序不可调换。

结论强度不超过证据强度：**A** 一手可核／**B** 稳定公开估计／**C** 稀疏·构造·思辨。
不报比例（六十例是类型表不是抽样）、不报 p 值、不报检验量、不做因果断言。

## 2 书的结构

六部分二十四章（章号与节号已冻结，改动只在重排窗口内整体做）：

| 部分 | 章 | 写什么 |
|---|---|---|
| 一　问题：年龄只是代理 | 1–3 | 年龄是代理；峰与边分开；取法与残差 |
| 二　排序：真导出善，善导出美 | 4–6 | 真（面对现实）；善（交出去的手）；美（时间留下的秩序） |
| 三　个人：封边 | 7–11 | 强先验；单边封边（seal=1）；元封边（seal=2）；六种走法；本领缺失那一格不该由尺子量 |
| 四　共同体：守墓 | 12–15 | 守墓的三个装置；三个 Δt；评价体系；断代（exo_type=A） |
| 五　权力：越界图谱 | 16–19、20 | 定义权与账单；四个尺度；越界图谱（作者本人在图上）；禁区；空格 |
| 六　可见性：干预与慎独 | 21–24 | 否证与残差；四种干预；慎独；火光 |

- 每章八段：主提问框 → 场景 → 导论 → 机制 → 表／图 → 反例 → 本章小结 → 一句话带走。
- 前置四件（题记、导论、术语与符号、路线图）；附录 A–F 六件（判据与编码手册摘要／数据与复现／自我更正台账／越界图谱名录／工具与清单／残差登记）；后置五件。
- 每章末尾写「本章否证线」；二十四章共四十八条，收成一张总表（第 21 章表 21.1）。
- 六部分各有一节「合看」（续号，放在该部分末章之末），把该部读数合起来看。
- 目录源：`source/parts.json`（章节与节标题的唯一来源）；单章源：`source/chNN.html`。

## 3 真实数据（指针，不写死计数）

| 文件 | 是什么 |
|---|---|
| `data/cases_all.csv` | 六十行手工档案，类型表非抽样；逐栏定义见 `docs/codebook.md` §2.1–§2.2 与附录 A.2 |
| `data/cases_summary.json` | 由 `analysis/cases_summary.py` 一次算出的全部计数（与正文数字对账的唯一来源） |
| `data/rows_qid.json` | 108 人计量集（`h`、`pv`、`n_awards`、`n_member`、`n_top`…） |
| `data/pool_v2.json` | 784 人分层抽样（工作领域 × 三层；只报层内） |
| `data/pool_v2_awards*.csv` | 奖项按手册 §2.1 的定义收紧后的命中表 |
| `data/dataset_n108_v2.csv` | 108 人两把尺子（v2 口径） |
| `data/rw_summary.json` | 撤稿库四分计数（不端／诚实勘误／程序说明／重叠） |
| `data/textbooks.json` | 教材清单（首版年按 C 读） |

**六十行档案的二十余栏里，有三栏是 2026-12-14 补的**：`A_out`（外行注意力，月均浏览原始数）、
`be_years`（开边事件的年份）、`n_successor`（后继出发人数）。**三栏一律 C：人工填，可复核，不许当读数用**
——「无」「未定」「未计」都是没填到，不是零。口径与取值逐条写在第 21 章 21.4、附录 A.2 与 `docs/codebook.md` §2.1。

编码手册：`docs/codebook.md`（判据、取值、编码六步、自我更正台账 §10、尚缺清单 §11）。

## 4 怎么重建

流水线：**source → build → QA → release**。任何一步失败都不进入下一步。

```bash
PY="/d/0_Code/Iris Series/.venv/Scripts/python.exe"      # .env.build 里也写了这一行

bash scripts/build.sh        # 印刷版 PDF → 电子阅读版 PDF → EPUB 3 → Markdown
bash scripts/validate.sh     # 字数断言 · 禁词 · 图链 · 节号连号 · cases_summary 与正文一致
bash scripts/release.sh      # release/：主文件 + MANIFEST.txt + SHA256SUMS
```

单步（薄壳，引擎在 `../_series/tools/bookkit/`；改版式请改引擎，不改各仓脚本）：

```bash
"$PY" build_book.py --pdf
"$PY" build_book.py --ereader --pdf
"$PY" build_epub.py
"$PY" build_markdown.py
```

全系列校阅与 EPUB 体检（在工作区根跑）：

```bash
"$PY" _series/lint/lint.py --item prior-entrenchment
"$PY" _series/tools/epub_audit.py
```

## 5 怎么复算

```bash
"$PY" analysis/add_columns.py        # 补三栏 A_out / be_years / n_successor（幂等：已有值不覆盖）
"$PY" analysis/cases_summary.py      # 主表 → data/cases_summary.json（一次算出全部计数）
"$PY" analysis/make_figures.py       # 二十四张图（PNG）重绘
```

- 换一个编码员／改一行档案：改 `data/cases_all.csv` → 跑 `cases_summary.py` → 跑 `make_figures.py` → 跑 `scripts/validate.sh`。
- `scripts/validate.sh` 会核对：章数与逐章字数、禁词五词与因果四词、图链与 PNG、节号连号并与 `parts.json` 一致、
  `cases_summary.json` 与主表现算一致、正文里的关键数字锚点还在。

## 6 纪律（写死在仓里）

1. `source/` 是唯一正文来源；`output/`、`release/` 是派生产物，永不手改。
2. 编号冻结：已发布的章号、节号、附录字母，只在重排窗口内整体改；新节用续号并登记 `parts.json`。
3. 禁止词（必然／注定／不可避免／无法消除／死路）与因果四词（导致／决定／证明／必然）零出现；不写「显著」，不报 p 值。
4. 自我更正 append-only：`docs/codebook.md` §10 与附录 C 只追加、不改旧行（左栏旧写法一律留着）。
5. 在世的六行不编退场方式；`exo_type=A` 不入六类；`cap=2` 出编码而非豁免（本样本零行）。
6. 凭据不入库：Zenodo token 放 `~/.zenodo_token` 或 `ZENODO_TOKEN`；仓库里不出现 token。

## 7 目录

```
source/        书源（chNN.html · front_* · appendix_* · back_* · parts.json · book.json）
data/          数据（档案、计量集、汇总）
analysis/      脚本（add_columns.py · cases_summary.py · make_figures.py · award_types.py）
assets/        图（charts/*.png）与样式（css/）
docs/          编码手册 codebook.md
scripts/       build.sh · validate.sh · release.sh
versions/      CHANGELOG.md（版本流水，日期即版本）
interactive/   工作台素材
校对清单.md     逐项现值与判据
```
