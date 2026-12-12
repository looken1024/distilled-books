# 《西游记》蒸馏索引

- **作品**：西游记（吴承恩，100 回，公版已校订全文）
- **来源**：`xiyouji.5000yan.com` 公版全文（source grade A），2026-11-29 抓取并本地落盘
- **目标**：单一技能（用户已确认）、仅本地（用户已确认）
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；五阶段骨架 + 9 类方法论 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 9 / 原则 15 / 案例 8 / 反例 18 / 术语 19（共 69 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：65 通过、4 术语降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 4 条术语降级理由 |
| 2 | [xiyouji-quest-execution/SKILL.md](./xiyouji-quest-execution/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B |
| 2.5 | [知识卡片](../../knowledge-base/cards/西游记-吴承恩/card-xiyouji-quest-execution.md) | L1 原子卡片 + 可证伪声明 |
| 4 | [test-prompts.json](./xiyouji-quest-execution/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检（神魔/宗教/暴力适配；仅本地不发布） |
| — | [source/](./source/) | 语料：100 回分回文本 + 全文 + manifest |

## 引用图

```
source/西游记-吴承恩_全文.txt（100 回公版已校订全文）
        │
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（69 条）
        │
        ▼
VERIFICATION.md（V1 跨域 / V2 预测力 / V3 独特性 → 65 通过）
        │
        ├──────────────► rejected/terms-downgrade.md（4 条降级）
        ▼
xiyouji-quest-execution/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        ├──► test-prompts.json（阶段 4 压测）
        └──► knowledge-base/cards/西游记-吴承恩/card-xiyouji-quest-execution.md
                    └──► topics/目标执行.md + synthesis/待验证假设.md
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
| `./xiyouji-quest-execution/SKILL.md` | OK |
| `./xiyouji-quest-execution/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/西游记-吴承恩_全文.txt` | OK |
| `../../knowledge-base/cards/西游记-吴承恩/card-xiyouji-quest-execution.md` | OK |
