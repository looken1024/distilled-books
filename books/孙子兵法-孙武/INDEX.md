# 《孙子兵法》蒸馏索引

- **作品**：孙子兵法（孙武，十三篇，公版校订全文）
- **来源**：`sunzi.5000yan.com` 校订公版（source grade A），2026-11-29 抓取并本地落盘
- **目标**：单一技能（用户已确认）、仅本地（用户已确认）
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：孙子战略决策（`sunzi-strategy-decision`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；十三篇四组骨架 + 九类可蒸馏框架 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 21 / 原则 17 / 案例 18 / 反例 30 / 术语 37（共 123 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：119 通过、4 术语降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 4 条术语降级理由（诡道 / 五间 / 反间 / 死地） |
| 2 | [sunzi-strategy-decision/SKILL.md](./sunzi-strategy-decision/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B；六步决策流程 |
| 2.5 | [知识卡片](../../knowledge-base/cards/孙子兵法-孙武/card-sunzi-strategy-decision.md) | L1 原子卡片 + 可证伪声明 |
| 4 | [test-prompts.json](./sunzi-strategy-decision/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检；仅本地不发布 |
| — | [source/](./source/) | 语料：十三篇分篇文本 + 校订全文 + manifest |

## 引用图

```
source/孙子兵法-孙武_全文.txt（十三篇公版校订全文）
        │
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（123 条）
        │
        ▼
VERIFICATION.md（V1 跨域 / V2 预测力 / V3 独特性 → 119 通过）
        │
        ├──────────────► rejected/terms-downgrade.md（4 条术语降级）
        ▼
sunzi-strategy-decision/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        ├──► test-prompts.json（阶段 4 压测：5 应调用 / 3 诱饵 / 2 边界）
        └──► knowledge-base/cards/孙子兵法-孙武/card-sunzi-strategy-decision.md
                    ├──► cards/孙子兵法-孙武/_index.md
                    ├──► topics/战略决策.md（追加本书卡片）
                    └──► synthesis/待验证假设.md（追加本书假设）
```

## 跨链校验

校验时间：2026-11-29。所有相对链接均指向存在的文件（见下端校验输出）。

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
| `./sunzi-strategy-decision/SKILL.md` | OK |
| `./sunzi-strategy-decision/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/孙子兵法-孙武_全文.txt` | OK |
| `../../knowledge-base/cards/孙子兵法-孙武/card-sunzi-strategy-decision.md` | OK |
| `../../knowledge-base/cards/孙子兵法-孙武/_index.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
