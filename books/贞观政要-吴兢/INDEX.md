# 《贞观政要》蒸馏索引

- **作品**：贞观政要（吴兢，唐，40 篇公版全文约 15.8 万字，5000言校订本）
- **来源**：本地语料 `source/贞观政要-吴兢_全文.txt`、`source/chapters/ch001.txt`–`ch040.txt`、`source/manifest.json`（source grade A），逐字可核验
- **目标**：单一技能、仅本地（用户已确认）
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 4 → 5.0
- **主题**：治理反馈与决策纠偏（`governance-feedback`）
- **中性化**：帝王政治与历史人物评价剥离、权术操纵剥离、天命灾祥剥离

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；40 篇八组骨架 + 七条核心命题 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 18 / 原则 18 / 案例 16 / 反例 16 / 术语 16（共 84 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：79 通过、0 拒绝、5 术语降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 5 条术语降级理由（治世标签 / 权力称谓 / 历史人物 / 兴亡灾祥 / 宗室继承） |
| 2 | [governance-feedback/SKILL.md](./governance-feedback/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B；六步纠偏流程 |
| 2.5 | [知识卡片](../../knowledge-base/cards/贞观政要-吴兢/card-governance-feedback.md) | L1 原子卡片 + 可证伪声明；`neutralized=true` |
| 4 | [test-prompts.json](./governance-feedback/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检；仅本地不发布 |
| — | [source/](./source/) | 语料：40 篇分篇文本 + 校订全文 + manifest |

## 引用图

```
source/贞观政要-吴兢_全文.txt（40 篇公版校订全文，约 15.8 万字）
        │
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（84 条）
        │
        ▼
VERIFICATION.md（V1 跨域 / V2 预测力 / V3 独特性 → 79 通过 / 0 拒绝 / 5 降级）
        │
        ├──────────────► rejected/terms-downgrade.md（5 条术语降级）
        ▼
governance-feedback/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        ├──► governance-feedback/test-prompts.json（阶段 4 压测：5 应调用 / 3 诱饵 / 2 边界）
        └──► knowledge-base/cards/贞观政要-吴兢/card-governance-feedback.md
                    ├──► cards/贞观政要-吴兢/_index.md
                    ├──► topics/治理与关系.md（共享主题索引，本任务未改动）
                    └──► synthesis/待验证假设.md（共享假设库，本任务未改动）
```

## 跨链校验

校验时间：2026-12-05。所有相对链接均指向存在的文件（本任务只写产物清单内文件；共享 topics/ 与 synthesis/ 仅作链接引用，未改动）。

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
| `./governance-feedback/SKILL.md` | OK |
| `./governance-feedback/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/贞观政要-吴兢_全文.txt` | OK |
| `../../knowledge-base/cards/贞观政要-吴兢/card-governance-feedback.md` | OK |
| `../../knowledge-base/cards/贞观政要-吴兢/_index.md` | OK |
| `../../knowledge-base/topics/治理与关系.md` | OK（共享文件，本任务未改动） |
| `../../knowledge-base/synthesis/待验证假设.md` | OK（共享文件，本任务未改动） |
