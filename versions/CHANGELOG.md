# 版本流水

## 2026-12-14　建仓：骨架与材料归位

- 新建 `prior-entrenchment/`（《守墓》），按书籍目录契约建：`source/`（book.json、parts.json，六部分二十四章，`written=false`）、`build_config.py`、三行薄壳 `build_{book,epub,markdown}.py`、`assets/{css,charts,svg}`、`analysis/`、`data/`、`docs/`、`scripts/`、`versions/`、`校对清单.md`。
- 材料归位：编码手册 `docs/codebook.md`（v0.1，14 节）；数据 `data/{cases12.csv, cases_all.csv(41 例), dataset_n108_v2.csv, pool_v2.json, rw.csv, rw_summary.json, textbooks.json}`。
- 首图：`assets/charts/fig01_1.png`（图 1-1 守墓相图，41 例），脚本 `analysis/make_figures.py`。
- 正文未起笔；`source/` 下各章 HTML 尚未创建。

## 2026-12-14　第一部分落笔（第 1–3 章）

- 新建 `source/ch01.html`（七十岁的突破：年龄只是代理，7,476 汉字）、`source/ch02.html`（一个峰，一条边：单峰不等于封边，枢纽章，6,651 汉字）、`source/ch03.html`（四十一张卡片：取法，7,167 汉字）。
- 三章各八节（N.1–N.8）＋本章小结＋一句话带走＋本章文献；各含反例一节、否证线写死（1-A／1-B、2-A／2-B、3-A／3-B）。
- `source/parts.json`：三章 `written=true`，补 `sections`；第一部分补 `intro`（363 字）与 `summary`（151 字）。
- 新图两张（均为 PNG，避免 EPUB 内联 SVG）：`assets/charts/fig02_1.png`（一个峰，一条边）、`assets/charts/fig03_1.png`（四十一例的体量）；`analysis/make_figures.py` 追加 `fig02_1()`、`fig03_1()`，并把图 1-1 右幅改为全表 41 例（原只画入类 25 例，与表 2.2 不符）。
- 未跑 build（其余 21 章未建）。

## 2026-12-14　改稿（第一部分）＋第二部分落笔

- **ch01 §1.4 事实错位更正**：+0.40（n=107）是全体 108 人的 `ρ(h, hon)`，原误置于「生命科学那一格」；改为两句（全体 +0.40／生命科学格 n=21 的 −0.72→−0.007）。表 1.2 首行加注「v2 重算 +0.35（n=101）」。
- **ch01 表 1.3 改为二次抽样读数**：总体 +0.19、elite −0.07、mid −0.05、edge −0.02（n=783，层 n=318/240/225）；表下加手册 §10 第 10 条说明。§1.4 正文与小结同步；ch03 §3.2／§3.6 同步（+0.20 → +0.19，并记两次漂移 ≤0.05）。
- **ch02 §2.5 标题去 `<code>`**，与其余节标题统一。
- 数据文件补回：`data/pool_v2.json`（788 行，可用 783）、`data/pool_v2_summary.csv`。
- 新增第二部分三章：`ch04.html`（真空球形鸡：真，是面对现实）、`ch05.html`（交出去的手：善）、`ch06.html`（时间留下的秩序：美）；`parts.json` 三章 `written=true`＋`sections`，第二部分补 `intro`／`summary`。
- 新图：`fig04_1.png`（784 人分层假象，二次抽样）、`fig05_1.png`（善的三条通道，构造示意）、`fig06_1.png`（顺序不可调换，构造示意）；脚本追加 `fig04_1()`／`fig05_1()`／`fig06_1()`。

## 2026-12-14　第三部分落笔（第 7–11 章）＋两处小改

- **小改 A（ch05）**：埃利昂「合写 25 篇」的等级由 A 降为 **B**（该数字出自维基传记；档案行 A 的依据是自述、获奖记录、无博士学位的履历三项）。改：表 5.1 学生行、表 5.2 第 1 行、表 5.1／5.2 的 datasrc、§5.5 等级段、§5.7 小结四案例段。
- **小改 B（ch04）**：§4.3「本书从第 1 章用到第 24 章」改为「第 24 章（未写）」，与 `parts.json` 的 `written=false` 一致。
- 新写第三部分五章：`ch07.html`（强先验：常规科学的红利与盲区）、`ch08.html`（关上一扇门：单边封边）、`ch09.html`（重画一张地图：元封边）、`ch10.html`（六种走法：退场方式，枢纽章）、`ch11.html`（不在场：领会缺失时，此格不该由尺子量）。
- `parts.json`：7–11 章 `written=true`＋`sections`（各 8 条）；第三部分补 `intro`（346 字）／`summary`（156 字）。
- 新图五张（PNG）：`fig07_1.png`（duty×seal 与 be 分布）、`fig08_1.png`（十一位封边者）、`fig09_1.png`（元封边与越界）、`fig10_1.png`（六类与边界 11 行）、`fig11_1.png`（两道闸的分流）；`analysis/make_figures.py` 追加 `fig07_1()`–`fig11_1()`。
- 本章节号 id 两位数的情形（`sec10-1`、`sec11-1`）已验证：lint r30 按标题文本取节号，不受 id 宽度影响。

## 2026-12-14　第四部分落笔（第 12–15 章）＋前向引用统一

- **小改（前向引用统一）**：按 `parts.json` 的 `written=false` 章号（12–24），在 ch01–ch11 里查所有「第 N 章」引用，只在**该章首次出现**处标「（未写）」。
  - 实查结果：ch01–ch11 中对 12–24 章的引用共 6 处（ch02 一处 第13章、ch04 一处 第24章、ch06 一处 第13章＋一处 第24章、其余两处为同章二次出现）。改后：`ch02`「第四部分（第13章）」→「第四部分第13章（未写）」；`ch06` 同形一处 → 「第四部分第13章（未写）」并另标「第 24 章（未写）」；`ch04` 的「第 24 章（未写）」沿用上一轮改法。同章二次出现（ch02／ch06 的文献段）未标，按规矩。
  - 本轮写完 ch12–ch15 后，**回头清掉已不成立的标记**：ch02／ch06 的「第13章（未写）」、ch12／ch13 的「第13／14 章（未写）」，以及 ch12–ch15 里写作「（已写）」的括注（仍生效的只有 ch04／ch06 的「第 24 章（未写）」）。
- **数据与手册跟进**：`data/cases_all.csv` 新增 `exo_type` 栏（A 7／B 2）；`ch10` 的两处台账行结案——5a 条件已改 `seal`≥1（手册 §4，2026-12-14）、`exo`=1 而 `exit`=1 的埃利昂一行由 `exo_type`=B 解释（手册 §2.2），两句加了日期括注、原句保留（append-only）。
- 新写第四部分四章：`ch12.html`（一百年的流数法：守墓）、`ch13.html`（从论文到课本：三个 Δt）、`ch14.html`（谁在评谁：学派、门阀、评价体系）、`ch15.html`（断代：强权与体系中断）。
- `parts.json`：12–15 章 `written=true`＋`sections`（各 8 条）；第四部分补 `intro`（306 字）／`summary`（161 字）。
- 新图四张（PNG）：`fig12_1.png`（流数法时间轴，121/75/46）、`fig13_1.png`（三个 Δt 量级，对数轴）、`fig14_1.png`（108 人 浏览×h，纳什／埃姆斯）、`fig15_1.png`（exo=1 九行 A／B 分流）；`analysis/make_figures.py` 追加 `fig12_1()`–`fig15_1()`（`__main__` 块继续置于文件末尾）。

## 2026-12-14　第五部分落笔（第 16–20 章）

- 新写五章：`ch16.html`（定义权与账单：权力的两个成分）、`ch17.html`（从一个人到一部教科书：四个尺度）、`ch18.html`（把作者也放进去：越界图谱，枢纽章）、`ch19.html`（被推上前台的人：禁区）、`ch20.html`（空着的格子：反例与边界）。
- `parts.json`：16–20 章 `written=true`＋`sections`（各 8 条）；第五部分补 `intro`（344 字）／`summary`（160 字）。
- 新图五张（PNG）：`fig16_1.png`（seal×force 实测 2×2 与 force/harm 同现 8/8）、`fig17_1.png`（四尺度与「本仓有没有栏」）、`fig18_1.png`（作者四栏点数与一条记录的四个必填字段）、`fig19_1.png`（788 行奖项结构 597/82/109 与登记值 30/16/14）、`fig20_1.png`（18 列有值计数与九项缺栏）；`analysis/make_figures.py` 追加 `fig16_1()`–`fig20_1()`。
- 清理：ch16 起草时混入的「（已写）」括注全部删除（全仓 grep 归零）；ch12–15 此前的同类括注已在上一轮清掉。

## 2026-12-14　第六部分落笔（第 21–24 章）＋第 19 章三处数字更正（24/24 齐）

- **ch19 三处（必做）**：
  - A. 硬国家奖三数 **30／16／14 → 25／14／11**（去重 728 人；新口径 `n_hard`／`n_peer`，见手册 §2.1；复算脚本 `analysis/award_types.py` → `data/pool_v2_awards.csv`、`data/pool_v2_awards_clean.csv`）；表 19.3 首行、§19.4、图 19-1 右幅、反例一、人物账、小结、文献、datasrc 全部同步；并把旧口径（`pool_v2.json` 任何奖 679／82／597／109）单独标为「旧口径」，两个口径不得混用。
  - B. 19-B 改写：「硬国家奖者中同行奖=0 56%（14/25）对全样本 43.7%（728 人去重），**方向与假设一致，但差值仅约 12 个百分点，不能作禁区的独立证据**」；原「12% 对 53%」的对照作废；判据改为「扩样后两比例之差落 5 个百分点以内则整条降级为无信息」。
  - C. 14 人名单加注：「Wikidata 对苏联科学家国际奖收录不全，此名单为待核候选，不作定罪」；已在表下致谢 `analysis/award_types.py` 复算。
  - 图 19-1 重绘：右幅改为 25 人（14／11）＋全样本基线 43.7% 虚线。
- 新写第六部分四章：`ch21.html`（一条能死的线：否证与残差）、`ch22.html`（四种让人退场的办法：干预）、`ch23.html`（没有人看的时候：慎独，枢纽章）、`ch24.html`（火光，收尾＋全书一句话带走）。
- `parts.json`：21–24 章 `written=true`＋`sections`（各 8 条）；第六部分补 `intro`（371 字）／`summary`（179 字）。**至此 24/24 全部 written=true。**
- 新图四张（PNG）：`fig21_1.png`（四十条线可执行性）、`fig22_1.png`（四干预×四变量命中矩阵）、`fig23_1.png`（慎独三层）、`fig24_1.png`（火光三个交接面）；`analysis/make_figures.py` 追加 `fig21_1()`–`fig24_1()`。

### 为跑通 build 与 lint 另做的四处统一（同一轮）

- **图链路径**：24 章的 `<img src="../assets/charts/...">` 改为 `assets/charts/...`（bookkit 的 `inline_images` 以书根为基准解析；原写法 24 张图全部 `[warn] missing figure`，改后 0 warn，PDF 图已内嵌）。
- **手册引用前缀**：380 处「手册 §x.y」改为「《编码手册》§x.y」；并在 ch03／ch04 的目录式列举里补前缀。理由：lint r25 把「§0.1／§0.2」当成书内节号（本书无 0.x 节），改后 21 条假阳性 warn 归零；同时避免与书内 §3.3／§5.2 等真节号混淆。
- **章数口径**（写第六部分后出现的不一致）：ch21／ch24 的「全书二十章共四十条」改为「全书二十四章共四十八条」；否证线口径 33 可执行／7 不可执行 → **39／9**（增 22-B、23-B）；表 21.1、图 21-1（重绘为 24×2）、小结、文献同步；ch20「本书二十章」改「本书各章」；ch24「全书二十章，做的是四件事」改「二十四章，做的是六件事」；parts.json 第六部分 intro/summary 同步。
- **ch01 压回 7500 以内**：《编码手册》前缀使 ch01 由 7,496 增至 7,526，删两句冗语后 7,481。
- **ch23 §9.2 条款改为转述＋节引**（原与 ch18 逐字同段，触发 r10 error「重复段落」）；改后 r10 归零。
- **build / lint / epub_audit 结果**：`build_book.py --pdf` → `output/book.html` 4.35 MB、`output/book.pdf` 308 页（24 章齐，书签 27）；`build_epub.py` → `output/book.epub` 3.8 MB（24 张 PNG，最小 71 KB）；`_series/tools/epub_audit.py` → `prior-entrenchment 24 0 24 0 0 ok`；`_series/lint/lint.py` → **ok / warn 2**（仅「同名小节」两条：三条判断句×21、本章否证线（写死）×22，系体例所致，非缺陷）。

## 2026-12-14　补全：三块缺口＋前置 4／附录 6／后置 5（15 件）

- **新增节 7 节（续号，不改 24 章的章号与既有节号）**：
  - `ch02.html` 2.9「剖面与非剖面：一句旧说法的回收」（表 2.5）——旧预言「越非剖面越终身产出」→「封边才致命」，触发两行（桑格／埃利昂），旧词回收。
  - `ch03.html` 3.9「基础设施豁免：一个判据的四用」（表 3.7）——工匠排除／临床纳入／基础设施豁免／机制发现，具名第谷・纳皮尔・李飞飞（ImageNet）。
  - `ch22.html` 22.9「代际与教育：开明与愚昧，以势压人与能力受限」（表 22.5）——延迟专业化、沟通、开明与愚昧、《编码手册》§3.4 能力档、§3.5 俗务、高中知识巅峰论的同构。
  - `ch23.html` 23.9「真信与假信：言行一致那一把尺」（表 23.6）——真信＝言行一致（个人悲剧）／假信＝言行不一（群体惨剧）／时代遗憾（高斯）；「研究领域无高下，研究者人品有优劣」；人品＝无人复核时是否仍自行复核。
  - `ch24.html` 24.9「AI 时代：两样便宜，三条还站着的纪律」（表 24.6）——拟合→造假成本降至近零；《编码手册》§0.2 因果纪律；火光不作宣言。
- **补中文／非西方案例（各章「反例」节内补段，等级已注）**：`ch01` 1.6 束星北（exo_type=A，不入六类）；`ch12` 12.6 仇鹿鸣（同源终结「关陇集团」旧说）、余英时（装置一断而装置三续）；`ch15` 15.6 中文生物学教学链换轨与 1956 年青岛遗传学座谈会。
- **新建 15 件**：前置 `front_epigraph`／`front_introduction`／`front_terms`／`front_roadmap`；附录 `appendix_a`（判据与编码手册摘要，A.1–A.6）／`appendix_b`（数据与复现，B.1–B.4）／`appendix_c`（自我更正台账，十一条）／`appendix_d`（越界图谱名录，D.1–D.4）／`appendix_e`（工具与清单，E.1–E.4）／`appendix_f`（残差登记，F.1–F.4）；后置 `back_conclusion`／`back_references`／`back_guide`／`back_series`／`back_postscript`。共 14,796 汉字、22 张表。
- `parts.json`：`sections` 同步（第 2、3、22、23、24 章各增一节）；`build_config.py` 文件名未变，未改。
- 字数：正文 160,502 → **166,463**（+5,961）；24 章逐章 6,522–8,252。全文禁词五词 0；因果纪律四词（导致／决定／证明／必然）0；「显著」0。
- **`build_config.py` 补小写键**：引擎（`bookkit.book.configure`）读的是小写 `front`／`back`（及各开关），本仓此前只有大写 `FRONT`／`BACK`，前置／附录／后置不会进渲染；补 `front = FRONT`／`back = BACK` 等六行后 15 件全部进入 build。
- 构建：`build_book.py --pdf` → `output/book.pdf` **353 页**（书签 38；索引 32 条，词条取 `front_terms` 表 0.2）；`build_epub.py` → 3.9 MB；`epub_audit.py` → `24 0 24 0 0 ok`；`_series/lint/lint.py` → 本仓 **ok / warn 2**（仅体例两条同名小节）。
- 无新增图件（24 张图未动）；未改 `data/`、`analysis/`、`docs/codebook.md`。

## 2026-12-14　补漏三项：华人 B 表与占比 · 关怀轨 · 四个原始要点

- **华人研究者（任务一）**：新建 `data/huaren_cases.csv`（**B 表，20 行 × 13 栏**：姓名／年代／学科／exit 类／be·seal·force·duty·abs／等级／可核来源／同类别判据／in_main）。4 行与主表重复列出（束星北、陆家羲、张益唐、陶哲轩，标「主表已有」，不计新增），**新增 16 行**（沈括、祖冲之、李时珍、徐霞客、徐光启、李善兰、侯德榜、竺可桢、童第周、华罗庚、谈家桢、冯康、袁隆平、汤飞凡、屠呦呦、钱学森）。
- 新建 `analysis/huaren_share.py` → `data/huaren_share.json`：**主表 4/41＝9.8%；并计 B 表 20/57＝35.1%**（口径写死在脚本首部：只算入表的具名档案行；不入表者不计；不许读成贡献占比）。`exit` 类分布：1 类 13 行／A 3 行／OPEN 3 行／4 类 1 行（待核）；**2、3、5a、5b 四类写「本类无华人实例——这是来源偏，不是事实缺」**，未硬凑。
- `source/appendix_b.html` 新增 **B.5（表 B.5 二十行档案栏、表 B.6 同类别判据与可核来源）与 B.6（表 B.7 华人占比与来源偏差）**；表 B.1／B.2 各补两行（`huaren_cases.csv`、`huaren_share.json`、`huaren_share.py`）。
- 正文补华人个案（8 行新段）：`ch01` 1.6 补华罗庚（1 类，年七十四卒于讲学途中）、竺可桢（三十八年物候日记）；`ch12` 12.6 补徐光启—李善兰（《几何原本》前六卷 1607／后九卷 1857，同书两段相隔 250 年）；`ch15` 15.6 补汤飞凡（`exo_type`=A）、谈家桢（领域断代后的承接）。
- **关怀轨（任务二）**：`ch23` 新增 **23.10　关怀轨：没有边的人**（1,101 汉字，表 23.7）——三型（山区小学教师四十年／老手艺人／长期照护者三十年），照《编码手册》§8.1 以类型写、不以个案写；判据两句（真＝面对现实＋干预现实、不写机制；善＝承接）；`be`／`seal` **不适用即不出编码**；写明「本书无权用『守墓』称呼他们」，等级 C。
- **四个原始要点（任务三）**：① **普朗克原理** → `ch12` 12.5（《科学自传》德文遗稿 1948／英译 1949，等级 B；与 12.6 反例一并置：代际路径不是唯一路径）；② **沉没成本** → `ch19` 19.4 末（五行 `seal`≥1 且 `force`=0；知识存货＋声誉绑定；与 `force` 分列——「`force` 是对别人的手，沉没成本是对自己的锁」）；③ **谢赫特曼准晶** → `ch13` 13.3 末（1982 观察／1984 论文／2011 诺奖；不进任何 `Δt` 格，只作「滞后可反转」的锚点）；④ **对抗性文本与同行投票** → `appendix_a` 新增 **A.7**（表 A.7；据实交代 41 行为单人编码、两法未执行），并在 `appendix_f` 表 F.2 增 G-4「双编码分歧率无栏」（F.2 由三处空栏改四处，F.4 复现条件由四种改五种）。
- `parts.json`：`sections` 第 23 章加 `23.10`。`build_config.py` 未改。
- 顺手修一处排版错：`ch09` 一段里残留的两对 Markdown 星号（`**…**`）改为 `<b>…</b>`（不改字、不改节号）。
- 扫描：禁词五词 0；因果四词（导致／决定／证明／必然）0；「显著」0；`data/huaren_cases.csv` 同扫 0。
- 字数：正文 166,463 → **169,527**（+3,064）；附录 6,523 → **9,418**（+2,895）；全书 html 合计 **187,218**（+5,959）。`ch23` 23.10 为 1,101 字。
- 构建：`build_book.py --pdf` → `output/book.pdf` **362 页**（书签 43；索引 32 条）；`build_epub.py` → 3.8 MB；`epub_audit.py` → `24 0 24 0 0 ok`；`_series/lint/lint.py` → 本仓 **ok / warn 2**（仍仅体例两条同名小节；全仓 1 条 error 属 `ExternalVerification`）。

## 2026-12-14　并表：华人 B 表并回主表（n 41→60）· 补四类华人实例 · 全书重算

- **并表**：`data/huaren_cases.csv`（20 行）并入 `data/cases_all.csv`：4 行与主表重复（束星北、陆家羲、张益唐、陶哲轩）只留一份，16 行并入；**再补三行**——杨光先（5a，1665 年任钦天监、复用旧历、1669 革职；B）、张颖清（5b，1980 年代生物全息律；B）、王清任（3 类，《医林改错》1830；B）；并把钱学森一行按 `seal`=1／`force`=0／`be`=3 改为 4 类（C，待核）。**n=60**，新增第 19 栏 `source`（可核来源）。
- **3 类的两个候选判不成立**（写在第 9 章 9.5 与回执，不入表）：汤佩松、修瑞娟的 `A_in` 不满足「低」（均有院士或国家级职务／荣誉的可核记录）。
- 脚本：`analysis/merge_cases.py`（一次性并表）、`analysis/cases_summary.py` → **`data/cases_summary.json`**（一次算出全部计数：n、六类、边界、seal、be、force、duty、abs、华人占比、`nonempty`）。
- **删**：`data/huaren_cases.csv`、`data/huaren_share.json`、`analysis/huaren_share.py`（deleted — 派生自并表后的 `data/cases_all.csv` — rebuild with `python analysis/cases_summary.py`）。
- **全书重算（改了哪些数）**：四十一行→六十行；入类 25→42、留白 5→6、边界 11→12；`seal`≥1 十一行→十四行；`be`≥4 十人→十一人（仍无一封边；`seal`≥1 者 `be` 上界仍为 3）；`force`=1 八行→九行、`force`/`harm` 同现 8/8→9/9；`exo`=1 九行→十行（A 7→8、B 2）；`duty`=2 三行→八行；`abs`=1 三行→四行；5a 六行→七行；5b 一行→两行；4 类四行→五行；3 类四行→五行；1 类七行→二十行；`seal`×`force` 2×2 由 6／5／2／28 → **7／7／2／44**；十八列→十九列；`exit` 有值 25→42；`quote_self` 15／`quote_other` 34 → 15／35（`待核`按空计）；`cap` 41/41→60/60 全为 0；学科层分布、`be` 分布、等级 A×3／B×23／C×15 → A×3／B×39／C×18；§10 台账 11 条→**12 条**（第 12 条记并表复算）。
- **两处旧读数退格（并写进附录 C 第 12 条与 ch07）**：`duty`=2 「三行全部 `seal`≥1」→「八行里四行 `seal`≥1（同向，非全数）」；`abs`=1 「三行全部 `seal`=0」→「四行里三行 `seal`=0、一行 `seal`=1（钱学森）」。
- **华人占比**（附录 B.5–B.6 重写，表 B.5／B.6）：并表前 4/41＝9.8%（留档）→ 并表后 **23/60＝38.3%**（≥1/3）；口径写在 `cases_summary.py` 首部。
- **浑然一体**：ch01 §1.6 的华人段拆入「反例一（被截断）」（束星北、汤飞凡）与「反例二（晚年开边）」（华罗庚、竺可桢）；ch12 §12.6 的华人段拆入三条反例（仇鹿鸣→反例一；徐光启—李善兰 250 年→反例二；余英时→反例三）；ch15 §15.6 的华人段拆入反例一（中文教学链断与续、谈家桢）与反例三（汤飞凡）；钱学森入 ch08 §8.4／§8.5 与 ch19 沉没成本段；杨光先入 ch19 §19.3（5a 一栏，不在甲组）；张颖清入 ch09 §9.5（5b）；王清任入 ch09 §9.5（3 类）。「再补…」「华人增补 B 表」等补丁式措辞已全部删除。
- **图**：`analysis/make_figures.py` 改为从 `cases_summary.json` 取计数；重绘 24 张（fig01_1、fig02_1、fig03_1、fig07_1、fig08_1、fig09_1、fig10_1、fig11_1、fig15_1、fig16_1、fig20_1、fig23_1 等）；顺手修 fig03_1 的学科键（`physics`→`phys`，物理一行此前恒为 0）。
- **附录**：B.5／B.6 重写为「主表里的华人行」与「并表后占比」；A.2 改十九栏并加 `source` 行；A.4 五行／七行／两行补名；C 加第 12 条；D.1 加 D-07（杨光先，七行）；F.2「三处空栏」→「四处空栏」（G-4 双编码分歧率）；`docs/codebook.md` §4 5a 口径注并 §10 加第 12 条。
- 字数：正文 169,527 → **169,828**；附录 9,418 → **8,203**；全书 186,308。构建：`output/book.pdf` **365 页**；`book.html` 4.86 MB；`book.epub` 3.9 MB；`epub_audit` `24 0 24 0 0 ok`；lint 本仓 **ok / warn 2**（体例两条；全仓 1 error 属 `ExternalVerification`）。

## 2026-12-14　收尾三批：补三栏（数据）· 建出版包 · 加丰满（引文／合看／实数据图）

### 批次一　补三栏（数据栏活否证线）

- 新建 `analysis/add_columns.py`（幂等：已有值不覆盖）：按姓名匹配 `data/rows_qid.json`（108）与 `data/pool_v2.json`（788）的 `pv`，给 `data/cases_all.csv` 补三栏——**`A_out`**（月均浏览原始数，24/60 有值、36 行「无」）、**`be_years`**（开边事件的年份，56 行 `be`≥1 里 53 行有年份、9 行含「未定」、`be`=0 四行记「—」）、**`n_successor`**（后继出发人数，7/60 有值、53 行「未计」）。**三栏一律 C：人工填，可复核，不许当读数用**。
- `data/cases_all.csv` 19 栏 → **22 栏**；`analysis/cases_summary.py` 增加 `quotes`、`new_cols` 两块并重跑 → `data/cases_summary.json`（columns=22）。
- **第 20 章缺栏表 9 项 → 6 项**（移除 `A_out`、后继出发人数、边的时点；留学区、学派开放度、异常次数、独立复现、代价承担方、跨年代教科书位置）。表 20.1／20.3／20.5、20.1 节标题、图 20-1（重绘）同步。
- **第 21 章表 21.1 由「39 可执行／9 不可执行」改为「40 可执行／2 半可执行／6 不可执行」**：8-A 因 `be_years` 转可执行；14-B（`n_successor` 辅尺）与 19-A（`A_out` 第一刀）半可执行；12-B、16-B、17-A、17-B、22-B、23-B 仍不可执行。图 21-1 重绘（三档＋右幅按部分实数）。21.4 重写；21.6／21.7／表 21.4／小节／文献同步。
- 8-A（ch08）、14-B（ch14）、19-A（ch19）正文同步；附录 A.2（二十二栏，新增三栏行）、附录 C（第 13 条）、附录 F、附录 B、附录 A.2、`docs/codebook.md` §2.1／§10／§11、ch17（22 列表头）、ch18、ch24、front_terms（表 0.3 22 栏）、back_conclusion／back_guide／back_references、`parts.json`（第五／六部分 intro·summary 数字）全部对齐。

### 批次二　出版包

- **重写 `scripts/validate.sh`**：删掉从别仓拷来的 `analysis/audit_midterm.py` 与 `data/derived/*.csv` 引用，只做本仓能跑的五项——字数断言、禁词与因果纪律、图链（PNG 头／≥2KB／无 SVG／无内联）、节号连号并与 `parts.json` 一致、`cases_summary.json` 与主表现算一致＋正文数字锚点。五项全过。
- 新建 `scripts/build.sh`（印刷版 → 电子阅读版 → EPUB → Markdown）、`scripts/release.sh`（release/ 下主文件＋MANIFEST.txt＋SHA256SUMS）、`.env.build`。
- 新建 `CITATION.cff`、`.zenodo.json`（RDM：rights／subjects／languages／publisher／resource_type＋legacy license／keywords；description 以 `<p><b>中文摘要。</b>` 开头，中文十段＋英文对应；version=2026-12-14；未发布，不写 DOI）、`LICENSE`（CC BY 4.0）、`.gitignore`、重写 `README.md`。
- `git init -b main` ＋ 首次 commit（107 件；message 用 -F 文件）。
- `AGENTS.md` §1：论外 4 → 5，补《守墓》（第十三册）一行；`_zenodo/registry.json` 新增 `unpublished` 一行占位（不写 DOI、不进 works，件数不受影响）；工作区 `.gitignore` 加 `/prior-entrenchment/`。

### 批次三　加丰满

- **一手引文**：`quote_self` 13 → **41/60**、`quote_other` 31 → **60/60**；每条引文后标「（等级：出处）」；正文「待核」在 24 章内由 12 处降至 0（附录 D 的「待核候选」是名录一档，保留）。第 20 章表 20.1、图 20-1、小结同步。
- **六部分各一节「合看」（续号，不改既有节号）**：3.10、6.9、11.9、15.9、20.9、24.10，各 392–527 汉字（≤800）；`parts.json` 六章 sections 各增一条。正文节数 198 → **204**。
- **四张图改为可复算的实数据图**：图 21-1（三档＋按部分实数两幅）、图 22-1（四格实数：be／seal／force×harm／duty）、图 23-1（十四行封边者按 force 的 7／7 两栏与行名）、图 24-1（本书实物实数：章／节／表／图／否证线／档案行与栏／更正／残差）；四张图注均标等级（读数 A、分类 C）。
- 字数：正文 169,828 → **173,881**（24 章逐章 6,556–8,819）；附录 8,594；全书合计 190,826 汉字。

## 2026-12-14　归类改正：守墓＝《带代价的判定：五条》的现实化（研究纲领）

- **归类六处**（不改章号与节号，不动论证）：
  1. 交付目录：`论外·第十三册/守墓….pdf` → `研究纲领（1本）/`，目录改名 `研究纲领（2本）`，`论外·第十三册/` 删空（交付目录侧，不入仓）。
  2. `作品总目录.html`：删「论外·第十三册（1 件）」小节，守墓卡片并入「研究纲领（2 件）」；题头改为「…两部研究纲领（《真空球》《守墓》）、一件论外·连接件（《隔验》）…」。
  3. `AGENTS.md` §1：论外 5→4（粗码、裂图、真空球〔同时为研究纲领〕、隔验）；新增一行「研究纲领（2 件）：真空球、守墓（《带代价的判定：五条》的现实化）」；项目符号句同步。
  4. `source/back_series.html`：小标题「二　论外三册与连接件」→「二　论外与研究纲领」；正文「本书为论外第十三册」→「本书为《带代价的判定：五条》的现实化（研究纲领），与《真空球》同类：同样不入合集、不入 registry」。
  5. `README.md` 题头系列行 → 研究纲领（《带代价的判定：五条》的现实化；与《真空球》同类）；`.zenodo.json` 的 `notes` 与 `description` 中西尾段同步。
  6. `_zenodo/registry.json` 的 `unpublished` 行：类「论外（未入册）」→「研究纲领（未发布）」，补「归属」一句。
- **Zenodo 元信息（本地，不发布）**：`creators` 改 `person_or_org` 格式；补 RDM 字段 `rights`（cc-by-4.0）、`languages`（zho／eng）、`resource_type`（publication-book）；`related_identifiers` 2 → 5 条（isSupplementedBy GitHub／isPartOf series-workspace／isVersionOf 概念 DOI 占位 `10.5281/zenodo.PENDING`／references `PROGRAM.md`／references 真空球 10.5281/zenodo.24977558）；`keywords` 38 → **68**；`subjects` 10 → **12**。`CITATION.cff` 补 `preferred-citation` 与两条 `references`（真空球＋PROGRAM.md）。
- `scripts/release.sh`：release/ 增 `prior-entrenchment-station.html`（ASCII，GitHub 资产用）与 `守墓.html`（中文名，交付目录同源），并入 MANIFEST 与 SHA256SUMS。
- 重建与校验：`release.sh` → 印刷版 372 页、电阅版 557 页；`validate.sh` 五项全过；`lint --item prior-entrenchment` ok / warn 2（体例两条）。

## 2026-12-14　补封面与摘要（重建 373 页；release 重发）

- 新增 `assets/svg/cover.svg`（此前缺该文件，`bookkit.build_cover()` 静默返回空 → 封面整页缺失，epub 亦无 cover）。
- `source/book.json` 的 `abstract` 195 → 520 字。
- `scripts/release.sh` 加 `assets/svg/cover.svg → release/prior-entrenchment-cover.svg`。
- 重建：印刷版 373 页（+1 封面页）／电子阅读版；release 重发 12 件（含 cover.svg）；GitHub tag `2026-12-14` 重打（旧 release 与 tag 已删）。

## 2026-12-15　Zenodo 发布（2026-12-14 版）

- 首次发布：记录 25203645；版本 DOI `10.5281/zenodo.25203645`，概念 DOI `10.5281/zenodo.25203644`。
- 上传 15 件（去重了 2 个中文名副本：守墓.html＝prior-entrenchment-station.html、校对清单.md＝proofreading-checklist.md）。
- 元数据：rights cc-by-4.0、subjects 12、related_identifiers 5（isVersionOf → 概念 DOI）；`*` 0；version 2026-12-14。
- 脚本：`_zenodo/publish_prior_entrenchment.py`（照 publish_graph_fracture.py）；发布记录 `_zenodo/published_prior-entrenchment-2026-12-14.json`。
- 回填：`.zenodo.json`（isVersionOf 换概念 DOI）、`CITATION.cff`（identifiers）、`README.md`、`_zenodo/registry.json` 与 `REGISTRY.md`。

## 2026-12-16　v2：新增第七部（ch25–ch28）＋回改＋统一口径

- **A 新增第七部（文学与美学：第三领域的下界）**：`source/ch25.html`（理论接口：下界 S5、M=1、术语纪律、六核心导出、作品层三栏）、`ch26.html`（中国线十四件：破局—固化的周期）、`ch27.html`（西方线与类型线三十二件；后现代陷阱；合流与缺一角）、`ch28.html`（纲领合拢：三处接口、六量×一序、七部分合看、旁支六域、终章）。每章 6,507–7,473 汉字；各 8 节、≥1 表 1 图、反例与两条否证线。否证线 48 → **56**（45 可执行／5 半可执行／6 不可执行）。
- **B 六核心导出**：第 25 章 §25.4（约 1,800 字）＋表 25.3＋图 25-1；`S=(X,Π,K,π,R,T,M)` 去 X 得六分量：Π→看见｜K→记住｜T→跟上｜π→选择｜M→讲述｜R→临界；「临界」三步论证（命题 18.1、反身迟滞 S4a／S4b、普朗克原理），**整条标 C、明写不写成定理**；表来源列写清前五项转引、第六项本书构造。`docs/codebook.md` §11 新增一行「六核心与基模型六分量：6/6（2026-12-16，C）」，并注「此前 5/6 的讨论只在提示词里，无正文实体」；附录 A.8 同登记。
- **C 回改前文 8 处**：ch01 §1.3 末（对象层：人＋作品，两种量法不混算）、ch03 §3.8（两张手工表不混算）、ch04 §4.3／ch05 §5.2／ch06 §6.3（真善美三判据「对作品同样成立」）、ch12 §12.3 新增表 12.2（文学版守墓装置对齐）、ch13／ch14（文学版对应物与评价装置一句）、ch18 §18.5（作者文学侧四栏点数）、ch21–24（否证线总表 56 条与作品层接口）、ch22 §22.5 与 ch23 §23.4（作品层接口一句）、附录 A.8／B.7／E.5、附录 C 第 14 条、ch24 §24.8／§24.10 改为通向第七部的过渡（全书「一句话带走」移到第 28 章）。
- **D 清内部元语言 8 处**：ch01、ch02、ch05、ch09、ch10（两处）、ch11、ch22 逐处改成中性叙述（说该节讲什么）；parts.json 另清 2 处「枢纽」。全仓 grep：枢纽／这一章最重要／本轮／上一轮／按作者决定／未采用 = 0。
- **E 例子铺开**：ch26 中国线十四件（诗经楚辞→汉赋→六朝骈文→韩愈古文→宋词→八股→桐城→五四；文人画／院体→南北宗→四王→石涛）；ch27 西方线二十件（荷马→寓意→但丁→文艺复兴→三一律→浪漫→现实→现代→后现代；透视法→学院派→印象派→现代主义→后现代；调性→十二音→简约派；哥特→古典复兴→包豪斯）＋类型两线八件（侦探、科幻）＋合流与缺一角四件（陀思妥耶夫斯基；罗素、契诃夫、托尔斯泰）。每件一句机制＋一个可核事实（B），映射 C。
- **F 原始素材补 4 缺项**（全仓原本 0 命中）：群体性先验固化→ch17 §17.3（＋ch12 一句）；两个极端的取巧→ch06 §6.4；学术宗派化·禁区→ch14 §14.4（＋ch20 §20.5 接口）；零问责→ch16 §16.2（＋ch22 §22.4）。
- **G 随机游走扩展**：ch28 §28.6 旁支六域（建筑、音乐、法律、医学教科书、编程语言、开源社区），表 28.4，每条「前提＋一句可核」，一律 C、标「扩展」，不进主线否证线。
- **新增数据与图**：`data/works.csv`（46 行 × 9 栏，C；每行 fact 为 B）、`analysis/works_summary.py` → `data/works_summary.json`；`assets/charts/fig25_1.png … fig28_1.png`（`analysis/make_figures.py` 追加四个函数）；`fig21_1`／`fig24_1` 按 28 章／56 条线／14 条台账重绘。
- **H 版本与发布**：`version=2026-12-16`（book.json、CITATION.cff、.zenodo.json）；build（印刷版 433 页、电阅版 652 页、EPUB 5.1 MB、Markdown 44 件）；validate 五项全过；release 12 件 ASCII 资产；新 tag `2026-12-16`；Zenodo 走 `POST /api/records/25203645/versions` 发新版本（概念 DOI 25203644 不变）。
- **计数一次洗齐**：七部分 28 章、节 236、表 155、图 28、否证线 56、台账 14、作品层 46；正文 **204,311** 汉字（逐章 6,507–8,921），前置 4,630＋附录 9,982＋后置 4,428，全书 **223,351** 汉字。旧 tag 与旧 Zenodo 记录不动。

## 2026-12-17　v3：补「梦」一段；七处旧数字；发布包只留读者 13 件

- **ch04.html**：4.3 末尾（4.4 之前）补一段「梦」（约 400 字，标 C；凯库勒、门捷列夫两条 B），判据边界：有载体是「真」的必要条件，不是充分条件。不新增节、不改节号；parts.json 不需改。
- **旧数字七处**：ch23「四十八条否证线」→「五十六条否证线」；front_roadmap「四十八条能死的线」→「五十六条能死的线」；README 页数 372→433／557→651、48 条→56 条（45／5／6）、“六部分各有一节合看”→七部分、「二十四张图」→「二十八张图」；英文 README「Six parts, twenty-four chapters」→「Seven parts, twenty-eight chapters」。
- **发布包**：`scripts/release.sh` 去掉 CHANGELOG.md／校对清单.md／proofreading-checklist.md／守墓.html；加 `RELEASE-NOTES.md`（读者版，新写）；README 的 DOI 行改回实测与 v3 DOI；release 内 README 页数 433／652。
- **版本**：version=2026-12-17；GitHub 只留一个 tag（2026-12-17）与一个 release（13 件 ASCII）；Zenodo 由 25241926 发新版本（25244434／10.5281/zenodo.25244434；概念 25203644 不变）。
