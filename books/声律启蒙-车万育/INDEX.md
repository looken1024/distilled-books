# 《声律启蒙》蒸馏索引

- **作品**：声律启蒙（车万育，清；上下卷三十韵、90 段原文）
- **来源**：5000言「诗词通典」《声律启蒙》全文页（公版；`https://5000yan.com/poet/shenglvqimeng.html`，按韵分章、逐段 `pt-book-text` 原文，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：声律启蒙属对训练法（`shenglvqimeng-parallelism-training`）
- **语料缺口**：无；原文页无注释编号、无白话翻译混入、无缺字与配图
- **版权**：清代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；典故格律与等级中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；1 处段号订正；取舍说明 |
| 2 | [shenglvqimeng-parallelism-training/SKILL.md](./shenglvqimeng-parallelism-training/SKILL.md) | RIA++ 六段；六步：定韵→配词→衡声→属句→用事→进阶 |
| 2.5 | [知识卡片](../../knowledge-base/cards/声律启蒙-车万育/card-shenglvqimeng-parallelism-training.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/声律启蒙-车万育/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：短句表达与审美写作](../../knowledge-base/topics/短句表达与审美写作.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加声律启蒙可证伪假设一节 |
| 4 | [test-prompts.json](./shenglvqimeng-parallelism-training/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、典故格律与等级中性化 |
| — | [source/](./source/) | 90 段文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/声律启蒙-车万育_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → shenglvqimeng-parallelism-training/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/声律启蒙-车万育/card-shenglvqimeng-parallelism-training.md
      → _index.md
      → topics/短句表达与审美写作.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| shenglvqimeng-parallelism-training/SKILL.md | ✓ |
| shenglvqimeng-parallelism-training/test-prompts.json | ✓ |
| knowledge-base/cards/声律启蒙-车万育/ | ✓ |
| knowledge-base/topics/短句表达与审美写作.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（90 段 + 全文 + manifest） | ✓ |
