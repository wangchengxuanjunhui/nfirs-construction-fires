# 排版核验记录 · Fire（MDPI）投稿排版 · Manuscript_fire_v2

> 日期：2026-12-26 ｜ 源稿：`Manuscript_fire_v2.md`（314 行，52,021 字节，SHA-256 `e07e7d3884b2c2f55cbab543a96129c6d3386a7e11641f439d8ffb5acd52c8db`，未改）
> 产物：`Manuscript_fire_v2_Fire_submission.docx` 与同名 `.pdf`

## 一、文件与核验证据

- DOCX：756,248 字节，SHA-256 `32376d06c2ef26e768875ea476a8b6d0cfa91463f9a91e2e5ede9ea1995a7d94`
- PDF：14 页，544,992 字节，SHA-256 `50caddeae60a343f7b1a68482466f85361e260ff7c6a28fc0038d082a48ea166`，由 Word COM 导出，页脚 Page X of Y 为域字段
- 构建脚本 `_src\nfirs_rev\fire_v2\typeset\build_fire_submission_docx.py`（18,371 字节，SHA-256 `8cd8f071545d620571432c086403c07d98acb87f1f7b04457af14af10c9ab380`）
- 转 PDF 脚本 `convert_fire_submission_pdf.py`（737 字节，SHA-256 `7e483b8917acb36b8c29fa80caf09b3cfdc88640e861b8ab1e18e9c491204780`）
- 核验脚本 `verify_fire_submission.py`（7,623 字节，SHA-256 `2ba2731d2c6b6ab418ede1e24530754489c3058b9eed9629b6a9881b7adf2680`）与 `pages_fire_v2_submission\verify.json`（4,556 字节，SHA-256 `c29c849be2ea75c5cd48ba69fe2e9afa0c1e8b132bcae4c5bf7fe8439bacb5d4`）

## 二、版式参数

- A4 21.0 × 29.7 cm，四边页边距 2.5 cm，单栏。
- 正文 Palatino Linotype 10 pt，单倍行距，段后 6 pt，两端对齐。
- 题名 20 pt 加粗，作者 11 pt 带单位上标 1，单位与邮箱 ORCID 一行 9 pt。
- Highlights 5 条项目符号 9 pt，Abstract 200 词（标签加粗，9 pt），Keywords 8 个 9 pt。
- 一级标题 12 pt 加粗，二级标题 11 pt 加粗。
- 三线表 6 张，表题在表上方，表注在表下方，表内 7.0 至 8.3 pt，表头行重复，行不跨页拆分。
- 图 3 张，采用 600 dpi PNG 源图，Figure 1 宽 14.0 cm，Figure 2 与 3 宽 15.5 cm，图题在图下方，图插在首次引用段后。
- 声明 8 节与参考文献 25 条，参考文献 8.6 pt 左对齐悬挂缩进 0.6 cm。
- 页脚居中 Page X of Y，8 pt。

## 三、与源稿内容一致性

- 6 张表逐格与 Markdown 源表一致（9×10、9×7、13×5、7×4、20×4、9×4，含表头）。
- 3 张图全部内嵌，图注与 `Manuscript_fire_v2.md` 第 250 至 254 行逐字一致。
- 25 条参考文献全部在 DOCX 中，编号 1 至 25 顺序不变。
- 摘要 200 词与源稿一致，Highlights 5 条，关键词 8 个。
- 数字 token 源稿 1,395 个全部出现在 DOCX 中，DOCX 另多 2 个“1”为作者单位上标与单位行前缀 1，无其他差异。
- 无 `**`、`##`、表格分隔线等 Markdown 残留。
- 一级标题 1 至 5 与 References 齐全，二级标题 18 个，声明 8 节齐全。

## 四、图表落位

- Table 1 与 Figure 1：3.1 节首段之后。
- Table 2：3.2 节首段之后。
- Table 3：3.2 节第二段之后。
- Table 4 与 Figure 2：3.3 节首段之后。
- Table 5 与 Figure 3：3.4 节首段之后。
- Table 6：4.3 节 Two caveats follow 段之后，使整表与表注同页。

## 五、PDF 机械核验

- 页数 14，PyMuPDF 提取无替换字符与缺字。
- 版心越界块 0，图件与绘图边界越界 0。
- 41 个关键数值全部在 PDF 文本中命中，含 3,260,908、963,329、12,758、1.32%、12,912、141,540、4,440、3,070、2,597、2,744、326、473、1.461、1.543、1.492。
- 页脚页码 1 至 14 连续，与 Word 统计 14 页一致。

## 六、排版迭代与改动边界

- 首轮 15 页，表 1 表头存在词内断行（applicabl e、constructio n），表 2 与表 6 表注被挤至下一页，参考文献两端对齐使长 URL 行词距过宽。
- 调整表 1 列宽与表内字号，表 2 字号 7.4 pt 并收紧单元格上下边距，表 6 字号 7.0 pt 并移至 4.3 节 caveats 段后，正文改为 MDPI 单倍行距，参考文献改左对齐 8.6 pt。
- 终版 14 页，表 1 表头无词内断行，Table 2、Table 4、Table 6 与表注同页，Table 3 与 Table 5 因表较长在下一页续排且表头重复、行未拆分，图题不跨页，无孤行参考文献。
- 只做版式调整，未改源稿文字与数字，未改图件源文件、创新性评估、目标刊推荐、STROBE、Numbers_traceability、门 B 记录、投稿锁与投稿台账。

## 七、结论

源稿与产物一致，版式符合 Fire（MDPI）Instructions for Authors 对摘要、关键词、Highlights、结构、声明、图表与参考文献的要求，可进入门 A 与门 C 及后续投稿步骤。未投稿。
