# 《孟子》蒸馏索引

- **作品**：孟子（孟子及弟子，7 篇 284 章公版全文，46,368 字）
- **来源**：`mengzi.5000yan.com`（source grade A），2026-12-12 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：孟子心性与担当法（`mencius-moral-agency`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；7 篇骨架 + 六类框架 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 20（含 2 补充）/ 案例 12 / 反例 12 / 术语 24（共 78 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 76 通过、2 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 王道仁政/性善论 + 君臣等级孝制/道德标签 降级理由 |
| 2 | [mencius-moral-agency/SKILL.md](./mencius-moral-agency/SKILL.md) | RIA++ 六段；六步：义利校准→恻隐扩充→反求诸己→集义养气→忧患专注→得道多助 |
| 2.5 | [知识卡片](../../knowledge-base/cards/孟子-孟轲/card-mencius-moral-agency.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/孟子-孟轲/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：沟通谈判](../../knowledge-base/topics/沟通谈判.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加孟子可证伪假设一节 |
| 4 | [test-prompts.json](./mencius-moral-agency/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 7 篇分篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/孟子-孟轲_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（78 条）
  → VERIFICATION.md（76 通过 / 2 降级）
  → rejected/terms-downgrade.md
  → mencius-moral-agency/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/孟子-孟轲/card-mencius-moral-agency.md
      → _index.md
      → topics/目标执行.md
      → topics/沟通谈判.md
      → synthesis/待验证假设.md
```

## 跨链校验

校验时间：2026-12-12。所有相对链接均指向存在的文件；使用项目内实际目录 `knowledge-base/`。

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
| `./mencius-moral-agency/SKILL.md` | OK |
| `./mencius-moral-agency/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/孟子-孟轲_全文.txt` | OK |
| `../../knowledge-base/cards/孟子-孟轲/card-mencius-moral-agency.md` | OK |
| `../../knowledge-base/cards/孟子-孟轲/_index.md` | OK |
| `../../knowledge-base/topics/目标执行.md` | OK |
| `../../knowledge-base/topics/沟通谈判.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
