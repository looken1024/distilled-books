# 《摄影小史》蒸馏索引

- **作品**：摄影小史（Little History of Photography，本雅明，1931；清单题名《论摄影》）
- **来源**：Monoskop 公开 PDF（Jephcott & Shorter 英译本，source grade A−），2026-12-13 抓取并本地落盘
- **语料**：约 8,525 词 / 52,710 字符（PDF 提取，含页码、图注与断字，引文按去空白子串核验）
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：本雅明灵韵摄影读法（`benjamin-aura-photography`）
- **版权**：本雅明 1940 年去世，德文原著已公版；所用英译本为公开学术译本，仅本地学习

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；七段推进 + 六层框架；中性化边界 |
| 1 | [candidates/](./candidates/) | 框架 12 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 92 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 88 通过、4 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 膜拜/展示、政治、技术、大众 降级理由 |
| 2 | [benjamin-aura-photography/SKILL.md](./benjamin-aura-photography/SKILL.md) | RIA++ 六段；六步：辨灵韵→看复制→挖视觉无意识→定位价值→读题注→判位置 |
| 2.5 | [知识卡片](../../knowledge-base/cards/摄影小史-本雅明/card-benjamin-aura-photography.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/摄影小史-本雅明/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：沟通谈判](../../knowledge-base/topics/沟通谈判.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加摄影小史可证伪假设一节 |
| 4 | [test-prompts.json](./benjamin-aura-photography/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版原著、中性化适配 |
| — | [source/](./source/) | 全文 + manifest + 提取脚本 |

## 引用图

```
source/摄影小史-本雅明_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（92 条）
  → VERIFICATION.md（88 通过 / 4 降级）
  → rejected/terms-downgrade.md
  → benjamin-aura-photography/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/摄影小史-本雅明/card-benjamin-aura-photography.md
      → _index.md
      → topics/沟通谈判.md
      → topics/理性决策与认知偏误.md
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
| `./benjamin-aura-photography/SKILL.md` | OK |
| `./benjamin-aura-photography/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/摄影小史-本雅明_全文.txt` | OK |
| `../../knowledge-base/cards/摄影小史-本雅明/card-benjamin-aura-photography.md` | OK |
| `../../knowledge-base/cards/摄影小史-本雅明/_index.md` | OK |
| `../../knowledge-base/topics/沟通谈判.md` | OK |
| `../../knowledge-base/topics/理性决策与认知偏误.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
