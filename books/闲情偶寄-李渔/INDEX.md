# 《闲情偶寄》蒸馏索引

- **作品**：闲情偶寄（李渔，清；八部 289 条原文）
- **来源**：5000言《闲情偶寄》原文全文（公版；`xianqingouji.5000yan.com`，逐条 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：闲情偶寄出新设计法（`xianqingouji-design-method`）
- **语料缺口**：5 个条目页（条59–62、条91）无原文，按底本留空；白话译文、注释与配图未收；夹注注释序号按底本保留
- **版权**：清代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；身体审美与养生语境中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 92/92、引用位置 92/92 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；空条目与引用定位处理 |
| 2 | [xianqingouji-design-method/SKILL.md](./xianqingouji-design-method/SKILL.md) | RIA++ 六段；六步：立旨→辨体→定格→琢言→取趣→自检 |
| 2.5 | [知识卡片](../../knowledge-base/cards/闲情偶寄-李渔/card-xianqingouji-design-method.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/闲情偶寄-李渔/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：审美与表达](../../knowledge-base/topics/审美与表达.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加闲情偶寄可证伪假设一节 |
| 4 | [test-prompts.json](./xianqingouji-design-method/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、身体审美与养生语境中性化 |
| — | [source/](./source/) | 289 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/闲情偶寄-李渔_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → xianqingouji-design-method/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/闲情偶寄-李渔/card-xianqingouji-design-method.md
      → _index.md
      → topics/审美与表达.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| xianqingouji-design-method/SKILL.md | ✓ |
| xianqingouji-design-method/test-prompts.json | ✓ |
| knowledge-base/cards/闲情偶寄-李渔/ | ✓ |
| knowledge-base/topics/审美与表达.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（289 条 + 全文 + manifest） | ✓ |
