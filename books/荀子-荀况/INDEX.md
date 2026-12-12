# 《荀子》蒸馏索引

- **作品**：荀子（荀况，19 篇公版节选全文，24,970 字；有缺篇）
- **来源**：`xunzi.5000yan.com`（source grade A-），2026-12-12 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：荀子解蔽学习法（`xunzi-clarity-learning`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；19 篇四组骨架 + 八类可蒸馏框架 |
| 1 | [candidates/](./candidates/) | 框架 12 / 原则 16 / 案例 12 / 反例 12 / 术语 24（共 76 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 72 通过、4 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 性恶/天命/隆礼等级/乐论政治化 降级理由 |
| 2 | [xunzi-clarity-learning/SKILL.md](./xunzi-clarity-learning/SKILL.md) | RIA++ 六段；六步：察偏→虚壹而静→博学参省→近人隆礼→积力化性→制天命 |
| 2.5 | [知识卡片](../../knowledge-base/cards/荀子-荀况/card-xunzi-clarity-learning.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/荀子-荀况/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加荀子可证伪假设一节 |
| 4 | [test-prompts.json](./xunzi-clarity-learning/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 19 篇分篇文本 + 全文 + manifest |

## 引用图

```
source/荀子-荀况_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（76 条）
  → VERIFICATION.md（72 通过 / 4 降级）
  → rejected/terms-downgrade.md
  → xunzi-clarity-learning/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/荀子-荀况/card-xunzi-clarity-learning.md
      → _index.md
      → topics/理性决策与认知偏误.md
      → topics/目标执行.md
      → synthesis/待验证假设.md
```

## 跨链校验

校验时间：2026-12-12。所有相对链接均指向存在的文件；使用项目内实际目录 `knowledge-base/`。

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
| `./xunzi-clarity-learning/SKILL.md` | OK |
| `./xunzi-clarity-learning/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/荀子-荀况_全文.txt` | OK |
| `../../knowledge-base/cards/荀子-荀况/card-xunzi-clarity-learning.md` | OK |
| `../../knowledge-base/cards/荀子-荀况/_index.md` | OK |
| `../../knowledge-base/topics/理性决策与认知偏误.md` | OK |
| `../../knowledge-base/topics/目标执行.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
