# 《淮南子》蒸馏索引

- **作品**：淮南子（刘安及门客，21 卷 245 章公版全文，57,574 字）
- **来源**：`huainanzi.5000yan.com`（source grade A），2026-12-12 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：淮南子因势治理法（`huainanzi-adaptive-governance`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；21 卷五组骨架 + 六类框架 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 20（含 2 补充）/ 案例 12 / 反例 12 / 术语 24（共 78 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 74 通过、4 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 君臣人主/兵略/天文宇宙论/神仙方术 + 刑名权术 降级理由 |
| 2 | [huainanzi-adaptive-governance/SKILL.md](./huainanzi-adaptive-governance/SKILL.md) | RIA++ 六段；六步：守根清静→无为因物→省事节欲→积柔守弱→祸福相生→权变应时 |
| 2.5 | [知识卡片](../../knowledge-base/cards/淮南子-刘安/card-huainanzi-adaptive-governance.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/淮南子-刘安/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：治理与关系](../../knowledge-base/topics/治理与关系.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：战略决策](../../knowledge-base/topics/战略决策.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加淮南子可证伪假设一节 |
| 4 | [test-prompts.json](./huainanzi-adaptive-governance/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 21 卷分卷文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/淮南子-刘安_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（78 条）
  → VERIFICATION.md（74 通过 / 4 降级）
  → rejected/terms-downgrade.md
  → huainanzi-adaptive-governance/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/淮南子-刘安/card-huainanzi-adaptive-governance.md
      → _index.md
      → topics/治理与关系.md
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
| `./huainanzi-adaptive-governance/SKILL.md` | OK |
| `./huainanzi-adaptive-governance/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/淮南子-刘安_全文.txt` | OK |
| `../../knowledge-base/cards/淮南子-刘安/card-huainanzi-adaptive-governance.md` | OK |
| `../../knowledge-base/cards/淮南子-刘安/_index.md` | OK |
| `../../knowledge-base/topics/治理与关系.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
