# 《伤寒论》蒸馏索引

- **作品**：伤寒论（张仲景，东汉；23 篇、1,057 段原文）
- **来源**：5000言《伤寒论》原文全文页（公版；`shanghanlun.5000yan.com`，逐篇 `para-yuanwen` 原文段，source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：伤寒论辨证决策法（`shanghanlun-pattern-decision`）
- **语料缺口**：以 23 篇原文为主；林亿等校注按语、白话译文、方歌、斗历占法细节未收；底本夹注按原样保留
- **版权**：东汉作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；医学语境中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 94/94 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明 |
| 2 | [shanghanlun-pattern-decision/SKILL.md](./shanghanlun-pattern-decision/SKILL.md) | RIA++ 六段；六步：提纲→合参→传变→治法→方证→收束 |
| 2.5 | [知识卡片](../../knowledge-base/cards/伤寒论-张仲景/card-shanghanlun-pattern-decision.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/伤寒论-张仲景/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加伤寒论可证伪假设一节 |
| 4 | [test-prompts.json](./shanghanlun-pattern-decision/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、医学语境中性化 |
| — | [source/](./source/) | 23 篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/伤寒论-张仲景_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → shanghanlun-pattern-decision/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/伤寒论-张仲景/card-shanghanlun-pattern-decision.md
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
| shanghanlun-pattern-decision/SKILL.md | ✓ |
| shanghanlun-pattern-decision/test-prompts.json | ✓ |
| knowledge-base/cards/伤寒论-张仲景/ | ✓ |
| knowledge-base/topics/理性决策与认知偏误.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（23 篇 + 全文 + manifest） | ✓ |
