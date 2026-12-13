# 《商君书》蒸馏索引

- **作品**：商君书（旧题商鞅撰，实为商鞅及其后学汇编，战国；26 篇存 24 篇）
- **来源**：5000言「已校订」公版全文（source grade A），2026-12-13 抓取并本地落盘
- **语料**：24 篇存世正文，25,233 字；两篇亡佚（仅存篇目）
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：商君书变法执行法（`shangjun-reform-method`）
- **版权**：先秦作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；26 篇五组 + 六层框架；弱民/重刑/战争中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 20 / 案例 14 / 反例 14 / 术语 30（共 88 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 86 通过、2 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 去强/弱民/重刑/战争/专制 降级理由 |
| 2 | [shangjun-reform-method/SKILL.md](./shangjun-reform-method/SKILL.md) | RIA++ 六段；六步：辨时势→定方向→立法令→定名分→行赏罚→量国力 |
| 2.5 | [知识卡片](../../knowledge-base/cards/商君书-商鞅/card-shangjun-reform-method.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/商君书-商鞅/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：战略决策](../../knowledge-base/topics/战略决策.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：组织与忠诚](../../knowledge-base/topics/组织与忠诚.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加商君书可证伪假设一节 |
| 4 | [test-prompts.json](./shangjun-reform-method/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、压迫/暴力语境中性化 |
| — | [source/](./source/) | 26 篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/商君书-商鞅_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（88 条）
  → VERIFICATION.md（86 通过 / 2 降级）
  → rejected/terms-downgrade.md
  → shangjun-reform-method/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/商君书-商鞅/card-shangjun-reform-method.md
      → _index.md
      → topics/战略决策.md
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
| `./shangjun-reform-method/SKILL.md` | OK |
| `./shangjun-reform-method/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/商君书-商鞅_全文.txt` | OK |
| `../../knowledge-base/cards/商君书-商鞅/card-shangjun-reform-method.md` | OK |
| `../../knowledge-base/cards/商君书-商鞅/_index.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/topics/组织与忠诚.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
