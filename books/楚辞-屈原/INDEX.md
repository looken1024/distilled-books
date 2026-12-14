# 《楚辞》蒸馏索引

- **作品**：楚辞（屈原等；18 篇目组、148 条原文）
- **来源**：5000言《楚辞》原文条目页（公版；`chuci.5000yan.com`，逐条 `poem-verse` / `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：楚辞象征铺陈法（`chuci-symbolic-elaboration`）
- **语料缺口**：站点分页较细（离骚 12 页、九章多页），按页逐条落盘；同页两份原文已去重；注释编号已剔除；白话译文、注释、配图未收
- **版权**：战国时期作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；神话、占验与自毁意象中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 106/106 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；重复段落与注释编号处理 |
| 2 | [chuci-symbolic-elaboration/SKILL.md](./chuci-symbolic-elaboration/SKILL.md) | RIA++ 六段；六步：立根→象喻→铺陈→问询→对照→收束 |
| 2.5 | [知识卡片](../../knowledge-base/cards/楚辞-屈原/card-chuci-symbolic-elaboration.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/楚辞-屈原/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：审美与表达](../../knowledge-base/topics/审美与表达.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加楚辞可证伪假设一节 |
| 4 | [test-prompts.json](./chuci-symbolic-elaboration/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、神话与象征语境中性化 |
| — | [source/](./source/) | 148 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/楚辞-屈原_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → chuci-symbolic-elaboration/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/楚辞-屈原/card-chuci-symbolic-elaboration.md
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
| chuci-symbolic-elaboration/SKILL.md | ✓ |
| chuci-symbolic-elaboration/test-prompts.json | ✓ |
| knowledge-base/cards/楚辞-屈原/ | ✓ |
| knowledge-base/topics/审美与表达.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（148 条 + 全文 + manifest） | ✓ |
