# 《黄帝内经》蒸馏索引

- **作品**：黄帝内经（佚名，先秦至西汉；本站收录素问 + 灵枢 71 篇原文）
- **来源**：5000言《黄帝内经》原文条目页（公版；`neijing.5000yan.com`，逐篇 `reading-content` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：黄帝内经治未病决策法（`huangdineijing-preventive-decision`）
- **语料缺口**：5000言选篇整理本（素问 35 篇 + 灵枢 36 篇），非全本 162 篇；白话导读、注音、图片、校注未收；底本异体字按原样保留
- **版权**：先秦至西汉作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；医学与术数语境中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；与伤寒论分工 |
| 2 | [huangdineijing-preventive-decision/SKILL.md](./huangdineijing-preventive-decision/SKILL.md) | RIA++ 六段；六步：顺时→守本→四诊→标本→微治→避过 |
| 2.5 | [知识卡片](../../knowledge-base/cards/黄帝内经-佚名/card-huangdineijing-preventive-decision.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/黄帝内经-佚名/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加黄帝内经可证伪假设一节 |
| 4 | [test-prompts.json](./huangdineijing-preventive-decision/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、医学与术数语境中性化 |
| — | [source/](./source/) | 71 篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/黄帝内经-佚名_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → huangdineijing-preventive-decision/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/黄帝内经-佚名/card-huangdineijing-preventive-decision.md
      → _index.md
      → topics/理性决策与认知偏误.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| huangdineijing-preventive-decision/SKILL.md | ✓ |
| huangdineijing-preventive-decision/test-prompts.json | ✓ |
| knowledge-base/cards/黄帝内经-佚名/ | ✓ |
| knowledge-base/topics/理性决策与认知偏误.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（71 篇 + 全文 + manifest） | ✓ |
