# 对抗自审（Gate B）复评记录：Buildings v3.2 三家不同厂商独立审稿（R-08）

日期：2027-01-01。依据：2026-12-30 新版手册第十与十二节、论文逻辑与AI使用自检与新要求总纲。审稿对象：Manuscript_en_v3.2_Buildings.md（369 行，65,462 字节，SHA-256 745c85f65b6e9348abc447690637f1b7112f8c0be08ef6837496784b958b9e43）。目标刊：Buildings（MDPI，SCIE，JCR Q2 Engineering Civil 二手，中科院 2025 工程技术 3 区 二手，IF 3.4，APC CHF 2,600）。本轮为 v3.1 首轮门 B 的复评，v3.2 已修首轮 P0 一项与 P1 四项。

## 一、审稿厂商与调用情况

- DeepSeek deepseek-v4-pro（对抗审稿）：成功，用时 177.9 秒，回复 8,393 字符，finish_reason=stop，提示词 SHA-256 9f636268370b4434…，原始回复 gateB_buildings_v3_2_deepseek_raw.json。
- Zhipu glm-4-flash（独立审稿）：成功，用时 21.1 秒，回复 3,315 字符，finish_reason=stop，提示词 SHA-256 7b54513a808fb5cf…，原始回复 gateB_buildings_v3_2_zhipu_raw.json。
- 本地 Ollama Qwen2.5-7B-Instruct（Alibaba Qwen 系开源模型，独立审稿）：成功，用时 1823.7 秒，回复 5,795 字符，finish_reason=stop，prompt_eval_count 25309，eval_count 1295，提示词 SHA-256 187188d73935dc12…，原始回复 gateB_buildings_v3_2_localqwen_raw.json。

三家为 DeepSeek、Zhipu、Alibaba Qwen 系三家不同厂商，在错峰时段（18:00 后）同时调用，三家均成功返回。

## 二、各家结论

- DeepSeek：Verdict 为 Major revision before submission，P0 CLEARED，未发现 P0。v3.2 五项修复逐条判 FIXED：分母构成为 2,297,579 等于 1,222,268 受限火灾加 1,075,311 非受限记录，13,226 与 13,546 双口径，残差 326 至 473 以 2019–2021 均值为基并补 2019–2025 口径 258 至 408，损失份额 2.93% 分母为 applicable building-fire loss，无出处约 2% 抽样误差句已删除且旧数 2,040 与 1,119 与 96.2% 与 artefact 零命中。P1 三项：其一，摘要与 Table 2 的 excess detector-absent events 与 Detection gap 听似因果，建议加 associated 或改为 normal-use reference profile 下的算术差。其二，loss decision band 实为原始均值差与 99% 缩尾均值差的偏态敏感带，称 decision band 过强，建议改称 skew-sensitivity band 或说明 99% 缩尾依据。其三，2024 年全国与 NFIRS 放大系数不是施工期专属，残差 326 至 473 还含施工期特有的报告与缩放差异，正文应更醒目写明。P2 三项：Table 6 中 NFPA 总量行标为仅作背景语境，写明 type 110 的 status=1 为零或并入全量说明，Table 5 年度舍入合计 1,805.7 与总计 1,805.8 的未舍入输入再核。算术核验清单全部通过，整体算术与一致性正确。
- Zhipu glm-4-flash：Verdict 为 Accept，P0 CLEARED，未发现 P0 与 P1 与 P2。v3.2 五项修复逐条判 FIXED，算术与一致性检查正确，认定贡献显著强于原始表格与朴素基准，结论未超证据，落在 Buildings scope 内且 v3.2 升级实质。
- 本地 Qwen2.5-7B-Instruct：五项修复逐条判 FIXED，算术与一致性检验正确，Verdict 为 ready for submission after addressing the P1 and P2 issues。其 P0 段写 P0 REMAINS 一项，称稿件把建筑状态缺失说成分母性质而非报告问题，涉嫌高估字段完整度。P1 一项，称外部残差应更谨慎，不应解释为直接测量漏报。P2 一项，称敏感性分析解释可更详。

## 三、主控裁定

逐条对照 v3.2 原文。L71 节题 Building-Status Coverage Is a Denominator Property，L73 写明 963,329 条报告部门填报的 type 111 建筑火灾中 963,232 条有建筑状态（99.99%），仅 97 条缺失（0.01%），L75 与 L182 写明分母外 2,297,579 条由 1,222,268 条受限火灾（types 113–118）与 1,075,311 条非受限记录构成，后者含 968,782 条 AID 3–5 的 type 111 与 104,527 条 type 112 与 2,002 条 type 110。原文是把缺失归因于记录类型构成并以报告部门 type 111 内 99.99% 覆盖率给出实证，未声称不存在报告误差，且本地 Qwen 自身也判定分母构成正确。故该项 P0 不成立，按措辞澄清降为 P2，v3.3 可在节题或摘要补 record-type composition 限定词。
DeepSeek P1-1 属实，摘要与 Table 2 与 Figure 4 的 excess 与 Detection gap 措辞与正文的关联性声明有张力，接受列 v3.3 改为关联性算术措辞。DeepSeek P1-2 属实，loss decision band 的处方式含义强于实质，接受列 v3.3 改称 skew-sensitivity band 并写明 99% 缩尾依据。DeepSeek P1-3 与本地 Qwen P1 指向同一问题，属实，接受列 v3.3 写明放大系数非施工期专属且残差还含施工期报告与缩放差异。P2 六项合并记录，Table 6 总量行标注与 type 110 说明与 Table 5 舍入复核与措辞澄清列为 v3.3 可选小修。

## 四、当前判定

门 B v3.2 复评：DeepSeek 与 Zhipu 明确 P0 CLEARED，本地 Qwen 标 P0 REMAINS 一项经主控对照原文裁定不成立并降为 P2，有效 P0 合计 0 项，达到至少 3 家不同厂商独立复评 P0 清零条件。P1 三项列 v3.3 小修，属措辞与口径澄清，不改变数值、表图与结论，不阻断门 B 的 P0 清零结论，但按高标准须在投稿前落实。P2 合并六项列 v3.3 可选小修。
未改 Manuscript_en_v3.2_Buildings.md（SHA-256 745c85f65b6e9348abc447690637f1b7112f8c0be08ef6837496784b958b9e43 未变）、v3.1 与 v3.0 稿、投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-08 保持未完成。下一步本地完成 v3.3 小修并重跑 manuscript 核验、数字对账、STROBE 锚点、模板重排与门 A 逐页、门 C、paper_quality_gate，随后公开仓库推送匿名回读与投稿包重建终检，按 Buildings 流程提交并上锁。

## 五、记录自检

本记录 writing_check 通过（破折号 0、分号 0），gate_text FAIL 0 / WARN 0。
