# 《三国志》蒸馏索引

- **作品**：三国志（陈寿撰，西晋；裴松之注，南朝宋；语料为陈寿正文 1,034 段、97,438 字）
- **来源**：5000言《三国志》原文注释、裴注及白话翻译（公版；`https://sanguozhi.5000yan.com/`，从连续原文页抓取 `para-yuanwen` 干净段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：三国志纪传评断法（`sanguozhi-biographical-appraisal`）
- **语料缺口**：每页含干净段与带注释编号段，只取干净段；注号与 `[缺字]` 依底本保留、不用于引文、不臆补；语料不含裴注全文，白话翻译未收
- **版权**：西晋/南朝宋作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；正统论与天命中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；原文页判定与注号处理说明 |
| 2 | [sanguozhi-biographical-appraisal/SKILL.md](./sanguozhi-biographical-appraisal/SKILL.md) | RIA++ 六段；六步：分体→系年→直书→类叙→评曰→注存 |
| 2.5 | [知识卡片](../../knowledge-base/cards/三国志-陈寿裴松之/card-sanguozhi-biographical-appraisal.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/三国志-陈寿裴松之/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：历史判断与史料鉴别](../../knowledge-base/topics/历史判断与史料鉴别.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加三国志可证伪假设一节 |
| 4 | [test-prompts.json](./sanguozhi-biographical-appraisal/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、正统论与天命中性化 |
| — | [source/](./source/) | 1,034 段正文 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/三国志-陈寿裴松之_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → sanguozhi-biographical-appraisal/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/三国志-陈寿裴松之/card-sanguozhi-biographical-appraisal.md
      → _index.md
      → topics/历史判断与史料鉴别.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| sanguozhi-biographical-appraisal/SKILL.md | ✓ |
| sanguozhi-biographical-appraisal/test-prompts.json | ✓ |
| knowledge-base/cards/三国志-陈寿裴松之/ | ✓ |
| knowledge-base/topics/历史判断与史料鉴别.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（1,034 段正文 + 全文 + manifest） | ✓ |
