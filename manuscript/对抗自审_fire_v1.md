# 门 B 对抗自审初评记录（施工期火灾统计稿 · Manuscript_fire_v1 · 目标刊 Fire (MDPI)）

- 日期：2026-12-26
- 审稿对象：`Manuscript_fire_v1.md`（306 行，46,556 字节，46,306 字符，SHA-256 43725514c954a356cc525e191944a53ea6dc1a3b912f510cf557720608f8ae55），目标刊 Fire（MDPI），Article。
- 背景：原稿 2026-12-18 投 Fire Safety Journal（稿号 FISJ-D-26-01296），2026-12-26 17:09 编辑 Luke Bisby 退稿（属该刊范围但新颖性不足，未送外审），已解锁。本稿为按 Fire 标准完成内容升级后的改投稿 v1。
- 依据：`质量标准.md` 第七节与第八节。门 B 对抗审稿不少于 3 家不同厂商独立作答四问，指定至少一家对抗角色与一家复核角色，分歧逐条裁决，修改后的稿件由至少 2 家（含至少 1 家与原审不同厂商）复评确认 P0 清零。
- 审稿轮次：Manuscript_fire_v1 初评（门 B 第一轮）。四家厂商分别为对抗角色 deepseek-v4-pro（DeepSeek API）、复核角色 Qwen3.6-27B（SiliconFlow）、独立第三家 glm-4-flash（智谱 API）与额外独立复核 Kimi-K2.6（SiliconFlow）。

## 一、审稿厂商与调用记录

1. 对抗角色 deepseek-v4-pro（DeepSeek API，https://api.deepseek.com/chat/completions）：prompt 54,974 字节（SHA-256 110f0565b1d9a4e0959e4a9689cf7b843c876d55cc58e81858689e9b04d4fbca），prompt_tokens 14,719，completion_tokens 15,015（reasoning 12,782），max_tokens 20,000，temperature 0.2，elapsed 249.1 秒，finish stop。原始回复 `gateB_fire_v1_deepseek_raw.json`（9,220 字节，SHA-256 a9d7d40c05dd90b45b78075d889811528fbb5fd70a5def6038dffe90977cf3e5），文本转存 `gateB_fire_v1_deepseek_text.txt`（8,491 字节，8,382 字符，SHA-256 79f9098c606177c12de4003cbe8544ec98ee95a6755aef914240f2e39e2188a7）。Verdict = Major revision，明示 no clearly fatal P0。
2. 复核角色 Qwen3.6-27B（SiliconFlow，Qwen/Qwen3.6-27B）：prompt 54,567 字节（SHA-256 d3535e0c8804457b45fb1f22df48f42f363b068e89618e5fc274b3b8bbb4b6c7），prompt_tokens 17,185，completion_tokens 9,714（reasoning 8,272），max_tokens 12,000，temperature 0.2，elapsed 282.7 秒，finish stop。原始回复 `gateB_fire_v1_qwen_raw.json`（5,583 字节，SHA-256 d79ee711d163094ee4641bf5f07178bb2d31eb6dbc1ef4b129d052200061e186），文本转存 `gateB_fire_v1_qwen_text.txt`（4,907 字节，4,858 字符，SHA-256 95d23b77f16723cf6d34aa6a7de1732096163573132a3e497db6d8fc1b854823）。Verdict = Accept (before submission)，明示 P0 None。
3. 独立第三家 glm-4-flash（智谱 API，https://open.bigmodel.cn/api/paas/v4/chat/completions）：prompt 54,315 字节（SHA-256 5ad08f688db5a28d9ebbb65efc72283afc460b943e10df94a32c1431bbd05a54），prompt_tokens 15,013，completion_tokens 572，max_tokens 8,000，temperature 0.2，elapsed 14.0 秒，finish stop。原始回复 `gateB_fire_v1_zhipu_raw.json`（3,586 字节，SHA-256 f1e9400ca3fe0d9d935b403a71ee8a483e68743bbc909c54d99f7dafd0e3a5c0），文本转存 `gateB_fire_v1_zhipu_text.txt`（3,149 字节，3,149 字符，SHA-256 7fed8a08f96ad29b2149cf6c8ec03103f003f64c213a284d88a4cb149e38b984）。Verdict = Accept，明示 P0 None identified。
4. 额外独立复核 Kimi-K2.6（SiliconFlow，Pro/moonshotai/Kimi-K2.6）：prompt 54,298 字节（SHA-256 7bdd2b727dbc7386bb3d8bdb60558627e855e378f1ea60fe44938a71c745ac52），prompt_tokens 14,564，completion_tokens 12,360（reasoning 10,586），max_tokens 12,000，temperature 0.2，elapsed 420.2 秒，finish stop。原始回复 `gateB_fire_v1_kimi_raw.json`（7,406 字节，SHA-256 c4558f10849a2cf072ae83649ffac70a784e101ef3ea2b01cc32b245d755de80），文本转存 `gateB_fire_v1_kimi_text.txt`（6,704 字节，6,607 字符，SHA-256 378bb249ea9d87d6d8102d05369e70acde875be1958a555cfc29dbc0b6f0a46e）。Verdict = Minor revision (before submission)，明示 P0 None identified。
- 四家提示词均含 v1 全文（46,306 字符）、稿件元数据、FISJ 退稿与升级背景、Fire 投稿规范要点、四问与算术核对清单，角色分工不同，互不引用。四家均一次调用成功，无截断与重试。
- 构建脚本 `_src\nfirs_rev\fire_v1\build_gateB_fire_v1_prompt.py`，调用脚本 `run_gateB_fire_v1_all.py`（复用 `_src\round016_msha_notify\stage3\run_gateB_zh_v1_vendor.py`），元数据 `_src\nfirs_rev\fire_v1\gateB_fire_v1_meta.json`，运行日志 `_src\nfirs_rev\fire_v1\gateB_fire_v1_{deepseek,qwen,zhipu,kimi}_run.log`。

## 二、P0 清零

- 四家均明示无成立 P0（deepseek 写 no clearly fatal factual or arithmetic error，Qwen 写 P0 None，glm-4-flash 写 P0 None identified，Kimi 写 P0 None identified）。
- 四家均确认：摘要 190 词单段、Highlights 5 条且最长 68 字符、关键词 8 个、参考文献 25 条按首现顺序 1 至 25、Fire 本刊自引 [6][7][22] 均在正文出现、声明段齐全，旧口径错误数字 13,877 / 2,040 / 1,119 / 96.2% 在正文 0 出现，核心算术（3,260,908、1,222,268、963,329、963,232、97、12,758、12,912、482、1,740、Table 6 比值与残差、9.677 亿美元、366.9 与 153.1）全部复核通过。

## 三、四问回答摘要

1. 贡献一句话
- deepseek：基于 NFIRS 报送规则的审计表明 building status 缺失是分母假象，物业用途 981 不能替代 STRUC_STAT=1，核心算术支持 99.99% 与 3.8% 两个结论。
- Qwen：证明 NFIRS building status 缺失是分母口径假象，并给出适用分母下美国施工期火灾的有效计数与事故画像，口径过滤、981 交叉表与全文算术一致。
- glm-4-flash：对施工期建筑火灾做细致分析，揭示 building status 的真实覆盖率并与正常使用建筑比较，有适用分母、981 测量效度审计与对照证据支撑。
- Kimi：证明原始缺失来自记录类型分母假象（适用分母 963,329 中 99.99% 完整），对 981 做官方指南审计（482 起，3.8%），并在 12,758 对 803,863 起火灾上给出 Wilson/Newcombe、bootstrap、趋势模型与外部对账。
2. 相对最笨合理基准的增量
- deepseek：强于简单表格，增加适用分母重建、981 定义审计、区间与敏感性，但趋势模型与外部对账属标准描述性附加，增量中等，不是新方法。
- Qwen：显著超出简单表格，重建适用分母、按官方规则审计测量效度、给出区间与过度离散诊断并与全国估计对账。
- glm-4-flash：远强于简单表格，包含 Wilson/Newcombe/bootstrap 区间、三类趋势模型与敏感性分析。
- Kimi：远强于简单表格，升级含分母重建、981 效度审计、区间估计、过度离散与 2020 剔除敏感性与外部对账。
3. 结论是否超出证据
- deepseek：整体谨慎，但三处偏强：外部对账称残差“可由抽样误差等合理解释”而 2% 仅约 61 起，趋势“no consistent trend”对 n=7 且过度离散的模型过强，9.677 亿美元等换算偏突出。
- Qwen：未超出证据，明确不写因果，损失表述限定为关联与上界，非显著趋势解释正确。
- glm-4-flash：与证据相称，局限写明，未夸大。
- Kimi：未超证据，因果语言避开，“artefact”“3.8%”“no consistent trend”“upper-bound”均有对应表与句，但摘要需补“以占比计”与缩尾均值提示。
4. 目标刊是否接收
- deepseek：可能送外审（若定位为 Fire Science Data 或测量效度类研究），但仍是单一来源描述性审计，无新一手数据或因果设计，录用不确定，审稿人可能认为更像短文或数据短文。
- Qwen：会送审且可接收，分母重建、981 审计与统计框架克服了原刊“新颖性不足”，契合 Fire 火灾统计与数据系统方向。
- glm-4-flash：很可能送审并接收，范围与质量符合 Fire 期待。
- Kimi：很可能按 Fire Science Models, Remote Sensing, and Data 栏目送审，分母重建与 981 审计构成对全国火灾统计的真实方法贡献，升级幅度实质，但仍有审稿人认为描述性且单一来源。

## 四、问题清单与逐条裁决

### P0（必须改完方可提交）

- 本次无 P0，四家均明示无成立 P0。

### P1（v2 应改，实质弱点）

1. P1-1 分母拆解透明度不足（deepseek P1-1）。核对：Table 1 给出 3,260,908 条结构火灾、1,222,268 条 confined 与 963,329 起适用建筑火灾，剩余 1,075,311 条（占 33.0%）未拆出 type 110、type 112 与 AID 3 至 5 的 type 111 记录。已填 building status 共 1,081,478 条，其中适用分母 963,232 条，其余 118,246 条（占未拆分组的 11.0%）的构成未在正文展示，而 3.1 与 4.1 把原始 33.2% 缺失整体归因于 confined 与 aid-given 记录。裁决：采信为 P1，v2 补一行或一句拆解，能取数则逐项列出 type 110、type 112、type 111 AID 3 至 5 的计数与 building status 记录数，并把“artefact”表述限定到已展示的证据范围。
2. P1-2 外部对账混用时间窗与类型边界，抽样误差解释不成立（deepseek P1-2）。核对：Table 6 把 2024 年全集/结构火灾缩放比 1.461 至 1.543 用于 2019 至 2021 年平均，NFPA 4,440 起为 2017 至 2021 年估计，非 confined 分项 3,070 起与 type 111 适用分母并非严格同口径。正文 4.3 把残差 326 至 473 起列为可由时间窗、type 112 边界与抽样误差（2024 火灾估计标准误约 2%）合理解释，而 2% 仅约 61 起，不能解释残差量级。裁决：采信为 P1 表述问题，v2 改写 4.3，把缩放比明示为 2024 年口径的示意性放大，残差主要归于时间窗与 type 112 边界差异，删除抽样误差可解释残差的暗示。
3. P1-3 趋势结论措辞偏强（deepseek P1-3 与 Kimi P1(i) 合并）。核对：计数 Poisson 为 −1.14%/年（p=0.0094）但 Pearson 离散度 28.63，负二项 p=0.565，OLS p=0.637，占比 Poisson 为 +0.35%/年（p=0.434，离散度 2.30），剔除 2020 后 +0.51%（p=0.286，离散度 2.67）。摘要写“The annual share showed no consistent trend”。裁决：采信为 P1，v2 将趋势结论改为“未检出显著单调趋势（no statistically significant monotone trend was detected）”，摘要与结论注明以占比计且计数模型受过度离散影响，并与 P1-6 的 2025 年剔除敏感性一并报告。
4. P1-4 损失超额换算措辞与摘要把均值作主概括（deepseek P1-4 与 Kimi P1(ii) 合并）。核对：3.5 用均值差 75,849 美元乘 12,758 得 9.677 亿美元，并用“would not be expected if ... matched the normal-use profile”表述 366.9 与 153.1 起/年，同时以 2.2 倍均值为要点，而 2023 年均值 236,912 美元主要由单起 2 亿美元火灾拉动，99% 缩尾均值 66,688 美元。裁决：采信为 P1，v2 将三项换算改写为按对照画像对齐的示意性算术（illustrative arithmetic），不作超额负担或因果表述，摘要并列 99% 缩尾均值 66,688 美元与中位数 2,000 美元。
5. P1-5 数据可用性声明与公开仓库（Kimi P1(iii)）。核对：Data Availability Statement L270 写“available from the corresponding author and will be deposited in a public repository upon acceptance”，Fire 为 MDPI 期刊，投稿时数据与代码应可核，流水线也要求自动建公开仓库。裁决：采信为 P1，v2 在提交前建立公开仓库（脚本、派生表、图件、稿件，不放原始微观记录），在 Data Availability 写入仓库 URL 与提交号，删除“upon acceptance”。
6. P1-6 2025 年完整性未做敏感性检验（deepseek P1-6）。核对：2025 年结构火灾 416,132 条、适用建筑火灾 120,260 起、施工期 1,556 起均为 7 年最低，且 NFIRS 于 2026-01 停用转 NERIS，原稿只做 2020 年剔除敏感性。裁决：采信为 P1 稳健性补充，v2 补 2025 年剔除（2019 至 2024）计数与占比模型，结果同步写入 3.2、3.6 与 Table 3，若结论变化则据实改写趋势表述。
7. P1-7 2.2 倍均值损失比较对象需澄清（Qwen P1）。核对：3.5 已写“2.2 times the US$63,925 for applicable building fires overall”，而 Table 5 主对照为正常使用建筑 65,691 美元，两口径并存易令读者混淆。裁决：采信为轻度 P1 文字澄清，v2 在 3.5 与摘要明确 2.2 倍相对全部适用建筑火灾均值，主对照仍为正常使用建筑。

### P2（可选改进）

8. P2-1 331 起 confined status=1 缺表内出处（deepseek P1-5）。核对：`_src\nfirs_rev\fire_upgrade\upgrade_notes_v1.md` 记录全结构火灾 STRUC_STAT=1 共 13,877 条 = type 111 13,078 条 + type 112 468 条 + confined 331 条，数字真实可回查。裁决：非事实错误，降为 P2，v2 在 4.3 括注该分解或补表注出处。
9. P2-2 探测器缺失差 20.13 与舍入差 20.2（deepseek P2-1）。核对：差值与 Newcombe 区间按未舍入计数计算，属常规做法。裁决：非错误，v2 在 Table 5 表注补“差值按未舍入计数计算，可能与舍入后百分数之差相差 0.1”。
10. P2-3 Table 3 泊松 p 值的过度离散提示（deepseek P2-2）。裁决：采信为 P2，v2 在 Table 3 表注说明 Poisson 标准误假设等离散，表中 p 值与区间仅供参考，推断以负二项与 OLS 为主。
11. P2-4 Table 2 损失分项与合计差 0.1 百万美元（deepseek P2-3 与 Qwen P2）。核对：Table 2 表注 L171 已写“Components may not sum to totals because of rounding.”裁决：已覆盖，不修改。
12. P2-5 其余可选项：Kimi 的用途与规模分层可行性及名义美元通胀说明，Qwen 的 bootstrap 种子位置（2.5 L55 已给 20261226 与 20261227），glm-4-flash 的 NERIS 过渡与监管含义讨论（4.3 与 4.7 已有覆盖）。裁决：均为可选，不改或并入 v2 文字微调。

## 五、分歧与裁决

- Verdict 分歧：deepseek 判 Major revision，Kimi 判 Minor revision (before submission)，Qwen 判 Accept (before submission)，glm-4-flash 判 Accept。裁决：综合判 Minor revision (before submission)，P0 清零成立。理由为四家均无 P0 且算术与格式检查全部通过，但 deepseek 与 Kimi 指出的 P1 涉及分母透明度、外部对账措辞、趋势表述、损失换算、数据可用性与 2025 年敏感性，须 v2 修完后由至少 2 家复评确认。
- 对 deepseek P1-5（331 起 confined status=1）裁决为数字真实但缺稿件内出处，降为 P2-1 补注。
- 对 Qwen 的 Table 2 舍入与表注项裁决为表注已有覆盖，不修改。
- P0 清零判定：四家均明示无 P0，满足至少 2 家不同厂商确认 P0 清零。

## 六、结论与下一步

- 结论：`Manuscript_fire_v1.md` 通过门 B 初评的 P0 清零（4/4 不同厂商确认），综合判 Minor revision (before submission)，须出 v2 落实 P1-1 至 P1-7 与 P2 可选项，再按质量标准第八节由至少 2 家（含至少 1 家与原审不同厂商）复评确认 P0 清零。
- 下一步：
  1) 出 `Manuscript_fire_v2.md` 落实 P1-1 至 P1-7，补 2025 年剔除敏感性（脚本与结果 JSON），补 331 分解出处与表注，更新 Data Availability 与公开仓库。
  2) 复跑 check_numbers、verify_manuscript、writing_check、gate_text、writing-gate、paper_quality_gate 与 STROBE 英文清单。
  3) 门 B v2 复评（至少 2 家，含至少 1 家与原审不同厂商）。
  4) 之后按 Fire 排版做门 A 逐页目检、门 C、公开仓库同步，并按 PENDING 请作者确认 APC CHF 2,400（约 ¥18,630）后才投稿。
  5) 本次仅新建门 B 记录与元数据，未改 Manuscript_fire_v1.md、原始数据、图件、其他候选稿件、在投稿件、投稿锁与投稿台账，未投稿，未推飞书。
