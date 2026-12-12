# 《墨子》蒸馏索引

- **作品**：墨子（墨翟，46 篇公版全文）
- **来源**：`mozi.5000yan.com` 公版全文（source grade A），2026-12-12 抓取并本地落盘
- **目标**：单一技能（沿用本仓库配置）、仅本地、纳入 `distilled-books` 仓库
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：墨子论证检验法（`mozi-argument-verification`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；四十六篇四组骨架 + 十类可蒸馏框架 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 14 / 原则 18 / 案例 15 / 反例 15 / 术语 26（共 88 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：84 通过、4 术语降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 4 条术语 + 守城组降级理由（天志 / 明鬼 / 尚同 / 非儒 / 守城） |
| 2 | [mozi-argument-verification/SKILL.md](./mozi-argument-verification/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B；六步论证检验流程 |
| 2.5 | [知识卡片](../../knowledge-base/cards/墨子-墨翟/card-mozi-argument-verification.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/墨子-墨翟/_index.md) | 书级 L1 卡片清单 + 跨书待综合项 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：沟通谈判](../../knowledge-base/topics/沟通谈判.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加墨子可证伪假设一节 |
| 4 | [test-prompts.json](./mozi-argument-verification/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 语料：46 篇分篇文本 + 全文 + manifest |

## 引用图

```
source/墨子-墨翟_全文.txt（46 篇公版全文）
        │
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（88 条）
        │
        ▼
VERIFICATION.md（V1 跨域 / V2 预测力 / V3 独特性 → 84 通过）
        │
        ├──────────────► rejected/terms-downgrade.md（4 条术语 + 守城组降级）
        ▼
mozi-argument-verification/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        ├──► test-prompts.json（阶段 4 压测：5 应调用 / 3 诱饵 / 2 边界）
        └──► knowledge-base/cards/墨子-墨翟/card-mozi-argument-verification.md
                    ├──► cards/墨子-墨翟/_index.md
                    ├──► topics/理性决策与认知偏误.md（追加本书卡片）
                    ├──► topics/沟通谈判.md（追加本书卡片）
                    └──► synthesis/待验证假设.md（追加本书假设）
```

## 跨链校验

校验时间：2026-12-12。所有相对链接均指向存在的文件。本 INDEX 使用项目内实际目录 `knowledge-base/`。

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
| `./mozi-argument-verification/SKILL.md` | OK |
| `./mozi-argument-verification/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/墨子-墨翟_全文.txt` | OK |
| `../../knowledge-base/cards/墨子-墨翟/card-mozi-argument-verification.md` | OK |
| `../../knowledge-base/cards/墨子-墨翟/_index.md` | OK |
| `../../knowledge-base/topics/理性决策与认知偏误.md` | OK |
| `../../knowledge-base/topics/沟通谈判.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
