# 《西京杂记》蒸馏索引

- **作品**：西京杂记（旧题刘歆/葛洪，晋；132 条原文、11,793 字）
- **来源**：5000言《西京杂记》原文翻译及注释页（公版；`https://xijingzaji.5000yan.com/`，从目录页收集 132 条条目页，抓取 `para-yuanwen` 干净原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：西京杂记遗闻汇编法（`xijingzaji-anecdote-compilation`）
- **语料缺口**：每条页含干净段与带注释编号段，只取干净段；白话翻译与注释未收；作者归属有争议，按底本保留、只作历史文本
- **版权**：晋代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；宫廷等级与方术怪异中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；注释段与争议处理说明 |
| 2 | [xijingzaji-anecdote-compilation/SKILL.md](./xijingzaji-anecdote-compilation/SKILL.md) | RIA++ 六段；六步：立旨→分条→分类→征实→以小见大→存异 |
| 2.5 | [知识卡片](../../knowledge-base/cards/西京杂记-刘歆葛洪/card-xijingzaji-anecdote-compilation.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/西京杂记-刘歆葛洪/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：城市观察与市井记录](../../knowledge-base/topics/城市观察与市井记录.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加西京杂记可证伪假设一节 |
| 4 | [test-prompts.json](./xijingzaji-anecdote-compilation/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、宫廷等级与方术怪异中性化 |
| — | [source/](./source/) | 132 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/西京杂记-刘歆葛洪_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → xijingzaji-anecdote-compilation/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/西京杂记-刘歆葛洪/card-xijingzaji-anecdote-compilation.md
      → _index.md
      → topics/城市观察与市井记录.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| xijingzaji-anecdote-compilation/SKILL.md | ✓ |
| xijingzaji-anecdote-compilation/test-prompts.json | ✓ |
| knowledge-base/cards/西京杂记-刘歆葛洪/ | ✓ |
| knowledge-base/topics/城市观察与市井记录.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（132 条 + 全文 + manifest） | ✓ |
