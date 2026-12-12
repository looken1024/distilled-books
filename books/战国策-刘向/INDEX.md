# 《战国策》蒸馏索引

- **作品**：战国策（刘向校录，33 篇 / 147 节，公版全文约 15.8 万字）
- **来源**：`zhanguoce.5000yan.com` 公版全文（source grade A），本地逐节落盘并核验
- **目标**：单一技能（用户已确认）、仅本地（用户已确认）
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：说服谈判决策（`persuasion-negotiation`）；主题归属「战略决策 / 沟通谈判」
- **中性化**：原典含纵横权谋与战争语境，已严格中性化，只取沟通谈判方法论

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；147 节四段骨架 + 六组可蒸馏方法论主题 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 16 / 原则 15 / 案例 14 / 反例 14 / 术语 18（共 77 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：69 通过、2 拒绝、6 降级（共提交 77） |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 6 条术语降级 + 2 条非术语级拒绝理由 |
| 2 | [persuasion-negotiation/SKILL.md](./persuasion-negotiation/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B；六步沟通谈判流程 |
| 2.5 | [知识卡片](../../knowledge-base/cards/战国策-刘向/card-persuasion-negotiation.md) | L1 原子卡片 + 可证伪声明 |
| 4 | [test-prompts.json](./persuasion-negotiation/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检；仅本地不发布 |
| — | [source/](./source/) | 语料：147 节分节文本 + 公版全文 + manifest |

## 引用图

```
source/战国策-刘向_全文.txt（33 篇 / 147 节公版全文）
        │  source/chapters/ch001.txt … ch147.txt
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（77 条）
        │
        ▼
VERIFICATION.md（V1 语义 / V2 归因 / V3 整合 → 69 通过 / 2 拒绝 / 6 降级）
        │
        ├──────────────► rejected/terms-downgrade.md（6 术语降级 + 2 拒绝留痕）
        ▼
persuasion-negotiation/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        ├──► test-prompts.json（阶段 4 压测：5 应调用 / 3 诱饵 / 2 边界）
        └──► knowledge-base/cards/战国策-刘向/card-persuasion-negotiation.md
                    ├──► cards/战国策-刘向/_index.md（主题归属：战略决策 / 沟通谈判）
                    ├──► topics/战略决策.md（共享文件，本次仅作存在性校验，未写入）
                    └──► synthesis/待验证假设.md（共享文件，本次仅作存在性校验，未写入）
```

## 跨链校验

校验时间：2026-11-29。所有相对链接均指向存在的文件。本次未写入 `topics/` 与 `synthesis/` 共享文件；所列共享文件链接仅作存在性校验。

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
| `./persuasion-negotiation/SKILL.md` | OK |
| `./persuasion-negotiation/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/战国策-刘向_全文.txt` | OK |
| `../../knowledge-base/cards/战国策-刘向/card-persuasion-negotiation.md` | OK |
| `../../knowledge-base/cards/战国策-刘向/_index.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
