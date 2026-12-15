# 《浮生六记》蒸馏索引

- **作品**：浮生六记（沈复，清；21 页中 6 篇有正文、116,876 字）
- **来源**：5000言《浮生六记》原文全文页（公版；`https://fushengliuji.5000yan.com/`，从目录页收集 21 个条目页，抓取 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：浮生六记细节回忆法（`fushengliuji-detail-memoir`）
- **语料缺口**：21 页中仅篇1–6 有正文，篇7–21（序跋题咏、年表、考订）无正文留空；卷五、卷六作者归属有争议，按底本保留、只作历史文本；白话翻译未收
- **版权**：清代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；古代婚姻与性别中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；空页与争议卷处理说明 |
| 2 | [fushengliuji-detail-memoir/SKILL.md](./fushengliuji-detail-memoir/SKILL.md) | RIA++ 六段；六步：立忆→分卷→白描→观微→寄情→存真 |
| 2.5 | [知识卡片](../../knowledge-base/cards/浮生六记-沈复/card-fushengliuji-detail-memoir.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/浮生六记-沈复/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：审美与表达](../../knowledge-base/topics/审美与表达.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加浮生六记可证伪假设一节 |
| 4 | [test-prompts.json](./fushengliuji-detail-memoir/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、古代婚姻与性别中性化 |
| — | [source/](./source/) | 6 篇正文 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/浮生六记-沈复_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → fushengliuji-detail-memoir/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/浮生六记-沈复/card-fushengliuji-detail-memoir.md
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
| fushengliuji-detail-memoir/SKILL.md | ✓ |
| fushengliuji-detail-memoir/test-prompts.json | ✓ |
| knowledge-base/cards/浮生六记-沈复/ | ✓ |
| knowledge-base/topics/审美与表达.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（6 篇正文 + 全文 + manifest） | ✓ |
