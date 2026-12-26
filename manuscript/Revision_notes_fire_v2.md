# 修订记录 · Manuscript_fire_v1 → Manuscript_fire_v2

- **目标刊**：Fire（MDPI），Article。
- **审稿依据**：`对抗自审_fire_v1.md`（门 B 初评，四家不同厂商，综合判 Minor revision before submission，P0 清零，P1 七项，P2 五项）。
- **稿件**：`Manuscript_fire_v2.md`（52,021 字节，314 行，SHA-256 e07e7d3884b2c2f55cbab543a96129c6d3386a7e11641f439d8ffb5acd52c8db）。v1 原稿（46,556 字节，306 行，SHA-256 43725514…08f8ae55）未改。
- **生成脚本**：`_src\nfirs_rev\fire_v2\build_manuscript_fire_v2.py`（56,663 字节，SHA-256 3c23ee94…a987ed）。

## 一、P1 落实

1. **P1-1 分母拆解透明度**。2026-12-26 对 ArcGIS 服务只读计数，新建 `q_denominator_breakdown.py` 与 `denominator_breakdown.json`。3.1 节新增 L65 段：分母外 1,075,311 起 = 968,782 起援助部门 type 111 + 104,527 起 type 112 + 2,002 起 type 110。分母外已填 118,246 = 确诊受限 55,237（4.5%）+ type 112 37,399（35.8%）+ 援助 type 111 25,423（2.6%）+ type 110 187（9.3%）。表 1 注 L158 补总量拆分。4.1 节 L105 限定为记录类型构成，摘要、结论与 Highlights 不再写「artefact」。
2. **P1-2 外部对账**。4.3 节 L113 与 L115 改写：1.461 至 1.543 明示为 2024 年口径的示意性放大，不是估计。残差 326 至 473 起/年归于时间窗（2017–2021 对 2019–2021）与类型边界（非 confined 分量含 type 112）。删除「plausibly explained by ... survey sampling error」句，改为采样误差约 2%（约 60 起）量级过小，不作为解释。表 6 注 L246 补 2024 因子为示意性应用的说明。
3. **P1-3 趋势措辞**。摘要 L17、3.2 节 L71、3.6 节 L99、4.7 节 L137 与结论 L141 统一为未检出统计显著的单调趋势，计数模型受过度离散影响（Pearson 离散度 28.63，Poisson 标准误被低估）。表 3 表注 L192 补等离散假设与推断以负二项和 OLS 为主。
4. **P1-4 损失换算**。3.5 节 L95 改「As illustrative arithmetic」，明示不是超额或可避免损失估计，并并列 99% 缩尾均值 66,688 与中位 2,000。摘要 L17 与结论 L141 同步。4.5 节 L127 改「illustrative arithmetic rather than an estimated excess burden」。
5. **P1-5 数据可用性**。L278 改为公开仓库 https://github.com/wangchengxuanjunhui/nfirs-construction-fires，含脚本、派生表、图件与稿件文件，删除「upon acceptance」。联合集个体记录仍可从作者获取。
6. **P1-6 2025 年剔除敏感性**。新建 `compute_v2_sensitivity.py` 与 `v2_sensitivity.json`。2019–2024 剔除 2025 后：计数 Poisson +1.07%/年（95% CI −0.03 至 2.17，p = 0.056，离散度 24.63），负二项 +1.03%（p = 0.646），对数 OLS +1.14%（p = 0.705，R² = 0.040），占比 Poisson +0.90%（p = 0.098，离散度 2.09）。同剔 2020 与 2025：计数 Poisson +0.16%（p = 0.787），占比 Poisson +1.14%（p = 0.053）。3.2 节 L71、3.6 节 L99 与表 3 新增 6 行（L185 至 L190）写入。
7. **P1-7 2.2 倍均值比较对象**。3.5 节 L91 改为「2.2 times the US$63,925 mean for all applicable building fires」，主对照仍为正常使用建筑（65,691 美元，L91）。摘要 L17、4.5 节 L127 与结论 L141 同步。

## 二、P2 落实

1. **P2-1**。4.3 节 L117 括注全结构 status = 1 共 13,877 = 13,078 type 111 + 468 type 112 + 331 confined。
2. **P2-2**。表 5 表注 L231 补差值按未舍入计数计算，可能与舍入百分数之差相差 0.1 个百分点。
3. **P2-3**。表 3 表注 L192 已补泊松等离散假设提示。
4. **P2-4**。表 2 舍入表注 L173 已有，未改。
5. **P2-5**。4.7 节 L137 补序列长度与建筑规模分层可行性限制。名义美元与 2025 年损失可修订已有说明。

## 三、文件名与数字变化

- 版本结构线数由 306 行增至 314 行：3.1 节新增 2 行，表 3 新增 6 行。
- 摘要由 190 词改为 200 词（Fire 上限 200）。Highlights 第 1 条改为「NFIRS building-status missingness tracks record type, not reporting」（67 字符）。关键词 8 个不变，参考文献 25 条首现顺序不变，Fire 自引 3 条不变。
- 旧数字 2,040、96.2%、1,119 仍 0 出现。13,877 仅在 331 分解括号出现 1 次。
- 表 3 新增行的离散度 2.085 按常规四舍五入写作 2.09。

## 四、检查

- `check_numbers_fire_v2.py`：179 项断言 PASS 179、FAIL 0。L 组 19 项覆盖分母拆解、2025 与 2020+2025 剔除模型、措辞替换与仓库链接。
- `verify_manuscript_fire_v2.py`：173 项全过。`verify_strobe_v2.py`：66 个 STROBE 行号锚点全过。
- `writing_check.py`、`gate_text.py`、`writing-gate.py`、`paper_quality_gate.py`：v2 稿件全过，paper_quality_gate PASS 100/100。
- STROBE 英文清单更新为 `STROBE_checklist_fire_v2.md`，Reported 29、Partial 1、N/A 4，适用项覆盖 29/30 = 96.67%。
