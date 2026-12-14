# 《营造法式》蒸馏索引

- **作品**：营造法式（李诫，北宋；提要·札子·序 + 34 卷 + 补遗，110,724 字）
- **来源**：Kanripo KR2m0056（文渊阁四库全书本，公版，经 jsDelivr 取纯文本），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：营造法式标准化法（`yingzao-standardization`）
- **语料缺口**：图样卷（29–34）以图为主，文字极少；图样本身未收
- **版权**：北宋作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；总纲/看详/制度/功限/料例/图样 + 六层框架 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 32（共 92 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、2 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 官式等级/劳役 降级理由 |
| 2 | [yingzao-standardization/SKILL.md](./yingzao-standardization/SKILL.md) | RIA++ 六段；六步：定材等→立模数→定制度→定功限→定料例→图样验收 |
| 2.5 | [知识卡片](../../knowledge-base/cards/营造法式-李诫/card-yingzao-standardization.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/营造法式-李诫/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：战略决策](../../knowledge-base/topics/战略决策.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加营造法式可证伪假设一节 |
| 4 | [test-prompts.json](./yingzao-standardization/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、等级/劳役中性化 |
| — | [source/](./source/) | 36 节文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/营造法式-李诫_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（92 条）
  → VERIFICATION.md（90 通过 / 2 降级）
  → rejected/terms-downgrade.md
  → yingzao-standardization/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/营造法式-李诫/card-yingzao-standardization.md
      → _index.md
      → topics/目标执行.md
      → topics/战略决策.md
      → synthesis/待验证假设.md
```

## 跨链校验

校验时间：2026-12-13。所有相对链接均指向存在的文件；使用项目内实际目录 `knowledge-base/`。

| 链接 | 状态 |
|------|------|
| `./BOOK_OVERVIEW.md` | OK |
| `./candidates/frameworks.md` | OK |
| `./candidates/principles.md` | OK |
| `./candidates/cases.md` | OK |
| `./candidates/counterexamples.md` | OK |
| `./candidates/terms.md` | OK |
| `./VERIFICATION.md` | OK |
| `./rejected/terms-downgrade.md` | OK |
| `./yingzao-standardization/SKILL.md` | OK |
| `./yingzao-standardization/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/营造法式-李诫_全文.txt` | OK |
| `../../knowledge-base/cards/营造法式-李诫/card-yingzao-standardization.md` | OK |
| `../../knowledge-base/cards/营造法式-李诫/_index.md` | OK |
| `../../knowledge-base/topics/目标执行.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
