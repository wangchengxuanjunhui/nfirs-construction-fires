# 数字对账 en v3.2 Buildings（2027-01-01，R-08 第③步，门 B 首轮 P0 与 P1 修复）

对象：施工期火灾改投稿件 `Manuscript_en_v3.2_Buildings.md`（由冻结 v3.1 做 9 处定点修复生成，修复门 B 首轮 P0 一项与 P1 四项，其余数字与结论未改）。

源稿：`Manuscript_en_v3.1_Buildings.md`，63,958 字节，367 行，SHA-256 bdf17a45ea06510360d0a8d8d816a2fbe66ca4403c4893b4af9d912cb6c363dd。

输出：`Manuscript_en_v3.2_Buildings.md`，65,462 字节，369 行，SHA-256 745c85f65b6e9348abc447690637f1b7112f8c0be08ef6837496784b958b9e43，写 `_src/nfirs_rev/buildings_upgrade` 与桌面材料目录两处且逐字节一致。

构建脚本：`build_en_v3_2_buildings.py`（9 处替换均先断言唯一匹配，断言 0 失败）。

数字对账：`check_numbers_en_v3.2_Buildings.py`、`check_numbers_en_v3.2_Buildings.json`、`check_numbers_en_v3.2_Buildings_out.txt`，190 项断言 0 失败（10 组：A_structure 25、B_table1 26、C_trends 18、D_naive_benchmarks 23、E_code981 12、F_characteristics 19、G_loss 17、H_external 25、I_sensitivity 9、J_discussion_conclusions 16）。相对 v3.1 更新 H 组修复数值断言。

修复数值：分母外记录 2,297,579 等于 confined 1,222,268 加 non-confined 1,075,311，后者含 968,782 条 AID 3 至 5 的 type 111、104,527 条 type 112 与 2,002 条 type 110。type 112 纯口径 13,226 起即 12,758 加 468，年均 1,889.4 起，占 3,070 的 61.5%，比值 1.625。广义口径 13,546 起，再含 320 条 AID 3 至 5 且 building status 等于 1 的 type 111，年均 1,935.1 起，63.0%，比值 1.586。残差 326 至 473 以 2019–2021 均值 1,778.0 为基，2019–2025 均值 1,822.6 下为 258 至 408。损失份额 2.93% 的分母为 applicable building-fire loss。删除无出处的抽样误差约 2% 句，改述 2024 年 NFPA 调查回复率 8.7%（1,968 of 22,393）与覆盖人口 88.5 million。

独立核验：`verify_manuscript_v3_2.py` 与 `verify_manuscript_v3_2.json`，172 项断言 0 失败，含摘要 158 词、29 条文献、7 表 4 图、6 关键词、单一作者与通讯邮箱。

范围确认：未改 v3.1 与 v3.0 稿件、Fire 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-08 保持未完成。STROBE v3.2、模板重排、门 A 逐页、门 C 与 paper_quality_gate 已完成，下一步门 B 至少 3 家不同厂商独立复评确认 P0 清零，随后完成投稿检查记录。
