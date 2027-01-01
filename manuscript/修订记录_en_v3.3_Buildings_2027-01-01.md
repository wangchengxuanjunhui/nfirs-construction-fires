# 修订记录：Buildings v3.3（R-08，门 B v3.2 复评 P1 与 P2 小修）

日期：2027-01-01。依据：2026-12-30 新版手册第十与十二节、论文逻辑与AI使用自检、论文要求总纲。新版手册已读（2026-12-30）。

## 一、版本信息

- 源稿：Manuscript_en_v3.2_Buildings.md（369 行、65,462 字节、SHA-256 745c85f65b6e9348abc447690637f1b7112f8c0be08ef6837496784b958b9e43）。
- 新稿：Manuscript_en_v3.3_Buildings.md（67,641 字节、67,320 字符、摘要 170 词、SHA-256 17e9a60ed143ac2ed0c99bfa71fd6351e1370c8445acdde248a468b74a334ca8），材料目录与 _src 两份逐字节一致。
- 构建脚本：build_en_v3_3_buildings.py，由冻结 v3.2 做 31 处定点替换，每处替换前断言唯一匹配。

## 二、逐项修复

1. P1-1（excess 与 Detection gap 听似因果）：摘要、2.6、3.5、Table 2 行与表注、4.3、结论与 Figure 4 说明改为 normal-use reference profile 下的关联性算术差，写明是 event-difference count，原 excess 与 Detection gap 措辞零命中。
2. P1-2（loss decision band 含义过强）：2.6、3.5、3.6 节题、Table 2 行与表注、4.3、4.6、结论与 Figure 4 说明改为 skew-sensitivity band，写明 99% 缩尾上限为第 99 百分位 US$1,507,020，最大 1% 火灾占施工期损失 63.5%，该带不是决策规则也不是可避免损失估计。
3. P1-3（放大系数与残差解释）：3.7、4.4 与 Table 6 表注写明 2024 年放大系数是全国全灾种系数而非施工期专属，残差同时含施工期特有报告差异、类型边界与缩放系数差异，不是漏报的直接测量。
4. P2（Table 6 总量行）：NFPA 2017–2021 总量行标注 context only 与 includes confined。
5. P2（type 110 零值）：3.1 与 Table 6 表注写明无 type 110 记录 building status = 1，2,002 条 type 110 中 187 条有状态填报，断言 13,877 等于 13,078 加 468 加 331 且 type 110 贡献为 0。
6. P2（Table 5 舍入）：表注写明未舍入年度损失合计 US$1,805,768,902（US$1,805.8 million），表内舍入后年度值合计 US$1,805.7 million。
7. P2（record-type composition 限定）：3.1 节题加 of Record-Type Composition，摘要加 a difference that reflects record-type composition，4.1 写明适用分母内完整度是该记录类型构成的属性。

## 三、口径核验

- check_numbers_en_v3.3_Buildings.py：199 项断言 0 失败，11 组（A_structure 25、B_table1 26、C_trends 18、D_naive_benchmarks 23、E_code981 12、F_characteristics 19、G_loss 17、H_external 25、I_sensitivity 9、J_discussion_conclusions 16、K_v33_gateB_fixes 9），结果 JSON 与 out.txt 落盘。
- verify_manuscript_v3_3.py：179 项断言 0 失败，摘要 170 词未超 Buildings 上限 200 词，标题、单一作者兼通讯、6 关键词、7 表 4 图 29 文献与 4 条 Buildings 自引未变。
- 未改数值、表图结构与结论，只改措辞、口径说明与表注。
- writing_check 通过（破折号 0、分号 0），gate_text FAIL 0 / WARN 0。

## 四、经验库学习应用

1. 根因（编辑初筛退稿与新颖性不足）→ 对策：保留决策量与外部基准对照，v3.3 进一步限定放大系数非施工期专属与残差含义，避免把外部对照读成精确测量。
2. 根因（口径混用与数字漂移）→ 对策：31 处替换全部经 199 项断言复核，Table 5 舍入差与 type 110 零值写清口径并落成断言。
3. 根因（结论强度超过证据与措辞引起因果误读）→ 对策：excess 与 Detection gap 改为 normal-use reference profile 下的关联性算术差，loss decision band 改为 skew-sensitivity band 并写明缩尾依据。

## 五、未改动与下一步

未改 v3.2 稿件、v3.1 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-08 保持未完成。下一步按 v3.3 重锚 STROBE、重出 Figure 4 标签、模板重排 DOCX 与 PDF、门 A 逐页、门 C 与 paper_quality_gate，随后公开仓库推送匿名回读与投稿包重建终检并提交。
