# PIPELINE_STATE — poor-charlies-almanack

- **slug**: poor-charlies-almanack
- **当前阶段**: 已完成（阶段 0 → 1 → 1.5 → 2 → 4 → 5.0）
- **输出模式**: single（沿用 distilled-books repo 既有配置）
- **结构**: 对齐 looken1024/distilled-books（BOOK_OVERVIEW / INDEX / VERIFICATION / PUBLISH_REPORT / candidates / rejected / source / <slug>/SKILL.md + test-prompts.json）
- **环境**: /home/work/miniconda3/bin/python (3.11.4) + PyYAML 6.0.4 + jsonschema
- **素材来源**:
  - source/01-psychology-of-human-misjudgment.md（《人类误判心理学》2005 修订版，fs.blog 授权全文）
  - source/02-elementary-worldly-wisdom.md（《论基本的、普世的智慧》USC 1994，fs.blog 全文）
  - source/manifest.json

## 阶段进度
- [x] 阶段 0: BOOK_OVERVIEW.md
- [x] 阶段 1: candidates/ 五路提取（91 条）
- [x] 阶段 1.5: VERIFICATION.md + rejected/terms-downgrade.md
- [x] 阶段 2: munger-rational-decision/SKILL.md（RIA++ 六段）
- [x] 阶段 4: munger-rational-decision/test-prompts.json（10 条）
- [x] 阶段 5.0: INDEX.md + PUBLISH_REPORT.md

## 交付物
- 技能入口：munger-rational-decision/SKILL.md
- 直接可喂给 darwin-skill 进化：munger-rational-decision/test-prompts.json
