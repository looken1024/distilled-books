# 《论衡》蒸馏索引

- **作品**：论衡（王充，85 篇公版全文，258,121 字）
- **来源**：`lunheng.5000yan.com`（source grade A），2026-12-12 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：论衡效验辨伪法（`lunheng-empirical-verification`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；85 篇六组骨架 + 六类框架 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 20（含 2 补充）/ 案例 12 / 反例 12 / 术语 24（共 78 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 72 通过、6 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 命禄骨相/鬼神卜筮/问孔刺孟人格化/天人感应 降级理由 |
| 2 | [lunheng-empirical-verification/SKILL.md](./lunheng-empirical-verification/SKILL.md) | RIA++ 六段；六步：疾虚妄→引效验→以物类推→问难权威→辨流言→察实定论 |
| 2.5 | [知识卡片](../../knowledge-base/cards/论衡-王充/card-lunheng-empirical-verification.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/论衡-王充/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：战略决策](../../knowledge-base/topics/战略决策.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加论衡可证伪假设一节 |
| 4 | [test-prompts.json](./lunheng-empirical-verification/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 85 篇分篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/论衡-王充_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（78 条）
  → VERIFICATION.md（72 通过 / 6 降级）
  → rejected/terms-downgrade.md
  → lunheng-empirical-verification/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/论衡-王充/card-lunheng-empirical-verification.md
      → _index.md
      → topics/理性决策与认知偏误.md
      → topics/战略决策.md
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
| `./lunheng-empirical-verification/SKILL.md` | OK |
| `./lunheng-empirical-verification/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/论衡-王充_全文.txt` | OK |
| `../../knowledge-base/cards/论衡-王充/card-lunheng-empirical-verification.md` | OK |
| `../../knowledge-base/cards/论衡-王充/_index.md` | OK |
| `../../knowledge-base/topics/理性决策与认知偏误.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
