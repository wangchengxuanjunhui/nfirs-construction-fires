# 门 C 机械检查记录 · Buildings v3.3 投稿主稿

- 日期：2027-01-01（新版手册已读（2026-12-30））
- 对象：Manuscript_en_v3.3_Buildings_submission.docx（1,126,547 字节，SHA-256 77bfcef51e7aa61ac9731edd467f77f329ff3507ffdee8e48c7665b1ebe825da）
- 命令：python ~/.dsh/skills/submission-gate/scripts/gate_text.py <投稿主稿 DOCX>
- 输出：_src/nfirs_rev/buildings_upgrade/gate_text_buildings_v3_3_submission.txt（2,458 字节，SHA-256 9c8e2c514b746d5bdd8e0ba6155e9ce417258c7880f7d6b293d8ba21ea57cfa6）

## 门 C 检查结果

- 退出码 0，结论“可交付（WARN 需人工判）（FAIL 0 / WARN 0）”，全文 58,592 字。
- T1 整段正文入表、T2 有 bibitem 无 cite 与悬空引用、T3 摘要数字正文缺失、T5 图件缺失、T6 未完成标记均未命中。
- 需要人眼核对的口径清单 6 条，逐条核对与数字对账 v3.3 及主稿一致，无不一致。
  1. Highlights 与摘要的 3.385 倍与 97.4%（code 981 misses 97.4%）与升级底稿一致，原始结构火灾分母低估 70.5%，倍数 3.385。
  2. Methods 的“Three naive benchmarks were defined before manuscript drafting”为预设基准声明，与分析计划锁定一致，v3.3 未改。
  3. Table 3 标题 n = 963,329 为适用建筑火灾分母（type 111 且 reporting department），与数字对账 v3.3 一致。
  4. Results 中 3,260,908 条结构火灾记录里代码 981 计 1,740 条，其中 956（54.9%）confined、637 为 type 111、147 为 type 112，三项合计 1,740，勾稽一致。
  5. Table 4 比较 n = 12,758 施工期建筑火灾与 n = 803,863 正常使用建筑火灾，与冻结结果一致。
  6. Table 7 年度趋势模型 n = 7 years，为 2019–2025 年数，正常。

## paper_quality_gate 结果

- 命令：python _ops/scripts/paper_quality_gate.py <材料目录>
- 退出码 0，结论 PASS：创新性 40/40、学术性 30/30、论文质量 30/30、总分 100/100，检查项全部通过。报告 Quality_gate_report.md（2027-01-01 18:57）。
- 投稿主稿 DOCX 哈希 77bfcef5… 与源稿 Manuscript_en_v3.3_Buildings.md 哈希 17e9a60e… 与 PDF 哈希 3a4073ac… 检查前后一致。

## v3.3 修订措辞 DOCX 文本层抽查

- 命中：normal-use reference profile 7 次，event difference 4 次与 event-difference 1 次，skew-sensitivity 11 次，1,507,020 3 次，63.5% 4 次，76.1-fold 6 次，context only 1 次，type 110 10 次，13,877 1 次，13,078 2 次，331 3 次，1,805,768,902 1 次，1,805.7 1 次，Record-Type Composition 1 次，record-type composition 2 次，arithmetic difference of 366.9 4 次。
- 零命中：Detection gap、loss decision band、excess detector-absent、Excess (vs normal。decision rule 1 次为否定句“该带不是决策规则”，符合 P1-2 修订意图。

## 本轮边界

未改 v3.3 稿件与 v3.2 投稿包与原始数据与公开仓库与投稿锁台账与 A 车道与 PROGRESS.md，未投稿未上锁，R-08 保持未完成。下一步公开仓库 v3.3 同步与匿名回读一致，随后重建 v3.3 投稿包并终检后提交。
