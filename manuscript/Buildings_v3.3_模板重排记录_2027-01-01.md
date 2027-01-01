# Buildings v3.3 模板重排记录（R-08 改投）

日期 2027-01-01。阶段 6 投稿前准备第 30 项，新版手册已读（2026-12-30）。

## 产物
- Manuscript_en_v3.3_Buildings_submission.docx（1,126,547 字节，SHA-256 77bfcef5…）
- Manuscript_en_v3.3_Buildings_submission.pdf（692,970 字节，SHA-256 3a4073ac…，18 页，9,684 词）
- 构建脚本 _src/nfirs_rev/buildings_upgrade/build_buildings_submission_docx_v3_3.py 与 convert_verify_buildings_submission_v3_3.py
- 构建结果 build_buildings_submission_docx_v3_3_result.json 与校验结果 verify_buildings_submission_v3_3_result.json

## 版式（Buildings MDPI）
- A4 页边距 2.5 厘米，Palatino Linotype 正文 10 磅，页脚 Page X of 18
- 题名 20 磅粗体，单一作者 Chengxuan Wang 与通讯邮箱 16263597@cumt.edu.cn，ORCID 与单位完整
- Highlights 5 条，摘要 170 词，关键词 6 个
- 正文第 1 至 5 节，7 张三线表按首现位置插入，4 幅图按首现位置插入并配图注
- 8 项声明齐全（含 Use of Artificial Intelligence），29 条 MDPI ACS 风格参考文献
- 表格 415 个非空单元格，无 ** 残留

## 校验与抽检
- 26 项结构校验 0 失败，v3.3 源稿 SHA-256 17e9a60e… 构建前后一致
- v3.3 修订措辞与数值在 DOCX 文字层抽检命中：normal-use reference profile 7 处、skew-sensitivity band 11 处、event-difference count、context only、includes confined 3 处、record-type composition，2,297,579、13,546、13,226、258、408、8.7%、1,822.6、1,778.0
- excess 剩余 2 处均为限定句（not an estimate of excess or avoidable loss 与 rather than an estimated excess burden），Detection gap 与 decision band 零命中
- 图件目录 figures_buildings_v3.3 为 Figure 4 标签重出版本，Figure 1 至 3 与 v3.2 哈希一致，Figure 4 标注 Event difference 与 Skew-sensitivity band，与 v3.3 表 6 口径一致

## 未改动
- 未改 v3.3 稿件正文、v3.2 稿件与投稿包、Fire 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md
- 未投稿，未上锁，R-08 状态保持进行中
- 下一步门 A 逐页目检（18 页），随后门 C 与 paper_quality_gate，再公开仓库同步匿名回读与投稿包重建终检并提交
