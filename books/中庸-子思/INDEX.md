# 《中庸》蒸馏索引

- **作品**：中庸（旧题子思，33 章公版全文，4,885 字）
- **来源**：`zhongyong.5000yan.com`（source grade A），2026-12-12 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：中庸时中与学习法（`zhongyong-balanced-mastery`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；33 章五组骨架 + 六类框架 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 20（含 2 补充）/ 案例 12 / 反例 12 / 术语 24（共 78 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 75 通过、3 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 性道教/前知鬼神/王天下三重 + 人格标签/消极避世/复古礼 降级理由 |
| 2 | [zhongyong-balanced-mastery/SKILL.md](./zhongyong-balanced-mastery/SKILL.md) | RIA++ 六段；六步：慎独致中和→执两用中→忠恕素位→豫则立→五之学习→至诚无息 |
| 2.5 | [知识卡片](../../knowledge-base/cards/中庸-子思/card-zhongyong-balanced-mastery.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/中庸-子思/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加中庸可证伪假设一节 |
| 4 | [test-prompts.json](./zhongyong-balanced-mastery/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 33 章分章文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/中庸-子思_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（78 条）
  → VERIFICATION.md（75 通过 / 3 降级）
  → rejected/terms-downgrade.md
  → zhongyong-balanced-mastery/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/中庸-子思/card-zhongyong-balanced-mastery.md
      → _index.md
      → topics/目标执行.md
      → topics/理性决策与认知偏误.md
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
| `./zhongyong-balanced-mastery/SKILL.md` | OK |
| `./zhongyong-balanced-mastery/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/中庸-子思_全文.txt` | OK |
| `../../knowledge-base/cards/中庸-子思/card-zhongyong-balanced-mastery.md` | OK |
| `../../knowledge-base/cards/中庸-子思/_index.md` | OK |
| `../../knowledge-base/topics/目标执行.md` | OK |
| `../../knowledge-base/topics/理性决策与认知偏误.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
