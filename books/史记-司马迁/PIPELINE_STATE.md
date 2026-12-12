# PIPELINE_STATE — shiji-governance-judgment

- **slug**: shiji-governance-judgment
- **书名**: 史记（本名《太史公书》）
- **作者**: 司马迁（西汉）
- **当前阶段**: 已完成（阶段 0 → 1 → 1.5 → 2 → 2.5 → 4 → 5.0）
- **输出模式**: single（单技能 RIA++，沿用 distilled-books repo 既有配置）
- **结构**: 对齐 distilled-books（BOOK_OVERVIEW / INDEX / VERIFICATION / PUBLISH_REPORT / candidates / rejected / source / knowledge-base / <slug>/SKILL.md + test-prompts.json）
- **环境**: /home/work/miniconda3/bin/python (3.11) + cangjie validate_skill_pack
- **素材来源**（详见 source/manifest.json，130 篇，grade A）:
  - 公版全文 `source/史记-司马迁_全文.txt`（620,465 字），来自 shiji.5000yan.com 原文及注释页
  - 本纪 12 / 表 10 / 书 8 / 世家 30 / 列传 70；第 22 篇原文缺失（空文件）、表数据省略，已标注

## 阶段进度
- [x] 阶段 0: BOOK_OVERVIEW.md（四路研究员分块通读；13 条核心命题；语料缺口说明）
- [x] 阶段 1: candidates/ 五路提取（框架 20 / 原则 18 / 案例 16 / 反例 16 / 术语 24，共 94 单元 / 99 引文）
- [x] 阶段 1.5: VERIFICATION.md（90 通过 / 0 拒绝 / 4 降级）+ rejected/terms-downgrade.md
- [x] 阶段 2: shiji-governance-judgment/SKILL.md（RIA++ 六段；14 段 R 引文逐字核验通过）
- [x] 阶段 2.5: knowledge-base/cards/史记-司马迁/{card-shiji-governance-judgment.md,_index.md} + topics/治理与关系.md + topics/战略决策.md + synthesis/待验证假设.md（追加条目）
- [x] 阶段 4: shiji-governance-judgment/test-prompts.json（10 条：5 应调用 / 3 诱饵 / 2 边界）
- [x] 阶段 5.0: INDEX.md + PUBLISH_REPORT.md（按仓库新约定提交发布）

## 保真度声明
本书语料为本地真实公版全文（source grade A），所有 R 段与候选池引文均逐字比对通过，简体照录、每段 ≤150 字。第 22 篇《汉兴以来将相名臣年表》原文缺失、表类表格数据省略，相关方法不输出、不凭记忆补写。通行语「究天人之际，通古今之变」「以史为镜」「唇亡齿寒」等已降级标注，不冒充原词。

## 校验记录
- 阶段 0 四路简报引文：247/247 逐字命中对应篇文件，全部 ≤150 字
- 候选池引文：99/99 逐字命中对应篇文件，最长 126 字
- SKILL.md R 段：14/14 逐字命中对应篇文件，全部 ≤150 字
- 知识卡片引文：全部逐字命中（非原文短语已去除引号或标注）
- INDEX 相对链接：全部指向存在文件（使用 `knowledge-base/` 实际目录名）

## 交付物
- 技能入口：`shiji-governance-judgment/SKILL.md`
- 压测集：`shiji-governance-judgment/test-prompts.json`
- 安装状态：未安装为 opencode skill（沿用「只留在仓库」的确认）
- 发布状态：按仓库「每次改完必须提交并发布」约定提交并推送 `origin/main`（HTTPS 无凭据，使用本机 SSH key）
