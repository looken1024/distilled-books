# 《逆向创新》蒸馏索引

- **作品**：逆向创新（Reverse Innovation: Create Far From Home, Win Everywhere，Govindarajan & Trimble，HBR Press 2012）
- **来源**：作者公开文章 / HBS 研究摘要 / Wharton 访谈 / Tuck 文章 / 书评 / 章节预览 / 中文摘要（**B 级中保真度**，未取得全本）
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0（B 级）
- **主题**：逆向创新法（`reverse-innovation-method`）
- **来源限制**：R 段为「要点锚点（大意 + 出处）」，非逐字原文；精确数据与案例细节标 needs_review

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | B 级：一句话主旨、四段骨架、12 条要点 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 16 / 案例 10 / 反例 10 / 术语 18（共 64 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 59 通过、5 reference/needs_review |
| 1.5 | [rejected/needs-review.md](./rejected/needs-review.md) | 数据与细节缺口留痕 |
| 2 | [reverse-innovation-method/SKILL.md](./reverse-innovation-method/SKILL.md) | RIA++ 六段；六步：判流向→找差距→定曲线→建团队→破逻辑→回流 |
| 2.5 | [知识卡片](../../knowledge-base/cards/逆向创新-戈文达拉扬/card-reverse-innovation-method.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/逆向创新-戈文达拉扬/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：战略决策](../../knowledge-base/topics/战略决策.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加逆向创新可证伪假设一节 |
| 4 | [test-prompts.json](./reverse-innovation-method/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；B 级、中性化适配 |
| — | [source/](./source/) | 来源清单 manifest.json（无全本） |

## 引用图

```
source/manifest.json（B 级来源）
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（64 条）
  → VERIFICATION.md（59 通过 / 5 reference-needs_review）
  → rejected/needs-review.md
  → reverse-innovation-method/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/逆向创新-戈文达拉扬/card-reverse-innovation-method.md
      → _index.md
      → topics/战略决策.md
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
| `./rejected/needs-review.md` | OK |
| `./reverse-innovation-method/SKILL.md` | OK |
| `./reverse-innovation-method/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/manifest.json` | OK |
| `../../knowledge-base/cards/逆向创新-戈文达拉扬/card-reverse-innovation-method.md` | OK |
| `../../knowledge-base/cards/逆向创新-戈文达拉扬/_index.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/topics/目标执行.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
