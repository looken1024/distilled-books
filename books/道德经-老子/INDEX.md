# 《道德经》蒸馏索引

- **作品**：道德经（老子，八十一章，公版全文约 6,594 字，5000言校订本）
- **来源**：本地落盘语料 `source/道德经-老子_全文.txt`、`source/chapters/ch001.txt`–`ch081.txt`、`source/manifest.json`（source grade A），逐字核验未凭记忆补写
- **目标**：单一技能（用户已确认）、仅本地（用户已确认）
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：逆向柔性战略（`reversal-strategy`）
- **中性化**：宗教玄学与操控语境剥离；逆向杠杆只作观察，不主动诱导

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；八十一章七组骨架 + 可蒸馏方法论类型 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 12 / 原则 12 / 案例 12 / 反例 11 / 术语 13（共 60 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：53 通过 / 1 拒绝（第 80 章小国寡民）/ 6 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 6 条术语降级 + 1 条案例拒绝 + 5 条强制剥离留痕 |
| 2 | [reversal-strategy/SKILL.md](./reversal-strategy/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B；六步决策流程 |
| 2.5 | [知识卡片](../../knowledge-base/cards/道德经-老子/card-reversal-strategy.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/道德经-老子/_index.md) | 本书 L1 卡片清单与跨书关系 |
| 4 | [test-prompts.json](./reversal-strategy/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检；仅本地不发布 |
| — | [source/](./source/) | 语料：八十一章分章文本 + 校订全文 + manifest |

## 引用图

```
source/道德经-老子_全文.txt + source/chapters/ch001.txt–ch081.txt（公版全文，逐字锚点来源）
        │
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法 · 七组骨架）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（60 条）
        │
        ▼
VERIFICATION.md（V1 跨域 / V2 预测力 / V3 独特性 → 53 通过 / 1 拒绝 / 6 降级）
        │
        ├──────────────► rejected/terms-downgrade.md（6 术语降级 + R-C01 拒绝 + 强制剥离留痕）
        ▼
reversal-strategy/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        ├──► reversal-strategy/test-prompts.json（阶段 4 压测：5 应调用 / 3 诱饵 / 2 边界）
        └──► knowledge-base/cards/道德经-老子/card-reversal-strategy.md
                    └──► cards/道德经-老子/_index.md
```

## 跨链校验

校验时间：2026-11-29。所有相对链接均指向存在的文件；本次不写入 topics/ 与 synthesis/ 共享文件，故引用图不列其为产物下游。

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
| `./reversal-strategy/SKILL.md` | OK |
| `./reversal-strategy/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/道德经-老子_全文.txt` | OK |
| `../../knowledge-base/cards/道德经-老子/card-reversal-strategy.md` | OK |
| `../../knowledge-base/cards/道德经-老子/_index.md` | OK |
