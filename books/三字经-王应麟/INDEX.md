# 《三字经》蒸馏索引

- **作品**：三字经（旧题王应麟，宋元之际；131 段三字韵语、2,096 字）
- **来源**：5000言「诗词通典」《三字经》全文页（公版；`https://5000yan.com/poet/sanzijing.html`，逐段 `pt-book-text` 原文，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：三字经循序启蒙法（`sanzijing-graded-enlightenment`）
- **语料缺口**：底本为后世通行修订本，含「茍不教」「帷一经」「酸甘甘」「今改制，称行省，三十五」等异文或疑字，依底本保留、不臆改；站点导读、注音、典故讲解与音频未收
- **版权**：宋元之际作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；三纲五常与劝学中分化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；异文保留与取舍说明 |
| 2 | [sanzijing-graded-enlightenment/SKILL.md](./sanzijing-graded-enlightenment/SKILL.md) | RIA++ 六段；六步：立教→举验→识类→明序→贯史→劝学 |
| 2.5 | [知识卡片](../../knowledge-base/cards/三字经-王应麟/card-sanzijing-graded-enlightenment.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/三字经-王应麟/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：知识分类与学习路径](../../knowledge-base/topics/知识分类与学习路径.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加三字经可证伪假设一节 |
| 4 | [test-prompts.json](./sanzijing-graded-enlightenment/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、三纲五常与劝学中分化 |
| — | [source/](./source/) | 131 段文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/三字经-王应麟_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → sanzijing-graded-enlightenment/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/三字经-王应麟/card-sanzijing-graded-enlightenment.md
      → _index.md
      → topics/知识分类与学习路径.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| sanzijing-graded-enlightenment/SKILL.md | ✓ |
| sanzijing-graded-enlightenment/test-prompts.json | ✓ |
| knowledge-base/cards/三字经-王应麟/ | ✓ |
| knowledge-base/topics/知识分类与学习路径.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（131 段 + 全文 + manifest） | ✓ |
