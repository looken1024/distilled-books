# 《文心雕龙》蒸馏索引

- **作品**：文心雕龙（刘勰，50 篇公版全文，47,726 字）
- **来源**：`wenxindiaolong.5000yan.com`（公版全文，source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：文心写作打磨法（`wenxin-writing-craft`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；50 篇四部分骨架 + 六类框架 |
| 1 | [candidates/](./candidates/) | 框架 12 / 原则 22（含 2 补充）/ 案例 12 / 反例 12 / 术语 24（共 82 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 78 通过、4 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 经典崇拜/谶纬/封禅祥瑞/品第等级 降级理由 |
| 2 | [wenxin-writing-craft/SKILL.md](./wenxin-writing-craft/SKILL.md) | RIA++ 六段；六步：立本定向→虚静蓄养→因情定势→熔裁结构→修辞定采→知音校改 |
| 2.5 | [知识卡片](../../knowledge-base/cards/文心雕龙-刘勰/card-wenxin-writing-craft.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/文心雕龙-刘勰/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：沟通谈判](../../knowledge-base/topics/沟通谈判.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：组织与忠诚](../../knowledge-base/topics/组织与忠诚.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加文心可证伪假设一节 |
| 4 | [test-prompts.json](./wenxin-writing-craft/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 50 篇分篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/文心雕龙_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（82 条）
  → VERIFICATION.md（78 通过 / 4 降级）
  → rejected/terms-downgrade.md
  → wenxin-writing-craft/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/文心雕龙-刘勰/card-wenxin-writing-craft.md
      → _index.md
      → topics/沟通谈判.md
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
| `./wenxin-writing-craft/SKILL.md` | OK |
| `./wenxin-writing-craft/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/文心雕龙_全文.txt` | OK |
| `../../knowledge-base/cards/文心雕龙-刘勰/card-wenxin-writing-craft.md` | OK |
| `../../knowledge-base/cards/文心雕龙-刘勰/_index.md` | OK |
| `../../knowledge-base/topics/沟通谈判.md` | OK |
| `../../knowledge-base/topics/组织与忠诚.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
