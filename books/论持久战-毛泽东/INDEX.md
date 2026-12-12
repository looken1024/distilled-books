# 《论持久战》蒸馏索引

- **作品**：论持久战（毛泽东，1938，21 节，约 5.16 万字）
- **来源**：公开文献源 `weiyinfu.cn`（source grade A），2026-11-29 抓取并本地落盘
- **目标**：单一技能（用户已确认）、仅本地（用户已确认）
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：持久战略决策（`protracted-strategy-decision`）
- **中性化**：政治军事著作；只保留通用战略方法论，剥离政治立场、意识形态与军事行动建议

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；21 节九组骨架 + 7 条中性化核心命题 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 14 / 原则 12 / 案例 16 / 反例 20 / 术语 23（共 85 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：52 通过、3 拒绝（含军事行动）、30 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 30 条降级理由（持久战语境 / 阶段标签 / 决战与动员术语等） |
| 2 | [protracted-strategy-decision/SKILL.md](./protracted-strategy-decision/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B；六步决策流程 |
| 2.5 | [知识卡片](../../knowledge-base/cards/论持久战-毛泽东/card-protracted-strategy-decision.md) | L1 原子卡片 + 可证伪声明 |
| 4 | [test-prompts.json](./protracted-strategy-decision/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2，边界含政治立场与军事行动拒绝） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检；仅本地不发布 |
| — | [source/](./source/) | 语料：21 节分节文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/论持久战-毛泽东_全文.txt（21 节公开文献全文）
        │
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法 · 中性化声明）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（85 条）
        │
        ▼
VERIFICATION.md（V1/V2/V3 → 52 通过、3 拒绝、30 降级）
        │
        ├──────────────► rejected/terms-downgrade.md（30 条降级）
        ▼
protracted-strategy-decision/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        ├──► test-prompts.json（5 应调用 / 3 诱饵 / 2 边界）
        └──► knowledge-base/cards/论持久战-毛泽东/card-protracted-strategy-decision.md
                    ├──► cards/论持久战-毛泽东/_index.md
                    ├──► topics/战略决策.md（追加本书卡片）
                    └──► synthesis/待验证假设.md（追加本书假设）
```

## 跨链校验

校验时间：2026-11-29。所有相对链接均指向存在的文件。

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
| `./protracted-strategy-decision/SKILL.md` | OK |
| `./protracted-strategy-decision/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/论持久战-毛泽东_全文.txt` | OK |
| `./source/manifest.json` | OK |
| `./source/extract_protracted.py` | OK |
| `../../knowledge-base/cards/论持久战-毛泽东/card-protracted-strategy-decision.md` | OK |
| `../../knowledge-base/cards/论持久战-毛泽东/_index.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
