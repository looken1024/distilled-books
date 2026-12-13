# 《天工开物》蒸馏索引

- **作品**：天工开物（宋应星，明崇祯十年 1637；上中下三篇 18 卷，57,839 字）
- **来源**：文案快公版古籍全文（底本为公版 EPUB，source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：天工开物工艺法（`tiangong-craft-method`）
- **语料缺口**：自序未收（公开源多为节选），18 卷正文完整
- **版权**：明代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；三篇十八卷 + 六层框架；危险工艺中性化 |
| 1 | [candidates/](./candidates/) | 框架 12 / 原则 22 / 案例 16 / 反例 14 / 术语 30（共 94 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 93 通过、1 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 火药/砒霜/方术/重农抑商 降级理由 |
| 2 | [tiangong-craft-method/SKILL.md](./tiangong-craft-method/SKILL.md) | RIA++ 六段；六步：察物性→辨工序→量配比→制工具→因地制宜→贵本 |
| 2.5 | [知识卡片](../../knowledge-base/cards/天工开物-宋应星/card-tiangong-craft-method.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/天工开物-宋应星/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加天工开物可证伪假设一节 |
| 4 | [test-prompts.json](./tiangong-craft-method/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、危险工艺中性化 |
| — | [source/](./source/) | 18 卷文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/天工开物-宋应星_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（94 条）
  → VERIFICATION.md（93 通过 / 1 降级）
  → rejected/terms-downgrade.md
  → tiangong-craft-method/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/天工开物-宋应星/card-tiangong-craft-method.md
      → _index.md
      → topics/目标执行.md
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
| `./tiangong-craft-method/SKILL.md` | OK |
| `./tiangong-craft-method/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/天工开物-宋应星_全文.txt` | OK |
| `../../knowledge-base/cards/天工开物-宋应星/card-tiangong-craft-method.md` | OK |
| `../../knowledge-base/cards/天工开物-宋应星/_index.md` | OK |
| `../../knowledge-base/topics/目标执行.md` | OK |
| `../../knowledge-base/topics/理性决策与认知偏误.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
