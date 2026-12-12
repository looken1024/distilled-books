# 《水浒传》蒸馏索引

- **作品**：水浒传（施耐庵题署，袁无涯本 120 回系统，公版全文，930,816 字）
- **来源**：公版全文（source grade A），2026-11-29 抓取并本地落盘
- **目标**：单一技能 `shuihu-organization-loyalty`（用户已确认）、仅本地
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题分类**：🟡 一般（含暴力/犯罪/性别描写，须中性化适配；见 `PUBLISH_REPORT.md`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；五阶段骨架 + 九类方法论 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 28 / 原则 15 / 案例 9 / 反例 16 / 术语 18（共 86） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：82 通过、4 术语降级；含回目校正 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 4 条术语降级理由 |
| 2 | [shuihu-organization-loyalty/SKILL.md](./shuihu-organization-loyalty/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B |
| 2.5 | [知识卡片](../../knowledge-base/cards/水浒传-施耐庵/card-shuihu-organization-loyalty.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/水浒传-施耐庵/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：组织与忠诚](../../knowledge-base/topics/组织与忠诚.md) | 主题共识与跨书比对 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加水浒可证伪假设一节 |
| 4 | [test-prompts.json](./shuihu-organization-loyalty/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检（主题🟡一般；暴力中性化；仅本地不发布） |
| — | [source/](./source/) | 语料：120 回分回文本 + 全文 + manifest |

## 引用图

```
source/水浒传-施耐庵_全文.txt（120 回公版全文）
        │
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（86 条）
        │
        ▼
VERIFICATION.md（V1 跨域 / V2 预测力 / V3 独特性 → 82 通过 + 回目校正）
        │
        ├──────────────► rejected/terms-downgrade.md（4 条降级）
        ▼
shuihu-organization-loyalty/SKILL.md（RIA++：R/I/A1/A2/E/B，🟡中性化）
        │
        ├──► shuihu-organization-loyalty/test-prompts.json（阶段 4 压测）
        └──► knowledge-base/cards/水浒传-施耐庵/card-shuihu-organization-loyalty.md
                    ├──► cards/水浒传-施耐庵/_index.md
                    ├──► topics/组织与忠诚.md
                    └──► synthesis/待验证假设.md（追加一节）
PUBLISH_REPORT.md（阶段 5.0 内容预检）
```

## 跨链校验

校验时间：2026-11-29。下表所有相对链接均指向存在的文件（校验命令：`test -e` 逐条通过）。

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
| `./shuihu-organization-loyalty/SKILL.md` | OK |
| `./shuihu-organization-loyalty/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/水浒传-施耐庵_全文.txt` | OK |
| `../../knowledge-base/cards/水浒传-施耐庵/card-shuihu-organization-loyalty.md` | OK |
| `../../knowledge-base/cards/水浒传-施耐庵/_index.md` | OK |
| `../../knowledge-base/topics/组织与忠诚.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
