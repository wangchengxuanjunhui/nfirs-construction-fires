# 门 C 机械检查记录 · Fire 投稿排版 v2

> 日期：2026-12-26 ｜ 对象：`Manuscript_fire_v2_Fire_submission.docx`（756,248 字节，SHA-256 `32376d06c2ef26e768875ea476a8b6d0cfa91463f9a91e2e5ede9ea1995a7d94`）
> 命令：`python ~/.dsh/skills/submission-gate/scripts/gate_text.py <排版DOCX>`，输出存 `_src\nfirs_rev\fire_v2\typeset\gate_text_fire_v2_submission.txt`（1,002 字节，UTF-8，SHA-256 `666a21cf7ec83c7e41466b188ea4d01238a0304baac7c1c11ad1023a9c7d6650`）。

## 检查结果

- 退出码 0，结论“可交付（WARN 需人工判）（FAIL 0 / WARN 0）”，全文 45,445 字。
- T1 整段正文入表：未命中。T2 有 bibitem 无 cite 与悬空引用：未命中。T3 摘要数字正文缺失：未命中。T5 图件缺失：未命中。T6 未完成标记：未命中。
- 需要人眼核对的口径清单列 4 条，逐条核对为正常样本量声明。第 1 条为 Table 3 标题的 n = 7 years 年度数说明。第 2 条为 Table 4 标题的 n = 963,329 适用建筑火灾分母。第 3 条为 3.3 节 1,740、956、637、147 与 12,912 的 981 子集计数。第 4 条为 Table 5 比较的两组 n = 12,758 与 n = 803,863。四条均与阶段 2/3 结果及主稿一致，无冲突，无需修改。

## 附随核验

- `verify_fire_submission.py` 核验：6 张表逐格与源稿一致，3 张图内嵌，25 条参考文献齐全，摘要 200 词，数字 token 源稿 1,395 个全命中，DOCX 仅多 2 个单位上标“1”，无 Markdown 残留。
- PDF 14 页，版心越界块 0，缺字页 0，41 个关键数值全部命中。
- `paper_quality_gate.py` 对阶段 3 目录复跑 PASS 100/100，源稿 SHA-256 `e07e7d3884b2c2f55cbab543a96129c6d3386a7e11641f439d8ffb5acd52c8db` 未变，未投稿。
