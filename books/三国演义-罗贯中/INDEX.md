# 《三国演义》蒸馏索引

- **作品**：三国演义（罗贯中，毛宗岗评改本，120 回）
- **来源**：公版全文（source grade A），2026-11-29 抓取并本地落盘
- **目标**：单一技能（用户已确认）、仅本地（用户已确认）
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；五阶段骨架 + 九类谋略 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 23 / 原则 17 / 案例 13 / 反例 21 / 术语 24 |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：94 通过、4 术语降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 4 条术语降级理由 |
| 2 | [sanguo-strategy-decision/SKILL.md](./sanguo-strategy-decision/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B |
| 2.5 | [知识卡片](../../knowledge-base/cards/三国演义-罗贯中/card-sanguo-strategy-decision.md) | L1 原子卡片 + 可证伪声明 |
| 4 | [test-prompts.json](./sanguo-strategy-decision/test-prompts.json) | 10 条压力测试（应调用/诱饵/边界） |
| 5 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检（主题🟢安全；仅本地不发布） |
| — | [source/](./source/) | 语料：120 回分回文本 + 全文 + manifest |

## 引用图

```
source/三国演义_全文.txt（120 回公版全文）
        │
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（98 条）
        │
        ▼
VERIFICATION.md（V1 跨域 / V2 预测力 / V3 独特性 → 94 通过）
        │
        ├──────────────► rejected/terms-downgrade.md（4 条降级）
        ▼
sanguo-strategy-decision/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        ├──► test-prompts.json（阶段 4 压测）
        └──► knowledge-base/cards/三国演义-罗贯中/card-sanguo-strategy-decision.md
                    └──► topics/战略决策.md + synthesis/待验证假设.md
```

## 跨链校验

校验时间：2026-11-29。所有相对链接均指向存在的文件（见下端校验输出）。

| 链接 | 状态 |
|------|------|
| `./BOOK_OVERVIEW.md` | OK |
| `./VERIFICATION.md` | OK |
| `./candidates/frameworks.md` | OK |
| `./candidates/principles.md` | OK |
| `./candidates/cases.md` | OK |
| `./candidates/counterexamples.md` | OK |
| `./candidates/terms.md` | OK |
| `./rejected/terms-downgrade.md` | OK |
| `./sanguo-strategy-decision/SKILL.md` | OK |
| `./sanguo-strategy-decision/test-prompts.json` | OK |
| `./source/三国演义_全文.txt` | OK |
| `../../knowledge-base/cards/三国演义-罗贯中/card-sanguo-strategy-decision.md` | OK |
