# 《人物志》蒸馏索引

- **作品**：人物志（刘邵，三卷十二篇，守山阁丛书本公版全文约 1.39 万字）
- **来源**：本地公版全文语料（source grade A），2026-11-29 落盘并逐字核验
- **目标**：单一技能（用户已确认）、仅本地（用户已确认）
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：识人用人评估（`talent-assessment`）
- **中性化声明**：相术、骨相、五行命定、品第语境一律剥离；不输出宿命论、不做人格贬损、不提供操控技巧

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；三卷十二篇骨架 + 可蒸馏框架 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 14 / 原则 15 / 案例 12 / 反例 14 / 术语 14（共 69 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：61 通过、2 拒绝、6 术语降级（另相术命定术语预筛降级） |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 2 条拒绝理由 + 14 项相术/命定/品第术语预筛降级留痕 |
| 2 | [talent-assessment/SKILL.md](./talent-assessment/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B；六步识人评估流程 |
| 2.5 | [知识卡片](../../knowledge-base/cards/人物志-刘邵/card-talent-assessment.md) | L1 原子卡片 + 可证伪声明（confidence 0.82 / neutralized） |
| 4 | [test-prompts.json](./talent-assessment/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检；仅本地不发布 |
| — | [source/人物志-刘邵_全文.txt](./source/人物志-刘邵_全文.txt) | 语料：守山阁丛书本公版全文（约 1.39 万字）+ 分篇文本 + manifest |

## 引用图

```
source/人物志-刘邵_全文.txt（三卷十二篇公版全文 + chapters/ch001–ch003）
        │
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（69 条）
        │
        ▼
VERIFICATION.md（V1 跨域 / V2 预测力 / V3 独特性+合规 → 61 通过）
        │
        ├──────────────► rejected/terms-downgrade.md（2 拒绝 + 14 相术命定品第术语降级）
        ▼
talent-assessment/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        ├──► talent-assessment/test-prompts.json（阶段 4 压测：5 应调用 / 3 诱饵 / 2 边界）
        └──► knowledge-base/cards/人物志-刘邵/card-talent-assessment.md
                    ├──► cards/人物志-刘邵/_index.md
                    ├──► topics/组织与忠诚.md（关联主题，本任务不改写）
                    └──► topics/治理与关系.md（关联主题，本任务不改写）
```

## 跨链校验

校验时间：2026-11-29。所有相对链接均指向存在的文件；语料链接按约定使用 `./source/人物志-刘邵_全文.txt`，卡片链接按约定使用 `../../knowledge-base/cards/人物志-刘邵/card-talent-assessment.md`。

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
| `./talent-assessment/SKILL.md` | OK |
| `./talent-assessment/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/人物志-刘邵_全文.txt` | OK |
| `../../knowledge-base/cards/人物志-刘邵/card-talent-assessment.md` | OK |
| `../../knowledge-base/cards/人物志-刘邵/_index.md` | OK |
| `../../knowledge-base/topics/组织与忠诚.md` | OK |
| `../../knowledge-base/topics/治理与关系.md` | OK |
