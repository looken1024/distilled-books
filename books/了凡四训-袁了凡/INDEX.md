# 《了凡四训》蒸馏索引

- **作品**：了凡四训（袁了凡，明；立命之学、改过之法、积善之方、谦德之效四篇 87 条原文）
- **来源**：5000言《了凡四训》原文及翻译（公版；`liaofansixun.5000yan.com`，逐条 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：了凡四训改命修己法（`liaofansixun-self-reform`）
- **语料缺口**：站点按条目分页、条目无独立标题，按条目号并标注篇名引用；白话译文、注释与配图未收
- **版权**：明代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；命数因果与符咒中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；篇名与引用定位处理 |
| 2 | [liaofansixun-self-reform/SKILL.md](./liaofansixun-self-reform/SKILL.md) | RIA++ 六段；六步：立命→知非→改过→积善→持谦→验效 |
| 2.5 | [知识卡片](../../knowledge-base/cards/了凡四训-袁了凡/card-liaofansixun-self-reform.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/了凡四训-袁了凡/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加了凡四训可证伪假设一节 |
| 4 | [test-prompts.json](./liaofansixun-self-reform/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、命数因果与符咒中性化 |
| — | [source/](./source/) | 87 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/了凡四训-袁了凡_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → liaofansixun-self-reform/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/了凡四训-袁了凡/card-liaofansixun-self-reform.md
      → _index.md
      → topics/目标执行.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| liaofansixun-self-reform/SKILL.md | ✓ |
| liaofansixun-self-reform/test-prompts.json | ✓ |
| knowledge-base/cards/了凡四训-袁了凡/ | ✓ |
| knowledge-base/topics/目标执行.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（87 条 + 全文 + manifest） | ✓ |
