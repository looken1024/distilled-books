# 《新工具》蒸馏索引

- **作品**：新工具（Novum Organum，培根，1620；清单题名《工具论》）
- **来源**：Project Gutenberg #45988（Devey 编订英译本，公版），2026-12-13 抓取并本地落盘
- **语料**：序言 + 第一卷 130 条 + 第二卷 52 条，约 91,222 词（source grade A）
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：培根归纳法（`bacon-induction-method`）
- **版权**：1620 年原著与英译本均已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；破—立两卷 + 六层归纳框架；中性化边界 |
| 1 | [candidates/](./candidates/) | 框架 12 / 原则 24 / 案例 14 / 反例 14 / 术语 33（共 97 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 93 通过、4 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 种族/征服自然/炼金/宗教 降级理由 |
| 2 | [bacon-induction-method/SKILL.md](./bacon-induction-method/SKILL.md) | RIA++ 六段；六步：清心→定问→集例→三表→渐升→实验 |
| 2.5 | [知识卡片](../../knowledge-base/cards/新工具-培根/card-bacon-induction-method.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/新工具-培根/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加新工具可证伪假设一节 |
| 4 | [test-prompts.json](./bacon-induction-method/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、中性化适配 |
| — | [source/](./source/) | 3 节文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/新工具-培根_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（97 条）
  → VERIFICATION.md（93 通过 / 4 降级）
  → rejected/terms-downgrade.md
  → bacon-induction-method/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/新工具-培根/card-bacon-induction-method.md
      → _index.md
      → topics/理性决策与认知偏误.md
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
| `./bacon-induction-method/SKILL.md` | OK |
| `./bacon-induction-method/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/新工具-培根_全文.txt` | OK |
| `../../knowledge-base/cards/新工具-培根/card-bacon-induction-method.md` | OK |
| `../../knowledge-base/cards/新工具-培根/_index.md` | OK |
| `../../knowledge-base/topics/理性决策与认知偏误.md` | OK |
| `../../knowledge-base/topics/目标执行.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
