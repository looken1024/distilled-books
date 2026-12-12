# 《红楼梦》蒸馏索引

- **作品**：红楼梦（曹雪芹，前 80 回；后 40 回续书作者归属存争议；120 回程高本）
- **来源**：`5000yan.com` 标注「已校订」公版全文（source grade A），2026-11-29 抓取并本地落盘，874,949 字
- **目标**：单一技能（用户已确认）、仅本地（用户已确认）
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **版本边界**：引用以 120 回程高本为准；第 5 回判词为预言、第 120 回「兰桂齐芳」为续书收束，二者不混用

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；五阶段骨架 + 八类方法论类型 + 6 条核心命题 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 19 / 原则 30 / 案例 9 / 反例 23 / 术语 17（共 98） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：95 通过、3 术语降级、回目校正 0 处 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 3 条术语降级理由（缘分 / 大观园 / 判词） |
| 2 | [hongloumeng-governance-relations/SKILL.md](./hongloumeng-governance-relations/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B |
| 2.5 | [知识卡片](../../knowledge-base/cards/红楼梦-曹雪芹/card-hongloumeng-governance-relations.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/红楼梦-曹雪芹/_index.md) | 书 slug 下的 L1 清单与 L3 跨书待综合项 |
| 2.5 | [主题：治理与关系](../../knowledge-base/topics/治理与关系.md) | 主题挂接 + 主题内共识 + 待跨书比对 |
| 2.5 | [跨书待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加红楼梦假设，保留三国/西游/水浒原节 |
| 4 | [test-prompts.json](./hongloumeng-governance-relations/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检（主题🟡一般；版本与情感内容适配；仅本地不发布） |
| — | [source/](./source/) | 语料：120 回分回文本 + 全文 + manifest |

## 引用图

```
source/红楼梦-曹雪芹_全文.txt（120 回程高本公版全文）
        │
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（98 条：19+30+9+23+17）
        │
        ▼
VERIFICATION.md（V1 跨域 / V2 预测力 / V3 独特性 → 95 通过，回目校正 0 处）
        │
        ├──────────────► rejected/terms-downgrade.md（3 条术语降级）
        ▼
hongloumeng-governance-relations/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        ├──► test-prompts.json（阶段 4 压测：5/3/2）
        └──► knowledge-base/cards/红楼梦-曹雪芹/card-hongloumeng-governance-relations.md
                ├──► cards/红楼梦-曹雪芹/_index.md
                ├──► topics/治理与关系.md
                └──► synthesis/待验证假设.md（与三国/西游/水浒并列）
```

## 跨链校验

校验时间：2026-11-29。所有相对链接均指向存在的文件（见下表，逐条已验证）。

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
| `./hongloumeng-governance-relations/SKILL.md` | OK |
| `./hongloumeng-governance-relations/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/红楼梦-曹雪芹_全文.txt` | OK |
| `./source/` | OK |
| `../../knowledge-base/cards/红楼梦-曹雪芹/card-hongloumeng-governance-relations.md` | OK |
| `../../knowledge-base/cards/红楼梦-曹雪芹/_index.md` | OK |
| `../../knowledge-base/topics/治理与关系.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
