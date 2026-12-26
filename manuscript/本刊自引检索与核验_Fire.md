# 本刊自引检索与核验 · 施工期火灾统计稿改投 Fire（MDPI）

> 日期：2026-12-26 ｜ 依据：全局规则 23（参考文献须含 2 至 3 条拟投期刊自身文章，本刊自引不少于 2 且不超过 3，优先近 5 年、主题直接相关、经 DOI 与 Crossref 或 OpenAlex 核实）、`00_运行手册.md` 第六节、`质量标准.md`、`_ops/policies/selection.md`
> 目标刊：Fire（MDPI，Multidisciplinary Digital Publishing Institute，ISSN 2571-6255，OA）。收录库与分区：SCIE（MDPI 官网 2026-12-26）。JCR Forestry Q1（MDPI 官网 2026-12-26）。中科院 工程技术 3 区（登记表 2026-12-14 二手），第三方 2026-09-17 记 农林科学 3 区（二手，待核）。IF 3.2（2025，MDPI 官网 2026-12-26，登记表记 2.655 二手，口径差异待核）。APC CHF 2,400（MDPI APC 页 2026-12-26，约 ¥18,630，2026-12-14 中间价 7.7621，须作者确认）。录用率约 40%（第三方 2026-09-17 二手，待核），首决定 21 天（官网 2026-12-26 中位）。来源与日期均沿用 `目标刊推荐_改投.md` 2026-12-26 的记录。
> 检索工具与口径：OpenAlex Works API（`api.openalex.org/works`，filter `primary_location.source.issn:2571-6255,from_publication_date:2021-01-01`，2026-12-26 实跑），Crossref REST API（`api.crossref.org/works/<DOI>`，2026-12-26 实跑），doi.org handle API（`doi.org/api/handles/<DOI>`，2026-12-26 实跑）。检索日志、元数据 JSON 与核验脚本存 `_src/nfirs_rev/fire_selfcite/`。

## 一、检索过程

- 选题背景：本稿为 USFA NFIRS Public Data Release Lite 2019 至 2025 施工期建筑火灾统计，主结果为适用分母口径下 building status 完整率 99.99%、施工期（code 1）12,758 起（1.32%），以及与正常使用建筑（code 2）在蔓延、探测器、自动灭火系统与损失上的对比。2026-12-26 改投选刊将 Fire 列为首选，按全局规则 23 需补足 2 至 3 条 Fire 近 5 年文章。
- 第一轮定向检索（OpenAlex，共 15 组检索，其中 14 组为 search 全文检索、1 组为 title.search 篇名检索）：主题词覆盖施工期火灾（construction site fire 计数 416，building under construction fire 606，construction phase fire safety 374，structures under construction fire risk 592，title construction 19）、火灾统计与报告数据（fire statistics reporting data 544，fire loss statistics building 296，under-reporting fire statistics 508，fire data quality missing 176，national fire incident database coverage 87）、NFIRS 与报告完整性（NFIRS fire incident data 6，fire incident reporting completeness 358）、事故特征与统计方法（fire incident characteristics statistical analysis 362）以及建筑火灾探测与灭火系统（building fire detection suppression presence statistics 47）。逐条记录见 `fire_selfcite_search_log_20261226.json`。
- 候选筛选：Fire 近 5 年刊载的施工主题文章集中于构件耐火试验、隧道与桥梁施工期烟气、施工场地火焰图像检测，没有使用 building status 或物业用途做全国事故统计的文章，因此本刊自引按“主题直接相关”落到三条主线，分别是 NFIRS 全国火灾数据研究、结构火灾统计与着火频率、以及火灾经济损失的系统评价。
- 元数据核验（Crossref，2026-12-26）：三条入选文献与六条落选候选均逐条抓取 Crossref 记录，核对题名、作者、刊名 Fire、ISSN 2571-6255、出版方 MDPI AG、卷、期、文章号与出版日期。三条入选文献的字段分别为 7 卷 3 期 74、6 卷 1 期 35、6 卷 10 期 399，出版日期分别为 2024-02-29、2023-01-16、2023-10-18。
- DOI 解析核验（doi.org handle API，2026-12-26）：三条入选 DOI 10.3390/fire7030074、10.3390/fire6010035、10.3390/fire6100399 均返回 responseCode=1，解析链接分别为 https://www.mdpi.com/2571-6255/7/3/74、https://www.mdpi.com/2571-6255/6/1/35 与 https://www.mdpi.com/2571-6255/6/10/399，与卷期文章号一致。
- 筛选结果：选 3 条，占满规则 23 的 3 条上限，均为 2023 至 2024 年发表，落在近 5 年内。三条分别支撑本文的 NFIRS 数据来源与局限、火灾统计在定量风险评估中的用途与跨国口径差异、以及财产损失指标属于火灾经济成本的一部分这三个论证点。
- 复跑说明：核验脚本 `verify_fire_selfcite.py` 再次运行 OpenAlex 检索时返回 HTTP 429（共享免费额度限流），首轮 15 组检索的计数与代表性命中已记入上面引用的日志 JSON，Crossref 与 handle 核验在复跑中全部成功并写入 `fire_selfcite_meta.json`（19,917 字节，SHA-256 ce6cfd34…f7）。

## 二、入选的 3 条本刊自引

### 2.1 McNamara 与 Mell 2024（Fire 2024, 7(3), 74）

- Fire（MDPI）格式著录：McNamara, D.J.; Mell, W.E. Examining Exposure Fires from the United States National Fire Incident Reporting System between 2002 and 2020. Fire 2024, 7, 74. https://doi.org/10.3390/fire7030074.
- GB/T 7714 著录：McNAMARA D J, MELL W E. Examining exposure fires from the United States National Fire Incident Reporting System between 2002 and 2020[J]. Fire, 2024, 7(3): 74. DOI: 10.3390/fire7030074.
- DOI：10.3390/fire7030074 ｜ 出版日期 2024-02-29 ｜ 出版方 MDPI AG ｜ ISSN 2571-6255 ｜ 文章类型 journal-article。
- 核验：Crossref 返回题名、两位作者 Derek J. McNamara 与 William E. Mell、刊名 Fire、卷 7、期 3、文章号 74 与出版日期 2024-02-29。doi.org handle API 返回 responseCode=1，链接至 https://www.mdpi.com/2571-6255/7/3/74。
- 研究内容（按 Crossref 摘要）：使用美国 NFIRS 2002 至 2020 年数据，分析 131,739 起暴露火灾事件及其影响的 348,089 个对象，涵盖报告的经济损失、受影响对象类型与物业用途分布，并与其他数据库比较。文末指出 NFIRS 缺少多数重大毁损性野火与城市交界域火灾的记录，分析样本对重大事件代表性不足，同时补充了其他数据库未记录的较小规模暴露火灾信息。
- 与本文的联系与引用用途：该文直接展示 NFIRS 作为全国火灾数据源可用于多年份、全国尺度的定量统计分析，也记录了 NFIRS 在重大事件上的收录局限。拟在引言第一段与 2.1 节数据来源处引用，用于说明 NFIRS 的全国统计用途与收录边界。不引入其计数与损失数字作为本文结果，不与本文施工期统计做定量比较。

### 2.2 Tan 等 2023（Fire 2023, 6(1), 35）

- Fire（MDPI）格式著录：Tan, S.; Moinuddin, K.; Joseph, P. The Ignition Frequency of Structural Fires in Australia from 2012 to 2019. Fire 2023, 6, 35. https://doi.org/10.3390/fire6010035.
- GB/T 7714 著录：TAN S, MOINUDDIN K, JOSEPH P. The ignition frequency of structural fires in Australia from 2012 to 2019[J]. Fire, 2023, 6(1): 35. DOI: 10.3390/fire6010035.
- DOI：10.3390/fire6010035 ｜ 出版日期 2023-01-16 ｜ 出版方 MDPI AG ｜ ISSN 2571-6255 ｜ 文章类型 journal-article。
- 核验：Crossref 返回题名、三位作者 Samson Tan、Khalid Moinuddin 与 Paul Joseph、刊名 Fire、卷 6、期 1、文章号 35 与出版日期 2023-01-16。doi.org handle API 返回 responseCode=1，链接至 https://www.mdpi.com/2571-6255/6/1/35。
- 研究内容（按 Crossref 摘要）：文章指出由火灾统计得到的着火频率是建筑概率风险评估的基础，用澳大利亚 2012 至 2019 年火灾统计按建筑类别估计着火频率，并与芬兰研究比较，提出改进广义 Barrois 模型的系数。结果报告部分建筑类别（如办公与零售）芬兰着火频率比澳大利亚低一个数量级，而零售与公寓等类别在澳大利亚更易着火。
- 与本文的联系与引用用途：该文与本文共享“国家火灾统计是建筑火灾定量风险评估的经验基础”这一前提，也说明不同国家统计口径与分类会带来可比性差异。拟在引言第二段与讨论第一节引用，用于支撑火灾统计的用途与口径差异的论述。不引用其着火频率系数，不做跨国比较。

### 2.3 Rahman 等 2023（Fire 2023, 6(10), 399）

- Fire（MDPI）格式著录：Rahman, F.S.; Tannous, W.K.; Avsar, G.; Agho, K.E.; Ghassempour, N.; Harvey, L.A. Economic Costs of Residential Fires: A Systematic Review. Fire 2023, 6, 399. https://doi.org/10.3390/fire6100399.
- GB/T 7714 著录：RAHMAN F S, TANNOUS W K, AVSAR G, et al. Economic costs of residential fires: a systematic review[J]. Fire, 2023, 6(10): 399. DOI: 10.3390/fire6100399.
- DOI：10.3390/fire6100399 ｜ 出版日期 2023-10-18 ｜ 出版方 MDPI AG ｜ ISSN 2571-6255 ｜ 文章类型 journal-article。
- 核验：Crossref 返回题名、六位作者 Fahmida Saadia Rahman、Wadad Kathy Tannous、Gulay Avsar、Kingsley Emwinyore Agho、Nargess Ghassempour 与 Lara A. Harvey、刊名 Fire、卷 6、期 10、文章号 399 与出版日期 2023-10-18。doi.org handle API 返回 responseCode=1，链接至 https://www.mdpi.com/2571-6255/6/10/399。
- 研究内容（按 Crossref 摘要）：系统评价住宅火灾的社会经济成本，检索五个数据库与灰色文献，纳入七项来自美国、加拿大、澳大利亚与科威特的研究，成本项包括伤亡、治疗、生产力损失与财产损失，其中财产损失报告值分布在 800 万至 100 亿美元区间。
- 与本文的联系与引用用途：本文损失口径是 NFIRS 的 property loss 与 contents loss 之和，只覆盖直接财产损失。该文用于讨论一节，说明火灾经济成本还包含伤亡、治疗与生产力损失，事故报告系统的损失字段属于直接财产损失口径，据此把本文损失结果表述为可报告的财产损失而非全部经济代价。不把其区间数字并入本文损失计算，不作比较。

## 三、落选候选与理由

| DOI | 文章（Fire 卷期页，年份） | 落选理由 |
|---|---|---|
| 10.3390/fire8070257 | Multi-Scale Construction Site Fire Detection Algorithm with Integrated Attention Mechanism，Fire 2025, 8(7), 257 | 施工场地火焰图像检测算法，属计算机视觉，与统计口径和建筑状态字段无关 |
| 10.3390/fire6100387 | Fire Effect and Performance of Bridge Pylon Columns under Construction，Fire 2023, 6(10), 387 | 在建桥塔柱构件耐火性能研究，属结构与火灾试验，与事故统计无关 |
| 10.3390/fire6110439 | Fire and Rescue Services Reconfiguration for Better Dealing with Post-Flashover Building Fires，Fire 2023, 6(11), 439 | 对 267 名消防救援管理人员的问卷调查与组织架构建议，非火灾统计研究 |
| 10.3390/fire7020046 | Review and Statistical Analysis of U.S. Structural Firefighting Injuries: Their Causes and Effects，Fire 2024, 7(2), 46 | 美国消防员职业伤害综述与统计分析，主题为消防员受伤而非建筑状态统计 |
| 10.3390/fire9040146 | Patterns of Human Injuries and Fatalities in Fire Incidents in Serbia: A Comprehensive Statistical and Data Mining Analysis，Fire 2026, 9(4), 146 | 塞尔维亚火灾伤亡统计与数据挖掘，属国家级事故数据分析，主题邻近但非本文建筑状态口径，列备选未选 |
| 10.3390/fire9060227 | Analysis of Fire Incident Characteristics and Countermeasure Study in Municipal Districts: A Case Study of Xiaoshan District，Fire 2026, 9(6), 227 | 杭州市萧山区 2020 至 2023 年火灾案例描述，属地方案例研究，列备选未选 |

备选两条 2026 年文章在后续改稿中如引言需要地方或国家级事故数据挖掘的例证可再评估，但当前本刊自引已按 3 条上限选定，不重复计入。

## 四、核验记录与计数

- 三条入选文献均完成三线核验。Crossref 记录字段与题名、作者、卷期文章号、出版日期一致，doi.org handle API 均返回 responseCode=1 并指向 MDPI 官网对应卷期文章页。OpenAlex 检索中的命中情况为：10.3390/fire7030074 在 15 组检索中的 6 组命中，10.3390/fire6100399 在 1 组命中，10.3390/fire6010035 来自首轮 `building fire statistics data` 查询的首位命中（该查询用于选题背景，未列入 15 组日志）。
- 本刊自引计数：3 条，落在全局规则 23 允许的 2 至 3 条区间，且全部为近 5 年（2023 至 2024 年）发表。
- 新稿计划引用位置：引言第一段引 McNamara 与 Mell 2024 说明 NFIRS 全国统计用途，引言第二段引 Tan 等 2023 说明火灾统计在定量风险评估中的基础地位与口径差异，讨论损失段引 Rahman 等 2023 说明直接财产损失与经济总成本的口径差别。三条均按 Fire 的 MDPI 格式列入参考文献，并按正文首现顺序编号。
- 证据文件：`_src/nfirs_rev/fire_selfcite/verify_fire_selfcite.py`、`fire_selfcite_meta.json`（Crossref 与 handle 元数据）、`fire_selfcite_search_log_20261226.json`（OpenAlex 15 组检索首轮日志）、`fire_selfcite_search.py`、`fire_selfcite_search2.py`、`fire_selfcite_search3.py`、`fire_selfcite_search4.py`、`fire_selfcite_abstracts.py`、`fire_selfcite_abstracts2.py`。
- 缺口与说明：Semantic Scholar 与 Google Scholar 未跑，记录为检索缺口，三条入选已由 Crossref 与 doi.org handle 两线核实。知网不适用（英文期刊）。OpenAlex 复跑时遇 429 限流，首轮已完整记录。Fire 近 5 年无施工期火灾统计方向文章，本刊自引按主题最接近的三条选取，未硬凑施工主题。
