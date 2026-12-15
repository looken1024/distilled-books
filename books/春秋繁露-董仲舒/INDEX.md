# 《春秋繁露》蒸馏索引

- **作品**：春秋繁露（董仲舒，西汉；今存 79 篇原文、155,445 字）
- **来源**：5000言《春秋繁露》原文/翻译/注释页（公版；`https://chunqiufanlu.5000yan.com/`，从目录页收集 79 篇条目页，抓取 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：春秋繁露微言大义解读法（`chunqiufanlu-subtle-interpretation`）
- **语料缺口**：今本八十二篇阙三篇，底本实存 79 篇，按底本保留；白话翻译、题解与注释未收；原文句子多无句末标点，逐字保留
- **版权**：西汉作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；天人感应与等级名分中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；标点订正与取舍说明 |
| 2 | [chunqiufanlu-subtle-interpretation/SKILL.md](./chunqiufanlu-subtle-interpretation/SKILL.md) | RIA++ 六段；六步：立宗→属辞→辨名→分等→类推→决疑 |
| 2.5 | [知识卡片](../../knowledge-base/cards/春秋繁露-董仲舒/card-chunqiufanlu-subtle-interpretation.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/春秋繁露-董仲舒/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：规则解释与程序复核](../../knowledge-base/topics/规则解释与程序复核.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加春秋繁露可证伪假设一节 |
| 4 | [test-prompts.json](./chunqiufanlu-subtle-interpretation/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、天人感应与等级名分中性化 |
| — | [source/](./source/) | 79 篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/春秋繁露-董仲舒_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → chunqiufanlu-subtle-interpretation/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/春秋繁露-董仲舒/card-chunqiufanlu-subtle-interpretation.md
      → _index.md
      → topics/规则解释与程序复核.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| chunqiufanlu-subtle-interpretation/SKILL.md | ✓ |
| chunqiufanlu-subtle-interpretation/test-prompts.json | ✓ |
| knowledge-base/cards/春秋繁露-董仲舒/ | ✓ |
| knowledge-base/topics/规则解释与程序复核.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（79 篇 + 全文 + manifest） | ✓ |
