# AI使用记录（Manuscript_en_v3.2_Buildings.md）

- 稿件：Construction-Phase Building Fires in the United States, 2019–2025: Applicable-Denominator Counts, NFIRS Building-Status Validity, and Decision Benchmarks for Construction Fire Safety
- 目标刊：Buildings（MDPI，ISSN 2075-5309），Article（改投目标，换刊冻结中）
- 记录日期：2027-01-01
- 对应当前稿：Manuscript_en_v3.2_Buildings.md（369 行、65,462 字节、SHA-256 745c85f65b6e9348abc447690637f1b7112f8c0be08ef6837496784b958b9e43）

| 用途 | 工具或模型与版本 | 输入与产出 | 人工核验方式与结果 | 是否用于稿件 |
|---|---|---|---|---|
| 文献检索与阅读 | paper_search、reference_verify、cite_verify、retraction_check（Crossref、OpenAlex、Europe PMC、PubMed） | 29 条参考文献的题录、DOI 与卷期页，含 4 条 Buildings 本刊自引（DOI 10.3390/buildings14113372、10.3390/buildings15193453、10.3390/buildings16102013、10.3390/buildings16132655） | 自引逐条经 DOI 核验 4/4 ok 并在正文实质引用，落为新号 [5][6][7][23]，记录在 目标刊推荐_改投_Buildings_20270101.md，未发现编造条目 | 是，作为 L337 起 References |
| 代码与统计 | AI 辅助撰写分析代码草稿，Python 3.14.7 | 冻结公开数据与聚合输入上的分母核对、交叉表、bootstrap、趋势模型、决策量折算与敏感性分析，脚本 compute_upgrade_v3_decision_data.py、check_numbers_en_v3.2_Buildings.py、verify_manuscript_v3_2.py 等 | 决策量底稿 31 项断言 0 失败（含输入文件 SHA-256），数字对账 190 项断言 0 失败，稿件独立核验 172 项断言 0 失败，记录在对应 result JSON 与 _out.txt | 是，脚本与派生表将随 v3.2 材料同步公开仓库 |
| 图表 | Python 绘图脚本，Figure 1 至 Figure 4，600 dpi TIFF 与源数据 | 覆盖率、981 审计、正常使用对照、新增决策量与外部基准面板 Figure 4 | Figure 4C 源数据为冻结文件 upgrade_v3_decision_data.json，图注（L304）已核对数字，门 A v3.2 逐页目检 PASS 17 页 | 是 |
| 文字润色与翻译 | AI 辅助英文语言编辑与结构整理（Fire v2 至 Buildings v3.2），输出由作者与独立模型复核 | 摘要 158 词、引言贡献前置、Discussion 围绕施工与运营消防管理重写、声明节按 MDPI 格式 | writing_check 通过，gate_text 对 v3.2 稿 FAIL 0 / WARN 0，Cover Letter 与 Title Page writing-gate PASS，AI 率 10.4 low、防御性命中 0，主稿 writing-gate 按门禁轮统一执行 | 是，已在稿件披露 |
| 独立对抗审稿 | DeepSeek deepseek-v4-pro、Zhipu glm-4-flash、本地 Ollama Qwen2.5-7B-Instruct（Buildings v3.1 首轮三家不同厂商），以及 v2 门 B 第二轮四家不同厂商 | Buildings v3.1 首轮原始回复存 _src/nfirs_rev/buildings_upgrade，v2 四家原始回复与元数据存 _src/nfirs_rev/fire_v2/gateB_fire_v2_* | Buildings v3.1 首轮 DeepSeek 报 P0 1 项与 P1 4 项，Zhipu 与本地 Qwen 判 P0 CLEARED，SiliconFlow HTTP 401 不可用并如实记录，记录在 对抗自审_en_v3.1_Buildings_2027-01-01.md。v3.2 已修 P0 与 P1，三家独立复评待错峰执行，本记录不以其替代 | 仅作审改意见，不进稿 |
| 换刊升级与文档生成 | AI 助手按 2026-12-30/31 与 2027-01-01 用户令完成 v3.0 至 v3.2 构建、重编号、修订、STROBE、模板重排与论证链自检 | build_manuscript_v3.py、renumber_refs_v3_1_buildings.py、build_en_v3_2_buildings.py、build_strobe_v3_2_buildings.py、build_buildings_submission_docx_v3_2.py 等生成 Manuscript_en_v3.2_Buildings.md 与 v3.2 投稿 DOCX/PDF、STROBE_checklist_en_v3.2_Buildings.md 与本文件 | 构建与核验断言 0 失败（稿件 172 项、数字对账 190 项、STROBE build 166 项与 verify 102 项、模板重排 26 项），未改 Fire v2 投稿包、原始数据与公开仓库 | 是，文档与声明字段 |

## 披露声明

- 目标刊要求与声明原文：MDPI 通用出版伦理要求披露生成式 AI 使用，目标刊推荐记录该项为待投前按 MDPI 页面复核（2027-01-01）。稿件 Use of Artificial Intelligence 节（L334 至 L336）原文：An AI-based assistant was used for language editing, for drafting parts of the analysis code, and for assembling tables. All statistics were recomputed independently, cross-checked against the frozen analysis outputs, and verified by the author, who takes responsibility for the content.
- 数据、文献与审稿意见：所有文献经注册库核验，数字经脚本对账，不编造数据、DOI 或审稿意见，AI 审稿输出不进入稿件。

## 责任

- 作者已逐段阅读并核对：2026-12-31 作者确认全权授权流水线自主推进（回复「我看没什么问题」），并确认英文 SCI(E) 投稿一作与通讯均为 Chengxuan Wang 本人，通讯邮箱 16263597@cumt.edu.cn，2026-12-30 批准新版手册按需重读与轻量上下文令。作者身份按 2026-12-30 用户令（四）为 Chengxuan Wang 单一作者兼通讯作者。
- 作者对全部估计与结论承担最终责任。AI 助手只承担文献核验、代码草稿、文字润色、审稿组织与文档编辑。
