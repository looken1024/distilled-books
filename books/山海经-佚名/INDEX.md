# 《山海经》蒸馏索引

- **作品**：山海经（佚名，先秦至西汉；18 卷、622 条原文）
- **来源**：5000言《山海经》原文条目页（公版；`shanhaijing.5000yan.com`，逐条 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：山海经分类编目法（`shanhaijing-classified-catalog`）
- **语料缺口**：4 条因站点分页末尾截断（4·1、5·32、9·9、12·11），按底本保留不补写；罕见字以站点占位符保留；白话译文、注释、配图未收
- **版权**：先秦至西汉作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；神话与效用语境中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 94/94 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；分页截断与罕见字处理 |
| 2 | [shanhaijing-classified-catalog/SKILL.md](./shanhaijing-classified-catalog/SKILL.md) | RIA++ 六段；六步：定界→序列→立目→状物→系联→存疑 |
| 2.5 | [知识卡片](../../knowledge-base/cards/山海经-佚名/card-shanhaijing-classified-catalog.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/山海经-佚名/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：异闻记录与口述史](../../knowledge-base/topics/异闻记录与口述史.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加山海经可证伪假设一节 |
| 4 | [test-prompts.json](./shanhaijing-classified-catalog/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、神话与效用语境中性化 |
| — | [source/](./source/) | 622 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/山海经-佚名_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → shanhaijing-classified-catalog/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/山海经-佚名/card-shanhaijing-classified-catalog.md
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
| shanhaijing-classified-catalog/SKILL.md | ✓ |
| shanhaijing-classified-catalog/test-prompts.json | ✓ |
| knowledge-base/cards/山海经-佚名/ | ✓ |
| knowledge-base/topics/异闻记录与口述史.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（622 条 + 全文 + manifest） | ✓ |
