# 《穷查理宝典》蒸馏索引

- **作品**：穷查理宝典（Poor Charlie's Almanack）方法论内核
- **作者**：Charles T. Munger（查理·芒格）
- **来源**：芒格两篇公开演讲全文（fs.blog 经 Peter Kaufman 与 Munger 书面授权）：
  - 《人类误判心理学》(The Psychology of Human Misjudgment, 2005 修订)
  - 《论基本的、普世的智慧》(A Lesson on Elementary, Worldly Wisdom, USC 1994)
- **source grade**：A-（公开发表、经授权的演讲全文；非盗版、非二手转述）
- **目标**：单一技能（沿用 repo 既有配置）、纯方法论
- **流水线**：仓颉蒸馏 阶段 0 → 1 → 1.5 → 2 → 4 → 5.0
- **主题**：芒格理性决策（`munger-rational-decision`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；六大骨架 + 10 条原书关键任务 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 16 / 原则 20 / 案例 17 / 反例 14 / 术语 24（共 91 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：可执行单元 35 条；reference/needs_review 若干 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 2 条术语降级（费留 / bonkers） |
| 2 | [munger-rational-decision/SKILL.md](./munger-rational-decision/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B；六步决策流程 |
| 4 | [test-prompts.json](./munger-rational-decision/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检 |
| — | [source/](./source/) | 语料：两篇演讲全文 + manifest |

## 引用图

```
source/01-psychology-of-human-misjudgment.md + source/02-elementary-worldly-wisdom.md
        │
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（91 条）
        │
        ▼
VERIFICATION.md（V1 来源 / V2 可执行 / V3 增益 → 可执行单元 35 条）
        │
        ├──────────────► rejected/terms-downgrade.md（2 条术语降级）
        ▼
munger-rational-decision/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        └──► munger-rational-decision/test-prompts.json（阶段 4 压测：5 应调用 / 3 诱饵 / 2 边界）
```

## 跨链校验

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
| `./munger-rational-decision/SKILL.md` | OK |
| `./munger-rational-decision/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/manifest.json` | OK |
| `./source/01-psychology-of-human-misjudgment.md` | OK |
| `./source/02-elementary-worldly-wisdom.md` | OK |
