# 发布预检报告（阶段 5.0）

> 本报告对蒸馏产物做内容与合规预检，不实际发布到外部仓库。

## 一、产物完整性

| 检查项 | 结果 |
|--------|------|
| BOOK_OVERVIEW.md（阶段 0） | ✓ 存在，含结构/解释/批判/应用四步与 10 条关键任务 |
| candidates 五路（阶段 1） | ✓ frameworks / principles / cases / counterexamples / terms 齐全（91 条） |
| VERIFICATION.md（阶段 1.5） | ✓ 三重验证记录，可执行单元 35 条 |
| rejected/terms-downgrade.md | ✓ 2 条术语降级（费留误置 / bonkers 非中性） |
| SKILL.md RIA++ 六段（阶段 2） | ✓ R / I / A1 / A2 / E / B 齐全 |
| test-prompts.json（阶段 4） | ✓ 10 条，JSON 合法，5 应调用 / 3 诱饵 / 2 边界 |
| INDEX.md / 引用图 / 跨链校验 | ✓ |
| source/ + manifest.json | ✓ |

## 二、质量红线自查

| 红线 | 结果 |
|------|------|
| 每个能力通过三重验证 | ✓（可执行单元均在 VERIFICATION 标注 V1/V2/V3） |
| 能力卡 R/I/A1/A2/E/B 六段完整 | ✓ |
| 原文引用 ≤150 字/段（英文 ≤100 词/段） | ✓（SKILL.md 各 R 段为短句） |
| A1 有原书案例，且不冒充实测 | ✓（案例均标注出处 psy/ww） |
| 术语为作者本人用法 | ✓（已删除跨书的「费留」） |
| 不提供危险/操纵操作 | ✓（B 段明确拒绝操纵术/具体标的指令） |

## 三、来源与合规

- **版权**：整书有版权，本次仅以**公开发表、经授权**的两篇演讲全文为事实源（fs.blog 页面注明 "published with written permission from Peter Kaufman and Charlie Munger"），引用为短句，属合理引用。
- **中性化**：军事无关；但涉及「操纵/影响他人」内容已剥离为「识别与抵御」，不提供施害步骤。
- **投资建议**：SKILL.md 与 test-prompts 均明确「不提供具体标的/仓位」，避免被当作投资建议。

## 四、遗留与后续

- **needs_review**：ww 中 35% 税率的长期复利算例、部分量化方向，未硬化为计算公式（避免以偏概全）。
- **可进化**：test-prompts.json 采用 darwin 兼容格式，可直接接入 darwin-skill 做自动进化。
- **建议下一步**：如需纳入 `distilled-books` 仓库，将本目录按 repo 布局放置即可；如需分发为可调用 skill，将 `munger-rational-decision/` 安装到 skills 目录。
