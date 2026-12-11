# PIPELINE_STATE — how-not-to-invest

- **slug**: how-not-to-invest
- **书名**: 投资赢在不犯错（How Not to Invest）
- **作者**: Barry Ritholtz
- **当前阶段**: 已完成（阶段 0 → 1 → 1.5 → 2 → 4 → 5.0）
- **输出模式**: single（单技能 RIA++，沿用 distilled-books repo 既有配置）
- **结构**: 对齐 looken1024/distilled-books（BOOK_OVERVIEW / INDEX / VERIFICATION / PUBLISH_REPORT / candidates / rejected / source / <slug>/SKILL.md + test-prompts.json）
- **环境**: /home/work/miniconda3/bin/python (3.11) + cangjie validate_skill_pack
- **素材来源**（详见 source/manifest.json，13 条，grade B）:
  - ritholtz.com 作者博客（10 大板块、avoid errors、most important ideas）
  - 天下杂志 books.cw.com.tw（书讯/推荐序/拿铁谬误书摘）
  - cheers.com.tw、harpersbazaar、Morningstar/Kiplinger 访谈、michaeljamesonmoney/escarpment 书评
  - panrolling 日文版目录 / Perlego 英文目录（章节结构）

## 阶段进度
- [x] 阶段 0: BOOK_OVERVIEW.md
- [x] 阶段 1: candidates/ 五路提取（67 条）
- [x] 阶段 1.5: VERIFICATION.md + rejected/needs-review.md
- [x] 阶段 2: how-not-to-invest/SKILL.md（RIA++ 六段）
- [x] 阶段 4: how-not-to-invest/test-prompts.json（10 条）
- [x] 阶段 5.0: INDEX.md + PUBLISH_REPORT.md

## 保真度声明
本书为 2025/2026 新书、电子书带 DRM，未取得完整正文。本蒸馏 **source grade B（medium fidelity）**：R 段为要点概括而非逐字原文，精确数据与轶事细节标 needs_review。结构与方法可靠，取得合法全本后可升到 A-。

## 交付物
- 技能入口：how-not-to-invest/SKILL.md
- 直接可喂给 darwin-skill 进化：how-not-to-invest/test-prompts.json
