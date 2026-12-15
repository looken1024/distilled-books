# 《尔雅》蒸馏索引

- **作品**：尔雅（佚名，先秦至西汉累积成书；1,452 条原文）
- **来源**：5000言《尔雅》原文/翻译在线阅读（公版；`erya.5000yan.com`，逐条 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：尔雅分类释义法（`erya-classification-glossary`）
- **语料缺口**：4 个条目页返回 404 按底本留空；部分罕见字以空缺保留；少数条目混入他书内容（如条174、175、576）不用于引文；白话翻译、注释与配图未收
- **版权**：先秦至西汉作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；名物礼制与等级中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；缺字与窜入条目的引用定位处理 |
| 2 | [erya-classification-glossary/SKILL.md](./erya-classification-glossary/SKILL.md) | RIA++ 六段；六步：分类→归同→正名→别嫌→互训→检用 |
| 2.5 | [知识卡片](../../knowledge-base/cards/尔雅-佚名/card-erya-classification-glossary.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/尔雅-佚名/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：知识分类与学习路径](../../knowledge-base/topics/知识分类与学习路径.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加尔雅可证伪假设一节 |
| 4 | [test-prompts.json](./erya-classification-glossary/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、名物礼制与等级中性化 |
| — | [source/](./source/) | 1,452 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/尔雅-佚名_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → erya-classification-glossary/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/尔雅-佚名/card-erya-classification-glossary.md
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
| erya-classification-glossary/SKILL.md | ✓ |
| erya-classification-glossary/test-prompts.json | ✓ |
| knowledge-base/cards/尔雅-佚名/ | ✓ |
| knowledge-base/topics/知识分类与学习路径.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（1,452 条 + 全文 + manifest） | ✓ |
