# 《小窗幽记》蒸馏索引

- **作品**：小窗幽记（陈继儒，明；十二卷 950 则原文）
- **来源**：5000言《小窗幽记》原文与白话译文（公版；`xiaochuangyouji.5000yan.com`，逐条 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：小窗幽记分卷清言法（`xiaochuangyouji-themed-aphorism`）
- **语料缺口**：站点按「卷-则」编号、条目无独立标题，按条目号引用；注释编号已剔除；白话译文、配图未收
- **版权**：明代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；情语绮语与禅趣中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；分卷编号与情语中性化处理 |
| 2 | [xiaochuangyouji-themed-aphorism/SKILL.md](./xiaochuangyouji-themed-aphorism/SKILL.md) | RIA++ 六段；六步：立卷→取象→对偶→翻案→留白→点醒 |
| 2.5 | [知识卡片](../../knowledge-base/cards/小窗幽记-陈继儒/card-xiaochuangyouji-themed-aphorism.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/小窗幽记-陈继儒/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：短句表达与审美写作](../../knowledge-base/topics/短句表达与审美写作.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加小窗幽记可证伪假设一节 |
| 4 | [test-prompts.json](./xiaochuangyouji-themed-aphorism/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、情语绮语与禅趣中性化 |
| — | [source/](./source/) | 950 则文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/小窗幽记-陈继儒_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → xiaochuangyouji-themed-aphorism/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/小窗幽记-陈继儒/card-xiaochuangyouji-themed-aphorism.md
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
| xiaochuangyouji-themed-aphorism/SKILL.md | ✓ |
| xiaochuangyouji-themed-aphorism/test-prompts.json | ✓ |
| knowledge-base/cards/小窗幽记-陈继儒/ | ✓ |
| knowledge-base/topics/短句表达与审美写作.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（950 则 + 全文 + manifest） | ✓ |
