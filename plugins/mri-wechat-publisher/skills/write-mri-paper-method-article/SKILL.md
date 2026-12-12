---
name: write-mri-paper-method-article
description: Write or revise a source-verified Chinese MRI WeChat paper interpretation. 依据已核验的主文、补充材料与原图生成 Schema 8 科研推文，或按指定范围修改已有解读。适合需要讲清实验设计、影像方法、脑空间结果及统计含义的单篇研究。
---

# MRI 论文解读

插件根目录为本文件上两级。正式任务沿用 run-mri-wechat-workflow 的队列、来源与授权规则。仅处理本次已领取的队首论文。离线修订已指定旧稿时复用其本身的核验材料，不写活动库。按 [编辑规范](../../docs/editorial-profile.md) 撰写，已在当前上下文时直接采用。

## 先核对问题和证据

- 正式成稿要求 SQLite 已登记来源清单、SOURCE_VALIDATED、source.evidence_level=FULLTEXT、fulltext_verified=true 和有效 source_manifest。核实题名、期刊、日期、署名、DOI/PMID、版本、勘误和补充材料身份。以正式发表版为先。摘要、新闻稿或另篇论文不能替代原文证据。
- 按页复用已核验且未变化的本地文本。先定位摘要、引言末、方法与结果标题、主图图注、讨论及补充索引，读完支撑主张的相应段落。抽取异常、公式、表注和面板方向看原页。全文与网页等价时用其中一种为主，不重复向上下文倾倒。索引仅用于导航。
- 首读即在 evidence_map 记下关键比较、样本与分析单位、指标算法、方向与决定性数值、会改变结论的阴性或敏感性结果、对应页表及图。按原文问题给结果分主次。写前找最容易被误读的一处，对照直接检验。初稿后反查原文的重要反例是否被漏掉。
- 所有定量、方法、解剖、限定和图像主张均须能追溯至准确定位。claim_type 区分 direct_result、author_interpretation、editorial_explanation、editorial_extension。观点与解释保留出处和相应语气。缺证据删去或回查，缺核心依据停止正式交付。

## 方法与文章

- 依 [文章结构](../../schemas/article.schema.json) 生成 schema_version=8、publication_mode=draft_only 的 article.json。先用一个实例推演原始测量怎样成为主要结果，再写方法。正文保留复现关键选择与解释主图必需的信息，读完应能说清“谁与谁比、怎样算、差异意味着什么”。
- method_map 按核心分析分条，name、purpose、section_heading 对应方法小标题，importance 取 core、supporting 或 routine。data 记样本、模态、训练/测试角色、单位与维度，processing_steps 记软件、加工及参数，statistics 记模型、协变量、阈值、校正、重抽样和验证，source_locators 精确到节、页或图表。按需记录 outputs。critical_missing_details 只写直接影响解释的缺失或用户指定核查。每条核验后标记，不用软件默认值填空。
- 图像按正式任务的原图规则选用，原文图号、面板、许可和来源留在结构化记录。正文先说明比较与发现，再接图片。同步 figure-list.md、evidence-map.md，method-map.md 用 scripts/render_method_map.py 从 JSON 导出。内部核查路径和标签不入正文。

## 一次有针对性的复核

- 定稿前只读对照最多五篇已完成旧稿。用 `python "<plugin-root>/scripts/editorial_scan.py" <当前稿.json> --history <旧稿1.json> <旧稿2.json>` 提取导读、段落位置和结果标题。只在发现同构或歧义时取相关原段。历史稿只用于风格，不能提供本篇事实。批量比较各篇开头的句法与叙述重心，避免整批套同一问句或陈述句。
- 局部修订先明确保护范围。按“必改、可优化、保留”判断整段，先纠正证据错误，再删重复，补必要的推理，最后润色。只改获准块及对应证据和图注。受保护内容保持一致。用户仅要意见时只给需要改的段落及完整替换文。
- 交给 qa-wechat-article 核验。完整记录留在本地，聊天仅报关键差异、待核实项与交付所需信息。不得因节省 token 略掉关键方法、原图核验或反例。
