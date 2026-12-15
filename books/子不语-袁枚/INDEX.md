# 《子不语》蒸馏索引

- **作品**：子不语（袁枚，清；1024 篇原文、357,602 字）
- **来源**：5000言《子不语》小说在线阅读（公版；`https://zibuyu.5000yan.com/`，从目录页收集 1024 篇条目页，抓取 `article.reading-content` 内原文 `<p>` 段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：子不语游戏志怪法（`zibuyu-playful-anecdote`）
- **语料缺口**：6 篇标题标注「删」、无正文，按底本留空、候选未引用；注释与白话讲解未收；原文内嵌引号照录
- **版权**：清代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；鬼神因果与果报中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；删标记篇与取舍说明 |
| 2 | [zibuyu-playful-anecdote/SKILL.md](./zibuyu-playful-anecdote/SKILL.md) | RIA++ 六段；六步：随录→戏笔→讽世→考据→存疑→收束 |
| 2.5 | [知识卡片](../../knowledge-base/cards/子不语-袁枚/card-zibuyu-playful-anecdote.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/子不语-袁枚/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：异闻记录与口述史](../../knowledge-base/topics/异闻记录与口述史.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加子不语可证伪假设一节 |
| 4 | [test-prompts.json](./zibuyu-playful-anecdote/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、鬼神因果与果报中性化 |
| — | [source/](./source/) | 1024 篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/子不语-袁枚_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → zibuyu-playful-anecdote/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/子不语-袁枚/card-zibuyu-playful-anecdote.md
      → _index.md
      → topics/异闻记录与口述史.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| zibuyu-playful-anecdote/SKILL.md | ✓ |
| zibuyu-playful-anecdote/test-prompts.json | ✓ |
| knowledge-base/cards/子不语-袁枚/ | ✓ |
| knowledge-base/topics/异闻记录与口述史.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（1024 篇 + 全文 + manifest） | ✓ |
