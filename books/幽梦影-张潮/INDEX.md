# 《幽梦影》蒸馏索引

- **作品**：幽梦影（张潮，清；219 则）
- **来源**：5000言《幽梦影》原文全文页（公版；source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：幽梦影清言法（`youmengying-clear-aphorism`）
- **语料缺口**：以 219 则正文为主；序跋、评者小传、注释、白话译文未收
- **版权**：清代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；容貌与性别语境中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明 |
| 2 | [youmengying-clear-aphorism/SKILL.md](./youmengying-clear-aphorism/SKILL.md) | RIA++ 六段；六步：取象→对偶→翻案→留白→分境→评点 |
| 2.5 | [知识卡片](../../knowledge-base/cards/幽梦影-张潮/card-youmengying-clear-aphorism.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/幽梦影-张潮/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：短句表达与审美写作](../../knowledge-base/topics/短句表达与审美写作.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加幽梦影可证伪假设一节 |
| 4 | [test-prompts.json](./youmengying-clear-aphorism/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、审美语境中性化 |
| — | [source/](./source/) | 219 则文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/幽梦影-张潮_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → youmengying-clear-aphorism/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/幽梦影-张潮/card-youmengying-clear-aphorism.md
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
| youmengying-clear-aphorism/SKILL.md | ✓ |
| youmengying-clear-aphorism/test-prompts.json | ✓ |
| knowledge-base/cards/幽梦影-张潮/ | ✓ |
| knowledge-base/topics/短句表达与审美写作.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（219 则 + 全文 + manifest） | ✓ |
