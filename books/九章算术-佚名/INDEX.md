# 《九章算术》蒸馏索引

- **作品**：九章算术（不详作者，东汉初；刘徽注；提要 + 刘徽序 + 九卷，30,478 字）
- **来源**：殆知阁「九章算经点校」公版页（source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：九章算术问题求解法（`jiuzhang-algorithm-method`）
- **语料缺口**：以正文与主要术文为主，刘徽注为节录；个别生僻字以「●」代替
- **版权**：汉代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；九章 + 六层框架；历史背景中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；历史背景说明 |
| 2 | [jiuzhang-algorithm-method/SKILL.md](./jiuzhang-algorithm-method/SKILL.md) | RIA++ 六段；六步：审题→建模→选术→运算→验算→通用化 |
| 2.5 | [知识卡片](../../knowledge-base/cards/九章算术-佚名/card-jiuzhang-algorithm-method.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/九章算术-佚名/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加九章算术可证伪假设一节 |
| 4 | [test-prompts.json](./jiuzhang-algorithm-method/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、历史背景中性化 |
| — | [source/](./source/) | 10 节文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/九章算术-佚名_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → jiuzhang-algorithm-method/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/九章算术-佚名/card-jiuzhang-algorithm-method.md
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
| `./jiuzhang-algorithm-method/SKILL.md` | OK |
| `./jiuzhang-algorithm-method/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/九章算术-佚名_全文.txt` | OK |
| `../../knowledge-base/cards/九章算术-佚名/card-jiuzhang-algorithm-method.md` | OK |
| `../../knowledge-base/cards/九章算术-佚名/_index.md` | OK |
| `../../knowledge-base/topics/理性决策与认知偏误.md` | OK |
| `../../knowledge-base/topics/目标执行.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
