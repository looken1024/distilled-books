# 《礼记》蒸馏索引

- **作品**：礼记（旧题戴圣编，34 篇公版已校订全文，62,236 字；《大学》《中庸》已单独蒸馏）
- **来源**：`liji.5000yan.com`（5000言已校订公版全文，source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：礼记秩序与教化法（`liji-order-cultivation`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；34 篇四组骨架 + 六类框架；大学/中庸不重复提取 |
| 1 | [candidates/](./candidates/) | 框架 12 / 原则 22（含 2 补充）/ 案例 12 / 反例 12 / 术语 24（共 82 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 78 通过、4 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 等级/鬼神/刑政/大同政治 降级理由 |
| 2 | [liji-order-cultivation/SKILL.md](./liji-order-cultivation/SKILL.md) | RIA++ 六段；六步：敬以立礼→礼以定分→学以化俗→乐以和情→祭以慎终→坊表防欲 |
| 2.5 | [知识卡片](../../knowledge-base/cards/礼记-戴圣/card-liji-order-cultivation.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/礼记-戴圣/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：组织与忠诚](../../knowledge-base/topics/组织与忠诚.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加礼记可证伪假设一节 |
| 4 | [test-prompts.json](./liji-order-cultivation/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 34 篇分篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/礼记-戴圣_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（82 条）
  → VERIFICATION.md（78 通过 / 4 降级）
  → rejected/terms-downgrade.md
  → liji-order-cultivation/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/礼记-戴圣/card-liji-order-cultivation.md
      → _index.md
      → topics/组织与忠诚.md
      → topics/目标执行.md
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
| `./liji-order-cultivation/SKILL.md` | OK |
| `./liji-order-cultivation/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/礼记-戴圣_全文.txt` | OK |
| `../../knowledge-base/cards/礼记-戴圣/card-liji-order-cultivation.md` | OK |
| `../../knowledge-base/cards/礼记-戴圣/_index.md` | OK |
| `../../knowledge-base/topics/组织与忠诚.md` | OK |
| `../../knowledge-base/topics/目标执行.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
