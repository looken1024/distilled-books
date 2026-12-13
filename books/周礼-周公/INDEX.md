# 《周礼》蒸馏索引

- **作品**：周礼（旧题周公，6 官 368 篇公版全文，83,835 字）
- **来源**：`zhouli.5000yan.com`（source grade A），2026-12-12 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：周礼制度设计法（`zhouli-institutional-design`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；6 官骨架 + 六类框架 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 20（含 2 补充）/ 案例 12 / 反例 12 / 术语 24（共 78 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 74 通过、4 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 王权等级/宗法祭祀/刑罚军制/天人感应 降级理由 |
| 2 | [zhouli-institutional-design/SKILL.md](./zhouli-institutional-design/SKILL.md) | RIA++ 六段；六步：定位分职→六典分域→八法治官→九式节财→创物四合→匠人营国 |
| 2.5 | [知识卡片](../../knowledge-base/cards/周礼-周公/card-zhouli-institutional-design.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/周礼-周公/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：组织与忠诚](../../knowledge-base/topics/组织与忠诚.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：战略决策](../../knowledge-base/topics/战略决策.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加周礼可证伪假设一节 |
| 4 | [test-prompts.json](./zhouli-institutional-design/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 6 官分卷文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/周礼-周公_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（78 条）
  → VERIFICATION.md（74 通过 / 4 降级）
  → rejected/terms-downgrade.md
  → zhouli-institutional-design/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/周礼-周公/card-zhouli-institutional-design.md
      → _index.md
      → topics/组织与忠诚.md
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
| `./zhouli-institutional-design/SKILL.md` | OK |
| `./zhouli-institutional-design/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/周礼-周公_全文.txt` | OK |
| `../../knowledge-base/cards/周礼-周公/card-zhouli-institutional-design.md` | OK |
| `../../knowledge-base/cards/周礼-周公/_index.md` | OK |
| `../../knowledge-base/topics/组织与忠诚.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
