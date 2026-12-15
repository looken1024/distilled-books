# 《儒林外史》蒸馏索引

- **作品**：儒林外史（吴敬梓，清；56 回原文、327,380 字）
- **来源**：5000言《儒林外史》小说原文全集在线阅读（公版；`https://rulin.5000yan.com/`，从目录页收集 56 回条目页，抓取 `article.reading-content` 内原文 `<p>` 段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：儒林外史讽刺白描法（`rulinwaishi-satirical-portrayal`）
- **语料缺口**：站点白话讲解未收；回目标题在语料中已去空格，按原样照录；异体与通假依原样保留，不臆改
- **版权**：清代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；科举礼教与等级中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；术语说明与取舍说明 |
| 2 | [rulinwaishi-satirical-portrayal/SKILL.md](./rulinwaishi-satirical-portrayal/SKILL.md) | RIA++ 六段；六步：立旨→立范→白描→对照→婉讽→收思 |
| 2.5 | [知识卡片](../../knowledge-base/cards/儒林外史-吴敬梓/card-rulinwaishi-satirical-portrayal.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/儒林外史-吴敬梓/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：审美与表达](../../knowledge-base/topics/审美与表达.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加儒林外史可证伪假设一节 |
| 4 | [test-prompts.json](./rulinwaishi-satirical-portrayal/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、科举礼教与等级中性化 |
| — | [source/](./source/) | 56 回文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/儒林外史-吴敬梓_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → rulinwaishi-satirical-portrayal/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/儒林外史-吴敬梓/card-rulinwaishi-satirical-portrayal.md
      → _index.md
      → topics/审美与表达.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| rulinwaishi-satirical-portrayal/SKILL.md | ✓ |
| rulinwaishi-satirical-portrayal/test-prompts.json | ✓ |
| knowledge-base/cards/儒林外史-吴敬梓/ | ✓ |
| knowledge-base/topics/审美与表达.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（56 回 + 全文 + manifest） | ✓ |
