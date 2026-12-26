# 外部对账 · USFA 2024 与 NFPA 公开估计（施工期火灾统计稿改投 Fire）

> 日期：2026-12-26 ｜ 稿件：施工期火灾统计稿（FISJ-D-26-01296 退稿后改投 Fire，MDPI，ISSN 2571-6255）
> 目的：按 `目标刊推荐_改投.md` 5.2 节第 4 条与 `_src/nfirs_rev/fire_upgrade/upgrade_notes_v1.md` 第六节，复核 NFPA「2017 至 2021 年施工期结构火灾年均 4,440 起」与 USFA 2024 年公开发布估计，并把公开估计与本稿 NFIRS PDR Lite 原始计数做口径桥接与差异分解。
> 读取与复算：2026-12-26 下载原始 PDF 与 HTML 存 `_src/nfirs_rev/fire_upgrade/sources/`，脚本 `q_reconcile_counts.py` 查询 NFIRS PDR Lite 2019 至 2025 特征服务，脚本 `external_reconciliation.py` 逐项断言并输出 `external_reconciliation.json`（17,677 字节，SHA-256 2b3a719fb703d202a28ff8a3215bc4712c5b980e28c91f7c9d4c1f273cf298e5）。

## 一、来源清单与可复核性

| 文件（`sources/` 内） | 发布方与日期 | URL | 字节 | SHA-256 前 12 位 |
|---|---|---|---:|---|
| nfpa_construction_report.pdf | NFPA，Richard Campbell，2023-10 | content.nfpa.org/.../osFiresInStructuresUnderConstruction.pdf | 4,421,310 | 9d175ac06dee |
| nfpa_construction_tables.pdf | NFPA，Richard Campbell，2023-10 | content.nfpa.org/.../osStructuresUnderConstructionTables.pdf | 1,347,286 | ab49ba4e7c32 |
| nfpa_fireloss_2024.pdf | NFPA，Shelby Hall，2025-11 | content.nfpa.org/.../osFireLoss.pdf | 707,368 | 38254bcc499b |
| usfa_residential_fires.html | USFA，2026-09-28 更新 | www.usfa.fema.gov/data-insights/nfirs/archive/residential-fires/ | 79,693 | 10a4361970b6 |
| usfa_nonresidential_fires.html | USFA，2026-09-28 更新 | www.usfa.fema.gov/data-insights/nfirs/archive/non-residential-fires/ | 79,793 | 302e9877e3ce |
| usfa_statistics.html | USFA，2026-07-06 更新 | www.usfa.fema.gov/statistics/ | 108,162 | dbb6235ee7b8 |
| usfa_national_estimate_methodology.pdf | USFA，2012-08 | www.usfa.fema.gov/downloads/pdf/statistics/national_estimate_methodology.pdf | 271,271 | 8f075fc89795 |
| nfpa_methodology_2024_survey.pdf | NFPA，2025-11 | content.nfpa.org/.../MethodologyForFireLoss.pdf | 191,238 | 39180bdd2e2d |
| nfpa_how_estimates_home_structure.pdf | NFPA（方法说明） | content.nfpa.org/.../HowNationalEstimatesAreCalculatedForHomeStructureFires.pdf | 407,776 | 5cce493d9944 |
| usfa_access_nfirs_data.html | USFA，2026-07-07 更新 | www.usfa.fema.gov/data-insights/nfirs/data/ | 60,482 | a87f00c56388 |

完整 SHA-256、页面文本断言与逐项读数均写入 `external_reconciliation.json` 的 `sources` 字段。PDF 页码按文件物理页给出，括号内为印刷页码。

## 二、NFPA 施工期火灾估计复核（2017 至 2021）

- 原文（`nfpa_construction_report.pdf` PDF 第 2 页，印刷第 1 页）：「From 2017 to 2021, local fire departments responded to an estimated average of 4,440 fires in structures under construction per year. These fires caused an annual average of five civilian deaths, 59 civilian injuries, and $370 million in direct property damage.」
- 同页另有两句：「Only 1 percent of all the reported structure fires were in structures under construction, but these fires accounted for 3 percent of the direct property damage in structure fires.」与「Three of every four fires (76 percent) in structures under construction involved residential properties.」
- 年度值（`nfpa_construction_tables.pdf` 表 2，PDF 第 4 页，印刷第 3 页）：2017 年 4,000，2018 年 4,300，2019 年 4,600，2020 年 4,800，2021 年 4,500，五年均值恰为 4,440，2019 至 2021 三年均值 4,633.3。
- 结构属性（表 1，PDF 第 3 页，印刷第 2 页）：合计 4,440（100%）、5 死、59 伤、3.7 亿美元，住宅 3,370（76%）。
- 关键新发现（表 6、表 8、表 9 与表 10 的合计行，例见 `nfpa_construction_tables.pdf` PDF 第 11 页，印刷第 10 页表 8 合计行）：**Total Fires 4,440（100%），Non-confined 3,070（69%），Confined 1,370（31%）**。即 4,440 起中约三成为 confined 火灾。
- 方法注（表册引言，PDF 第 2 页）：「Estimates were derived from the US Fire Administration's National Fire Incident Reporting System (NFIRS) and NFPA's annual fire department experience survey and include proportional shares of unknown or missing data.」同段写明火灾数取整到百位。
- 来源瑕疵记录：表册引言同页把期间写成「2016 to 2020 annual averages」，与报告正文、表 1、表 2 标题与 2017 至 2021 年逐年行矛盾，疑为沿用前版表册文字。对账以报告正文和 2017 至 2021 年逐年行为准，并保留该记录。

## 三、USFA 2024 与 NFPA 2024 公开估计复核

### 3.1 USFA 分项（Fire Estimate Summary Series，2015 至 2024）

- 住宅建筑火灾 2024（`usfa_residential_fires.html`）：343,000 起、2,975 死、9,225 伤、直接损失 11,561,100,000 美元。
- 非住宅建筑火灾 2024（`usfa_nonresidential_fires.html`）：111,900 起、150 死、950 伤、直接损失 3,473,800,000 美元。
- 两项相加（脚本断言）：454,900 起、3,125 死、10,175 伤、15,034,900,000 美元。

### 3.2 NFPA「Fire Loss in the United States During 2024」（Hall，2025-11）

- 总量（PDF 第 2 页，印刷第 1 页）：1,388,000 起火灾、3,920 名平民死亡、11,780 名平民受伤、直接财产损失 190.86 亿美元（表 1 记 19,086 百万美元）。
- 结构火灾（表 1，PDF 第 6 页，印刷第 5 页）：470,500 起、3,170 死、10,335 伤、153.05 亿美元。其中住宅结构火灾 351,000 起、3,000 死、9,330 伤、116.90 亿美元。非住宅结构火灾 119,500 起、170 死、1,020 伤、36.15 亿美元。
- 抽样误差（`nfpa_methodology_2024_survey.pdf`）：2024 年调查样本 22,393 个消防部门，回收 1,968 个（回收率 8.7%），覆盖 8,850 万人（全美人口 26%）。火灾数估计 1,388,000，区间 1,357,000 至 1,419,000，标准误约 2%。

### 3.3 两套公开数字的桥接

- USFA 的估算方法（`usfa_national_estimate_methodology.pdf` PDF 第 8 页，印刷第 2 页，公式 1）：National Estimate of Building Fires = NFIRS raw count of building fires / NFIRS raw count of structure fires × NFPA estimate of structure fires。即 USFA 不是直接用 NFIRS 原始计数，而是用 NFPA 结构火灾估计乘以 NFIRS 建筑对结构的比例。
- 数值桥接：USFA 住宅建筑火灾 343,000 对 NFPA 住宅结构火灾 351,000 为 97.7%，USFA 非住宅建筑火灾 111,900 对 NFPA 非住宅结构火灾 119,500 为 93.6%，USFA 建筑火灾合计 454,900 对 NFPA 结构火灾 470,500 为 96.7%。USFA 的「building fires」大体覆盖 NFPA 的「structure fires」（含 confined 火灾），两者几乎同量级。
- 页面口径提示：USFA `statistics` 页的 10 年序列表给出 2024 年火灾 1,388,000、死亡 3,920、伤 11,780、损失 19,086,000,000 美元，与 NFPA《Fire Loss 2024》一致。同页另有一枚趋势小部件显示 2024 年 1,414,191 起、损失 213 亿美元，与序列表矛盾，本对账采用序列表，并在 JSON 中记录该冲突。

## 四、与本稿 NFIRS 原始计数的口径桥接（2024 年）

本稿口径：NFIRS PDR Lite 特征服务，INC_TYPE 110 至 118 为结构火灾，111 为 building fire，113 至 118 为 confined fires，适用分母剔除 AID 3 至 5（mutual aid given 等协助部门记录）。NFPA 也明确排除 mutual aid given（`nfpa_how_estimates_home_structure.pdf`：「Reports for incidents in which mutual aid was given are excluded from NFPA's analyses.」）。

| 指标 | 公开全国估计（2024） | 本数据原始计数（2024，不含 AID 3 至 5） | 估计÷原始计数 |
|---|---:|---:|---:|
| 全部火灾 | 1,388,000（NFPA） | 950,352（INC_TYPE 1xx） | 1.461 |
| 结构火灾（110 至 118） | 470,500（NFPA） | 304,919 | 1.543 |
| 建筑火灾（USFA 住宅加非住宅） | 454,900（USFA） | 304,791（111+112+113 至 118） | 1.492 |

- 2024 年本数据原始结构火灾 468,594 条（含 AID 3 至 5），与 NFPA 结构火灾估计 470,500 只差 0.4%，但这是协助部门记录的重复放大造成的表面接近。AID 3 至 5 占结构火灾记录的 34.9%，占 type 111 记录的 50.3%（283,655 条中适用分母 141,104 条）。与 NFPA 排除 mutual aid given 的口径对齐后，全国估计约为原始无协助记录的 1.46 至 1.54 倍，这正是全覆盖调查抽样外推与 NFIRS 自愿报送覆盖不足的量级。
- NFIRS 覆盖：NFPA 方法说明写明「Roughly two-thirds of U.S. fire departments participate, although not all of these departments provide data every year.」USFA 数据页面另写明「Using raw NFIRS data as a count of fires and associated deaths, injuries and dollar loss is not a proper use of the PDR.」
- USFA 口径提醒：USFA 的 building fire 估计（454,900）大体对应含 confined 的结构火灾，不能把本稿 type 111（不含 confined）的 141,104 直接与它相除。

## 五、施工期计数差异分解

### 5.1 本稿计数

- 适用分母（111，报告部门，AID 1、2、N）中的施工期（STRUC_STAT=1）建筑火灾：2019 至 2021 年 5,334 起，年均 1,778 起，占适用分母 409,032 起的 1.30%。2019 至 2025 年 12,758 起，年均 1,822.6 起，占 963,329 起的 1.32%。
- 全部结构火灾类型（110 至 118，含协助记录）中 STRUC_STAT=1 的记录 2019 至 2025 年共 13,877 条，年均 1,982.4 条。其中 111 为 13,078 条，112 为 468 条，confined（113 至 118）仅 331 条。
- 981 审计（前一轮）：confined 且 PROP_USE=981 的记录 2019 至 2025 年 956 条，年均 136.6 条。

### 5.2 分解

| 项目 | 数值 | 说明 |
|---|---:|---|
| NFPA 施工期估计（2017 至 2021） | 4,440 起/年 | 含非 confined 与 confined 两部分 |
| — Non-confined | 3,070 起/年（69%） | 与 type 111 适用分母可比的部分 |
| — Confined | 1,370 起/年（31%） | confined 火灾只填基本模块，不设 building status 字段，本稿分母按设计不含此类 |
| 本稿适用分母，2019 至 2021 年均 | 1,778 起/年 | 同 4,440 之比 2.50，同 3,070 之比 1.73 |
| 乘以整体外推系数 1.461 至 1.543 | 2,597 至 2,744 起/年 | 与 3,070 相比低 11% 至 15% |
| 残差（3,070 减 2,744 至 2,597） | 326 至 473 起/年 | 时间窗（2017 至 2021 对 2019 至 2021）、类型边界（112 等）与抽样误差（火灾数标准误约 2%）可解释的部分 |
| 全部结构类型 STRUC_STAT=1 原始记录（年均） | 1,982.4 条/年 | 与 3,070 之比 1.55，与 4,440 之比 2.24 |

- 结论一：4,440 与约 1,800 的落差不是 building status 字段漏填造成的。主项是 NFPA 估计本身的口径与外推。约 31%（1,370 起/年）为 confined 分量。余下 3,070 起/年的非 confined 分量与 2,600 至 2,740 起/年同量级，后者是原始计数经整体外推系数（1.46 至 1.54）放大所得。残差约 11% 至 15%，可由时间窗、类型边界和 NFPA 调查抽样误差解释。
- 结论二：confined 分量是 NFPA 按未知数据比例分摊的估计（方法说明：「For most fields other than Property Use and Incident Type, NFPA allocates unknown data proportionally among known data.」），不是可直接逐条核对的 building status=1 记录。本数据中带 STRUC_STAT=1 的 confined 记录 7 年仅 331 条，以 PROP_USE=981 识别的施工场地 confined 记录 7 年 956 条（年均 136.6 条），均远低于 1,370 起/年，说明该分量属外推而非可直接计数。
- 结论三：本稿对 building status 完整性的结论不受影响。适用分母 99.99% 完整，12,758 起是 NFIRS 原始记录的最低可计数，全国估计层面的量级差由抽样外推和 confined 口径解释。

## 六、对 Fire v1 稿件改写的具体影响

1. 讨论 4.2 改写：删除「Two differences are plausible and both lie outside the building-status field」后把第二点从定性改为定量，写明 NFPA 4,440 的构成（3,070 非 confined 与 1,370 confined）、非 confined 可比分量，以及原始计数经整体外推系数后的量级（约 2,600 至 2,740 起/年）。原句「The difference between our recorded count and the NFPA estimate should therefore be attributed to participation and record coverage at the department level」须改为：差异来自全国估计的抽样外推和 confined 分量口径，而不是 building status 字段缺失。
2. 引用更正：4,440 起/年只出自 NFPA 报告（Campbell 2023，原稿文献 [5]）及其支持表册，原稿把 [6]（Hall 2025）与 [5] 并列引用 4,440 不妥，[6] 应只用于 2024 年全国总量（1,388,000 起、470,500 起结构火灾等）。
3. 新增文献（Fire 格式，待 v1 参考文献表按首现顺序编号）：
   - National Fire Protection Association. Fires in structures under construction: Supporting tables; Campbell R, October 2023.
   - US Fire Administration. Residential building fire estimate summaries (2015 至 2024). https://www.usfa.fema.gov/data-insights/nfirs/archive/residential-fires/（accessed 26 December 2026）
   - US Fire Administration. Nonresidential building fire estimate summaries (2015 至 2024). https://www.usfa.fema.gov/data-insights/nfirs/archive/non-residential-fires/（accessed 26 December 2026）
   - US Fire Administration. National estimates methodology for building fires and losses. August 2012.
   - National Fire Protection Association. Methodology used for calculating national estimates from NFPA's 2024 fire experience survey. November 2025.
4. 数据与背景句：USFA 数据页面写明 NFIRS 自 2026 年 1 月停止使用，消防部门报送转入 NERIS，2025 年是 NFIRS PDR 的最后一个年份。Fire v1 在数据来源、讨论与数据可得性处各加一句，说明 2019 至 2025 是 NFIRS 系列的末段窗口，这一点与「为何选 2019 至 2025」相扣。
5. 适用边界与不确定度补充：原始 NFIRS 记录不是全国估计，USFA 明言原始计数不应用于直接报全国火灾数。本文结论限定在「记录层可计数」与「组间比较」，与 NFPA 或 USFA 全国估计的对照只在分组量级上做。NFPA 2024 年消防调查回收率 8.7%，火灾数估计标准误约 2%。
6. 摘要与结论：把「1,800 起/年对 NFPA 4,440」的表述限定为「记录层计数」对「全国估计」，并保留 1.32% 份额与适用分母 99.99% 完整率两项主结果。不得写「约为 NFPA 估计的四成」而不交代 confined 与外推口径。

## 七、未改项与下一步

- 对账范围只覆盖外部估计复核。未改 `FSJ_Manuscript.docx`、原始数据、`目标刊推荐_改投.md`、`创新性评估.md`、`本刊自引检索与核验_Fire.md`、在投锁、投稿台账与其他候选稿件，未投稿，未推飞书。
- 新增：`_src/nfirs_rev/fire_upgrade/sources/`（10 个原始文件）、`q_reconcile_counts.py`、`reconcile_counts.json`、`external_reconciliation.py`、`external_reconciliation.json`，以及本文件 `Desktop/Fire Safety Journal-施工期火灾大修/外部对账_USFA_NFPA.md`。
- 下一步（Fire v1）：按 `目标刊推荐_改投.md` 5.1 与 5.2 节与 `upgrade_notes_v1.md`，写 `Manuscript_fire_v1.md`（摘要不超过 200 词、Highlights、声明齐全，改正原稿 13,877/2,040 为 13,078/1,941），落实上面第六节的 4.2 节改写与新增文献，随后更新数字对账、STROBE 英文清单、图件与门禁，并组织门 B 三家不同厂商对抗审稿。无新硬阻塞。
