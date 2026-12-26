# 门 B 对抗自审复评记录（施工期火灾统计稿 · Manuscript_fire_v2 · 目标刊 Fire (MDPI)）

- 日期：2026-12-26
- 审稿对象：`Manuscript_fire_v2.md`（314 行，52,021 字节，51,742 字符，SHA-256 e07e7d3884b2c2f55cbab543a96129c6d3386a7e11641f439d8ffb5acd52c8db），目标刊 Fire（MDPI），Article。
- 背景：原稿 2026-12-18 投 Fire Safety Journal（稿号 FISJ-D-26-01296），2026-12-26 17:09 编辑 Luke Bisby 退稿（属该刊范围但新颖性不足，未送外审），已解锁。本稿为按 Fire 标准完成内容升级后的改投稿 v1 经门 B 初评后的 v2 修改稿。v1 稿件（306 行，46,556 字节，SHA-256 43725514…08f8ae55）未改。
- 依据：`质量标准.md` 第七节与第八节。修改稿必须复评，至少 2 家（其中至少 1 家与原审不同厂商）确认 P0 清零。本次为门 B 第二轮复评，四家独立作答，其中 ByteDance Seed 与 inclusionAI Ling 为初评四家（DeepSeek、Qwen、智谱 GLM、Kimi）之外的两家新厂商。
- 审稿轮次：Manuscript_fire_v2 复评（门 B 第二轮）。

## 一、审稿厂商与调用记录

1. 对抗角色 deepseek-v4-pro（DeepSeek API，https://api.deepseek.com/chat/completions）：prompt 65,038 字节（SHA-256 d7d03aa107d86f9b6f89a3bb6abaf53472d131fb2f19e5c66363208ed2be56a3），prompt_tokens 17,793，completion_tokens 14,519（reasoning 12,357），max_tokens 20,000，temperature 0.2，elapsed 215.3 秒，finish stop。原始回复 `gateB_fire_v2_deepseek_raw.json`（8,184 字节，SHA-256 7983fae555bf5639be09ee4b894a3554c29ffa5d7f8c04b9852fc5620c6c592e），文本转存 `gateB_fire_v2_deepseek_text.txt`（7,447 字节，7,336 字符，SHA-256 cc86423a42f9dcf41582dd45822ce496cd8c23908897b65e0fef2b746a0db26f）。Verdict = Minor revision (before submission)，明示 P0 CLEARED。
2. 复核角色 Qwen3.6-27B（SiliconFlow，Qwen/Qwen3.6-27B）：prompt 65,024 字节（SHA-256 ddd0a533fef9617aefaab0df9c66b42a5db07ab94d7526b73fb45cf21a80945c），prompt_tokens 21,118，completion_tokens 8,316（reasoning 6,113），max_tokens 12,000，temperature 0.2，elapsed 208.5 秒，finish stop。原始回复 `gateB_fire_v2_qwen_raw.json`（6,930 字节，SHA-256 d81c643f5b41b3da7e39dca69d72571be85812fea4ec94c60288901223920fd4），文本转存 `gateB_fire_v2_qwen_text.txt`（6,202 字节，6,144 字符，SHA-256 ffe4b32501861f74296c8ff47ded15e8f56d3c0fd18051c41e1ca0475dccb576）。Verdict = Accept (before submission)，明示 P0 CLEARED。
3. 新厂商独立复核 ByteDance-Seed/Seed-OSS-36B-Instruct（SiliconFlow，ByteDance Seed，初评未使用的厂商）：prompt 64,712 字节（SHA-256 5dc148afe1b8c5c849f11a8e7fc4ebea9119447548e6368887d89d9996afafc3），prompt_tokens 20,970，completion_tokens 4,889（reasoning 2,316），max_tokens 16,000，temperature 0.2，elapsed 117.5 秒，finish stop。原始回复 `gateB_fire_v2_seed_raw.json`（8,748 字节，SHA-256 042df0d487276dc6f818db52809fe525ba57bba9a646b5640d5d8f4660d5cc3f），文本转存 `gateB_fire_v2_seed_text.txt`（7,969 字节，7,932 字符，SHA-256 3f0742fd40c35a76e97ce17d3a85a87511d6ea436ece44a7ec494f61f0363800）。Verdict = Accept，明示 P0 CLEARED。
4. 新厂商额外独立复核 inclusionAI/Ling-flash-2.0（SiliconFlow，inclusionAI，初评未使用的厂商）：prompt 64,649 字节（SHA-256 61169e67f13bb7de125d64df0a73388860efa46aee06e74b428eaaadb5a49e8a），prompt_tokens 21,006，completion_tokens 3,630，max_tokens 12,000，temperature 0.2，elapsed 64.8 秒，finish stop。原始回复 `gateB_fire_v2_ling_raw.json`（9,732 字节，SHA-256 1b57dca4135ebe9c13660353fdf8a42f97dea927b8c72651afc3da27faa08dc2），文本转存 `gateB_fire_v2_ling_text.txt`（9,002 字节，8,927 字符，SHA-256 deea0b89b8db63dc762ba335bcc03a90fe2b459d56ee36dedd82ad630b47b457）。Verdict = Minor revision (before submission)，明示 P0 CLEARED。
- 四家提示词均含 v2 全文（51,742 字符）、稿件元数据、v1 门 B 结论与七项 P1 和五项 P2 清单、作者自报的 v2 改动（提示词明确要求独立核实、不得采信）、Fire 投稿规范要点、四问与算术核对清单，角色分工不同，互不引用。四家均一次调用成功，无截断与重试。
- 构建脚本 `_src\nfirs_rev\fire_v2\build_gateB_fire_v2_prompt.py`，调用脚本 `run_gateB_fire_v2_all.py`（复用 `_src\round016_msha_notify\stage3\run_gateB_zh_v1_vendor.py`），元数据 `_src\nfirs_rev\fire_v2\gateB_fire_v2_meta.json`，运行日志 `_src\nfirs_rev\fire_v2\gateB_fire_v2_{deepseek,qwen,seed,ling}_run.log`。

## 二、P0 清零

- 四家均明示无成立 P0（deepseek 写 No P0 remains，Qwen 写 P0 CLEARED，Seed 写 P0 CLEARED，Ling 写 P0 CLEARED）。
- 四家均确认：摘要 200 词单段、Highlights 5 条且长度 67/66/65/62/68 字符、关键词 8 个、参考文献 25 条按首现顺序 1 至 25、Fire 本刊自引 [6][7][22] 均在正文出现、声明段齐全，旧口径错误数字 2,040 / 1,119 / 96.2% 在正文 0 出现，13,877 仅在 4.3 节合法出现 1 次，旧措辞 artefact 与 no consistent trend 0 出现，Data Availability 含公开仓库 https://github.com/wangchengxuanjunhui/nfirs-construction-fires。
- 核心算术 4/4 复核一致：3,260,908 = 963,329 + 1,222,268 + 968,782 + 104,527 + 2,002，1,081,478 = 963,232 + 55,237 + 37,399 + 25,423 + 187，118,246 = 55,237 + 37,399 + 25,423 + 187，各低覆盖占比 4.5% / 35.8% / 2.6% / 9.3% 与 99.99% 复算一致，2019 至 2024 年合计 11,202 与均值 1,867.0，缺失合计 97，Table 6 三项比值 1.461 / 1.543 / 1.492，2,597 至 2,744 与残差 326 至 473，13,877 = 13,078 + 468 + 331，Table 5 差值与 Table 2 损失合计均复核通过。

## 三、四问回答摘要

1. 贡献一句话
- deepseek：NFIRS building status 缺失是记录类型与分母属性而非漏报，按报送规则重建适用分母后得到 12,758 起施工期建筑火灾及可区分的事故画像，内部算术支持 99.99% 与 3.8% 两个核心结论。
- Qwen：证明原始缺失是分母属性，量化施工期火灾特征并给出首个针对物业用途 981 的系统测量效度审计，口径过滤、交叉表与全文算术一致。
- Seed：通过记录类型构成与适用分母（99.99% 完整）给出 12,758 起施工期建筑火灾并向正常使用建筑对照，981 审计、区间估计、过度离散趋势分析与外部对账均有证据支撑。
- Ling：对 NFIRS building status 覆盖率与施工期火灾计数做透明审计，纠正对数据缺口的误读，并提供蔓延、探测与损失的稳健对照统计。

2. 相对最笨合理基准的增量
- deepseek：真实但中等，增加分母重建、981 定义审计、区间、过度离散敏感性与外部对账，仍是单一来源描述性分析，无链接名册、无调整模型、无新一手数据。
- Qwen：显著超出简单表格，方法上重建适用分母、按官方指南审计测量效度、区间估计与端点年敏感性并透明标记放大系数。
- Seed：远超简单表格，含适用分母、981 审计、Wilson/Newcombe 区间、三类趋势模型与过度离散处理、外部对账五项实质增量。
- Ling：显著强于简单表格，分母性质判定、981 效度审计、全部关键估计区间化、多模型趋势与 2020 及 2025 年剔除敏感性均为简单计数所无。

3. 结论是否超出证据
- deepseek：已无致命过度声称，旧的因果与超额损失措辞已删除，illustrative arithmetic、no statistically significant monotone trend 与记录计数不是全国估计的限定一致，仅余 P2 级表述项。
- Qwen：结论与证据紧密相称，全程 illustrative arithmetic、no statistically significant monotone trend、floor rather than a national estimate 且无因果或超额损失表述，v1 的过度声称风险全部消除。
- Seed：结论受证据约束并带恰当限定，缺失分母属性、99.99% 完整、12,758 与 1.32%、981 的 3.8%、结局差与无显著单调趋势均有对应表与句，损失换算明确为 illustrative arithmetic。
- Ling：未见过度声称，no consistent trend 已限定为 no statistically significant monotone trend 并附 p 值与离散度，2.2 倍均值与损失换算均以 illustrative arithmetic 与缩尾均值、中位数并列，所有 v1 关切已解决。

4. 目标刊是否接收
- deepseek：Fire 很可能送外审并至多给 Minor revision，方法仍是细致的描述性表格加区间，新颖性相对 FSJ 退稿的增量真实但中等，v2 修订足以避免编辑直接退稿。
- Qwen：Fire 很可能送外审并接收，分母修正、981 效度审计与规范统计框架契合 Fire 数据与火灾科学栏目，构成可操作的数据科学指引。
- Seed：Fire 范围覆盖数据驱动火灾研究，本文符合 Fire 对数据效用的侧重，外审很可能接收，虽为描述性但方法稳健且无过度声称。
- Ling：会被送外审并很可能接收，核心发现稳健，方法透明且谨慎，P1 与 P2 已核验整改，未见 P0。

## 四、v1 项逐条落实核查（P1 七项与 P2 五项）

- P1-1 分母拆解透明度：4/4 RESOLVED。3.1 节 L65 拆出 968,782 + 104,527 + 2,002 与 118,246 的 55,237 + 37,399 + 25,423 + 187 并给各占比，Table 1 注 L158 与 4.1 节 L105 同步，摘要、结论与 Highlights 删除 artefact。
- P1-2 外部对账：4/4 RESOLVED。4.3 节 L113 与 L115 把 1.461 至 1.543 标为 illustrative scaling only，残差归因于时间窗与 type 边界，抽样误差约 2%（约 60 起）明示为量级过小且不作为解释，Table 6 注 L246 同步。
- P1-3 趋势措辞：4/4 RESOLVED。摘要 L17、3.2 节 L71、3.6 节 L99、4.7 节 L137 与结论 L141 统一为未检出统计显著单调趋势并说明过度离散，Table 3 注 L192 补等离散提示。
- P1-4 损失换算：4/4 RESOLVED。3.5 节 L95 改 illustrative arithmetic 并并列中位 2,000 美元与 99% 缩尾均值 66,688 美元，4.5 节 L127 与摘要、结论同步。
- P1-5 数据可用性：4/4 RESOLVED。L278 写入公开仓库 URL，upon acceptance 删除。
- P1-6 2025 年剔除敏感性：4/4 RESOLVED。3.2 节 L71、3.6 节 L99 与 Table 3 L185 至 L190 报告 2019 至 2024 年计数 Poisson +1.07%/年（p=0.056，离散度 24.63）、负二项 +1.03%（p=0.646）、OLS +1.14%（p=0.705）、占比 +0.90%（p=0.098，离散度 2.09），同剔 2020 与 2025 年计数 +0.16%（p=0.787）、占比 +1.14%（p=0.053），均值 1,867.0。
- P1-7 2.2 倍均值比较对象：4/4 RESOLVED。3.5 节 L91 写明 2.2 倍相对全部适用建筑火灾均值 63,925 美元，主对照仍为正常使用 65,691 美元。
- P2-1 13,877 分解：4/4 RESOLVED。4.3 节 L117 括注 13,877 = 13,078 type 111 + 468 type 112 + 331 confined。
- P2-2 Table 5 未舍入计数注：4/4 RESOLVED。L231 已写差值按未舍入计数计算并可能与舍入百分数之差差 0.1 个百分点。
- P2-3 Table 3 等离散提示：4/4 RESOLVED。L192 已写泊松标准误假设等离散、推断以负二项与 OLS 为主。
- P2-4 Table 2 舍入表注：4/4 确认已覆盖，L173 已有 Components may not sum to totals because of rounding。
- P2-5 序列长度与建筑规模分层不足：4/4 RESOLVED。4.7 节 L137 补七年序列过短与无法按建筑规模分层两项限制。

## 五、新增问题与逐条裁决

- 本次无新成立 P1，无新 P0。新增意见均为 P2 级可选或审稿模型误报，逐条裁决如下。
1. deepseek P2-1：4.3 节可用已报的 468 起 type 112 status=1 记录做敏感性，以量化 type 边界对残差的解释力。裁决：采信为 P2 可选，不影响投稿，留作后续补强。
2. deepseek P2-2 与 Ling P1-2 合并：Table 3 与 3.2 的 2020 年剔除行仅报泊松 p<0.001，未配负二项或 OLS 伴随估计。核对：L71 同行已写 dispersion 30.32，Table 3 注 L192 已写泊松推断不作主依据、推断以负二项与 OLS 为主。裁决：采信为 P2 可选（下一版可加一行伴随估计），不构成 P1，非阻断。
3. Ling P1-1：L71 首句报泊松年降 1.14% 未在同一句内提过度离散。核对：同句后半即写 but Pearson dispersion was 28.63, so the Poisson standard errors are understated，后文与表注亦有提示。裁决：不构成 P1，不采纳。
4. deepseek P2-3：4.1 节 L105 末句 The earlier proposal of a state-stratified national bracket rested on this misreading and is not retained 指向未发表旧版，读者无法核验。裁决：采信为 P2 措辞项，建议排版前或可选 v3 删除或改写为一般性表述，非阻断。
5. Qwen P2：文献 [2] 2026 年出版状态与图注格式。核对：文献 [2] 为 J. Build. Eng. 2026, 120, 115500，卷期页码完整，属 2026 年已在线出版文献，保留。图注格式在排版阶段按 Fire 模板处理。
6. Seed P2 三项：Table 5 正常使用组均值补 bootstrap CI、4.3 补 closest analogue 理由、3.2 补 2025 年异常背景。核对：4.3 节 L113 已写 closest available analogue rather than an exact match，L117 已写 NFIRS 于 2026-01 停用转 NERIS。裁决：三项均 P2 可选，不阻断。
7. Ling P2-1：要求 3.5 节明示 967.7 百万美元不是可避免损失估计。核对：L95 已写 it is not an estimate of excess or avoidable loss。裁决：已覆盖，不采纳。
8. Ling P2-2：4.3 节 326 至 473 残差不是实际计数。核对：Table 6 该行以 3,070 与 2,597 至 2,744 对比并标 per year，正文已写 illustrative scaling only 与 residual of 326 to 473 fires per year，属可读性微调，不采纳为问题。
9. Ling 算术核对中的两处误报：把 2020 年 missing 记为 14（Table 1 实为 62，97 = 62 + 14 + 11 + 2 + 7 + 1）并把 97/12,758 = 0.76% 误作与正文 1.32% 冲突（97/963,329 = 0.01% 才对应正文缺失率，1.32% 为施工期占适用分母之比），其后段又自行更正为 97 (0.01%) 正确。裁决：不采信，稿件无错。

## 六、结论与下一步

- 综合裁决：四家均明示 P0 CLEARED，v1 的 P1 七项与 P2 五项 4/4 判 RESOLVED，无新成立 P1，剩余均为 P2 可选。Verdict 分布为 Accept 两家（Qwen、Seed）与 Minor revision 两家（deepseek、Ling），两家 Minor 的理由均为 P2 级可选措辞或补充。综合判 Accept（P0 CLEARED，P1 cleared，optional P2 notes）。
- 满足质量标准第八节修改稿复评要求：至少 2 家（含至少 1 家与原审不同厂商）确认 P0 清零，本次为 4 家独立作答，含 ByteDance Seed 与 inclusionAI Ling 两家新厂商。
- 下一步：在 Fire 排版阶段（或可选 v3 微调）一并处理 P2 措辞项（4.1 自指句删除或改写最优先），随后按 Fire Instructions for Authors 做投稿排版、门 A 逐页目检、门 C 机械检查、公开仓库同步到 v2 之后的最新稿件状态，并按 PENDING 请作者确认 APC CHF 2,400（约 ¥18,630）后投稿。
- 本次仅新建门 B 复评记录与元数据，未改 Manuscript_fire_v2.md、Manuscript_fire_v1.md、原始数据、图件、创新性评估、目标刊推荐、外部对账、本刊自引核验、STROBE、Numbers_traceability、在投锁与投稿台账，未投稿，未推飞书。
