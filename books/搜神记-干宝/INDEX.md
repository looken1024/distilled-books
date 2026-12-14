# 《搜神记》蒸馏索引

- **作品**：搜神记（干宝，东晋；原序 + 463 条异闻）
- **来源**：5000言《搜神记》原文条目页（公版；`soushenji.5000yan.com`，逐条 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：搜神记异闻考信法（`soushenji-anomaly-verification`）
- **语料缺口**：条目按数字 ID 排列，无卷目标题，按条目号引用；原序注释序号按底本保留；白话译文、注释与配图未收
- **版权**：东晋作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；鬼神方术与报应语境中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；引用定位与原序夹注处理 |
| 2 | [soushenji-anomaly-verification/SKILL.md](./soushenji-anomaly-verification/SKILL.md) | RIA++ 六段；六步：立信→广采→分门→记异→溯源→证验 |
| 2.5 | [知识卡片](../../knowledge-base/cards/搜神记-干宝/card-soushenji-anomaly-verification.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/搜神记-干宝/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：异闻记录与口述史](../../knowledge-base/topics/异闻记录与口述史.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加搜神记可证伪假设一节 |
| 4 | [test-prompts.json](./soushenji-anomaly-verification/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、鬼神方术与报应语境中性化 |
| — | [source/](./source/) | 原序 + 463 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/搜神记-干宝_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → soushenji-anomaly-verification/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/搜神记-干宝/card-soushenji-anomaly-verification.md
      → _index.md
      → topics/异闻记录与口述史.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| soushenji-anomaly-verification/SKILL.md | ✓ |
| soushenji-anomaly-verification/test-prompts.json | ✓ |
| knowledge-base/cards/搜神记-干宝/ | ✓ |
| knowledge-base/topics/异闻记录与口述史.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（原序 + 463 条 + 全文 + manifest） | ✓ |
