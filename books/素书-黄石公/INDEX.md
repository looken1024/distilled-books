# 《素书》蒸馏索引

- **作品**：素书（旧题黄石公；137 条原文）
- **来源**：5000言《素书》全文（公版；`sushu.5000yan.com`，逐条 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：素书决策格言法（`sushu-decision-aphorism`）
- **语料缺口**：站点按句分页、条目无独立标题，按条目号引用；注释编号已剔除；白话解读与配图未收
- **版权**：秦汉作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；天命吉凶与权谋中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 106/106、引用位置 106/106 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；权谋与引用定位处理 |
| 2 | [sushu-decision-aphorism/SKILL.md](./sushu-decision-aphorism/SKILL.md) | RIA++ 六段；六步：立本→待时→识人→修己→避过→正己 |
| 2.5 | [知识卡片](../../knowledge-base/cards/素书-黄石公/card-sushu-decision-aphorism.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/素书-黄石公/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：战略决策](../../knowledge-base/topics/战略决策.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加素书可证伪假设一节 |
| 4 | [test-prompts.json](./sushu-decision-aphorism/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、天命吉凶与权谋中性化 |
| — | [source/](./source/) | 137 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/素书-黄石公_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → sushu-decision-aphorism/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/素书-黄石公/card-sushu-decision-aphorism.md
      → _index.md
      → topics/战略决策.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| sushu-decision-aphorism/SKILL.md | ✓ |
| sushu-decision-aphorism/test-prompts.json | ✓ |
| knowledge-base/cards/素书-黄石公/ | ✓ |
| knowledge-base/topics/战略决策.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（137 条 + 全文 + manifest） | ✓ |
