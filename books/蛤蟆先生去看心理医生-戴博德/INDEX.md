# 《蛤蟆先生去看心理医生》蒸馏索引

- **作品**：蛤蟆先生去看心理医生（Counselling for Toads，Robert de Board，1997）
- **来源**：公开读书笔记 / 书评 / TA 公开理论（**B 级中保真度**，未取得全本）
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0（B 级）
- **主题**：蛤蟆先生 TA 沟通分析（`toad-ta-dialogue`）
- **来源限制**：R 段为「要点锚点（大意 + 出处）」，非逐字原文；对话细节与页码标 needs_review
- **安全边界**：不替代专业心理治疗；涉自伤/自杀/重度抑郁请立即就医

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | B 级：一句话主旨、11 次面谈骨架、12 条要点、安全边界 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 16 / 案例 10 / 反例 10 / 术语 18（共 64 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 62 通过、2 needs_review |
| 1.5 | [rejected/needs-review.md](./rejected/needs-review.md) | 刻度、对话细节与临床边界留痕 |
| 2 | [toad-ta-dialogue/SKILL.md](./toad-ta-dialogue/SKILL.md) | RIA++ 六段；六步：辨状态→看沟通→查安抚→定坐标→识脚本→促自主 |
| 2.5 | [知识卡片](../../knowledge-base/cards/蛤蟆先生去看心理医生-戴博德/card-toad-ta-dialogue.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/蛤蟆先生去看心理医生-戴博德/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：治理与关系](../../knowledge-base/topics/治理与关系.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：沟通谈判](../../knowledge-base/topics/沟通谈判.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加蛤蟆先生可证伪假设一节 |
| 4 | [test-prompts.json](./toad-ta-dialogue/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；B 级、安全边界 |
| — | [source/](./source/) | 来源清单 manifest.json（无全本） |

## 引用图

```
source/manifest.json（B 级来源）
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（64 条）
  → VERIFICATION.md（62 通过 / 2 needs_review）
  → rejected/needs-review.md
  → toad-ta-dialogue/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/蛤蟆先生去看心理医生-戴博德/card-toad-ta-dialogue.md
      → _index.md
      → topics/治理与关系.md
      → topics/沟通谈判.md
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
| `./rejected/needs-review.md` | OK |
| `./toad-ta-dialogue/SKILL.md` | OK |
| `./toad-ta-dialogue/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/manifest.json` | OK |
| `../../knowledge-base/cards/蛤蟆先生去看心理医生-戴博德/card-toad-ta-dialogue.md` | OK |
| `../../knowledge-base/cards/蛤蟆先生去看心理医生-戴博德/_index.md` | OK |
| `../../knowledge-base/topics/治理与关系.md` | OK |
| `../../knowledge-base/topics/沟通谈判.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
