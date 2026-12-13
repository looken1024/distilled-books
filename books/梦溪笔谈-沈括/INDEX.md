# 《梦溪笔谈》蒸馏索引

- **作品**：梦溪笔谈（沈括，北宋；26 卷，101,353 字）
- **来源**：Project Gutenberg eBook #7317（文渊阁四库全书本，公版），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：梦溪笔谈实证观察法（`mengxi-observation-method`）
- **语料缺口**：补笔谈、续笔谈、序未收（本电子本不含）；26 卷正文完整
- **版权**：北宋作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；26 卷 17 门 + 六层框架；医药/异事中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 20 / 案例 14 / 反例 14 / 术语 30（共 88 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 86 通过、2 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 神奇/异事/药方/谲诈 降级理由 |
| 2 | [mengxi-observation-method/SKILL.md](./mengxi-observation-method/SKILL.md) | RIA++ 六段；六步：观察→记录→量化→质疑→验证→应用与存疑 |
| 2.5 | [知识卡片](../../knowledge-base/cards/梦溪笔谈-沈括/card-mengxi-observation-method.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/梦溪笔谈-沈括/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加梦溪笔谈可证伪假设一节 |
| 4 | [test-prompts.json](./mengxi-observation-method/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、医药与异事中性化 |
| — | [source/](./source/) | 26 卷文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/梦溪笔谈-沈括_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（88 条）
  → VERIFICATION.md（86 通过 / 2 降级）
  → rejected/terms-downgrade.md
  → mengxi-observation-method/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/梦溪笔谈-沈括/card-mengxi-observation-method.md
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
| `./mengxi-observation-method/SKILL.md` | OK |
| `./mengxi-observation-method/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/梦溪笔谈-沈括_全文.txt` | OK |
| `../../knowledge-base/cards/梦溪笔谈-沈括/card-mengxi-observation-method.md` | OK |
| `../../knowledge-base/cards/梦溪笔谈-沈括/_index.md` | OK |
| `../../knowledge-base/topics/理性决策与认知偏误.md` | OK |
| `../../knowledge-base/topics/目标执行.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
