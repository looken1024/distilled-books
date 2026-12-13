# 《管子》蒸馏索引

- **作品**：管子（旧题管仲，现存 73 篇公版全文，148,101 字；原 86 篇中 10 篇亡佚）
- **来源**：`guanzi.5000yan.com`（公版全文，source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：管子经世权衡法（`guanzi-governance-lean`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；四组骨架 + 六类框架 |
| 1 | [candidates/](./candidates/) | 框架 12 / 原则 22（含 2 补充）/ 案例 12 / 反例 12 / 术语 24（共 82 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 78 通过、4 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 尊王称霸/封禅鬼神/严刑等级/市场操纵 降级理由 |
| 2 | [guanzi-governance-lean/SKILL.md](./guanzi-governance-lean/SKILL.md) | RIA++ 六段；六步：富民固本→顺民立维→四民分业→七法立制→轻重调物→树人长久 |
| 2.5 | [知识卡片](../../knowledge-base/cards/管子-管仲/card-guanzi-governance-lean.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/管子-管仲/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：战略决策](../../knowledge-base/topics/战略决策.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：组织与忠诚](../../knowledge-base/topics/组织与忠诚.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加管子可证伪假设一节 |
| 4 | [test-prompts.json](./guanzi-governance-lean/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 73 篇分篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/管子-管仲_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（82 条）
  → VERIFICATION.md（78 通过 / 4 降级）
  → rejected/terms-downgrade.md
  → guanzi-governance-lean/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/管子-管仲/card-guanzi-governance-lean.md
      → _index.md
      → topics/战略决策.md
      → topics/组织与忠诚.md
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
| `./rejected/terms-downgrade.md` | OK |
| `./guanzi-governance-lean/SKILL.md` | OK |
| `./guanzi-governance-lean/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/管子-管仲_全文.txt` | OK |
| `../../knowledge-base/cards/管子-管仲/card-guanzi-governance-lean.md` | OK |
| `../../knowledge-base/cards/管子-管仲/_index.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/topics/组织与忠诚.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
