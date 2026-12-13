# 《乡土中国》蒸馏索引

- **作品**：乡土中国（费孝通，1947；重刊序言 + 14 篇正文 + 后记，57,035 字）
- **来源**：财新博客转载页（序与正文）+ doosho 精校后记（source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：乡土社会结构诊断法（`xiangtu-social-structure-diagnosis`）
- **版权**：作者 2005 年去世，作品未进入公版；仅本地个人学习与短引文锚点，不对外分发全文

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；14 篇六层骨架；两极坐标与中性化边界 |
| 1 | [candidates/](./candidates/) | 框架 13 / 原则 25 / 案例 14 / 反例 14 / 术语 33（共 99 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 95 通过、4 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 城乡/性别/政治/迷信 降级理由 |
| 2 | [xiangtu-social-structure-diagnosis/SKILL.md](./xiangtu-social-structure-diagnosis/SKILL.md) | RIA++ 六段；六步：辨底色→察格局→识道德→明秩序→辨权力→观变迁 |
| 2.5 | [知识卡片](../../knowledge-base/cards/乡土中国-费孝通/card-xiangtu-social-structure-diagnosis.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/乡土中国-费孝通/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：治理与关系](../../knowledge-base/topics/治理与关系.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：组织与忠诚](../../knowledge-base/topics/组织与忠诚.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加乡土中国可证伪假设一节 |
| 4 | [test-prompts.json](./xiangtu-social-structure-diagnosis/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 16 节文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/乡土中国-费孝通_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（99 条）
  → VERIFICATION.md（95 通过 / 4 降级）
  → rejected/terms-downgrade.md
  → xiangtu-social-structure-diagnosis/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/乡土中国-费孝通/card-xiangtu-social-structure-diagnosis.md
      → _index.md
      → topics/治理与关系.md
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
| `./xiangtu-social-structure-diagnosis/SKILL.md` | OK |
| `./xiangtu-social-structure-diagnosis/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/乡土中国-费孝通_全文.txt` | OK |
| `../../knowledge-base/cards/乡土中国-费孝通/card-xiangtu-social-structure-diagnosis.md` | OK |
| `../../knowledge-base/cards/乡土中国-费孝通/_index.md` | OK |
| `../../knowledge-base/topics/治理与关系.md` | OK |
| `../../knowledge-base/topics/组织与忠诚.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
