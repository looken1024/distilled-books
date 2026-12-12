# 《韩非子》蒸馏索引

- **作品**：韩非子（韩非，55 篇公版全文约 13.1 万字，hanfeizi.5000yan.com）
- **来源**：公版全文（source grade A），2026-11-29 抓取并本地落盘
- **目标**：单一技能（用户已确认）、仅本地（用户已确认）
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：制度权力设计（`institution-power-design`）
- **中性化**：法家权术与惩罚操作已剥离；不输出政治立场，不提供操控、惩罚或违法操作

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | 整书理解；55 篇骨架与可蒸馏框架；核心方法论命题 7 条 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 16 / 原则 16 / 案例 18 / 反例 16 / 术语 20（共 86 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：86 提交 / 76 通过 / 2 拒绝 / 8 术语降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 8 条术语降级理由（术 / 势 / 刑名 / 二柄 / 七术 / 六微 / 亡征 / 人主） |
| 2 | [institution-power-design/SKILL.md](./institution-power-design/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B；立规—核验—授权—激励—预警—纠偏迭代六步流程 |
| 2.5 | [知识卡片](../../knowledge-base/cards/韩非子-韩非/card-institution-power-design.md) | L1 原子卡片 + 可证伪声明；`neutralized=true` |
| 4 | [test-prompts.json](./institution-power-design/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检；仅本地不发布 |
| — | [source/](./source/) | 语料：55 篇分篇文本 + 校订全文 + manifest |

## 引用图

```
source/韩非子-韩非_全文.txt（55 篇公版全文，约 13.1 万字）
         │
         ▼
BOOK_OVERVIEW.md（阶段 0 · 整书理解）
         │
         ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（86 条）
         │
         ▼
VERIFICATION.md（V1 跨域 / V2 预测力 / V3 独特性 → 76 通过 / 2 拒绝 / 8 降级）
         │
         ├──────────────► rejected/terms-downgrade.md（8 条术语降级 · 中性化映射）
         ▼
institution-power-design/SKILL.md（RIA++：R/I/A1/A2/E/B）
         │
         ├──► institution-power-design/test-prompts.json（阶段 4 压测：5 应调用 / 3 诱饵 / 2 边界）
         └──► knowledge-base/cards/韩非子-韩非/card-institution-power-design.md
                     ├──► cards/韩非子-韩非/_index.md
                     ├──► topics/治理与关系.md（追加本书卡片）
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
| `./institution-power-design/SKILL.md` | OK |
| `./institution-power-design/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/韩非子-韩非_全文.txt` | OK |
| `../../knowledge-base/cards/韩非子-韩非/card-institution-power-design.md` | OK |
| `../../knowledge-base/cards/韩非子-韩非/_index.md` | OK |
| `../../knowledge-base/topics/治理与关系.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
