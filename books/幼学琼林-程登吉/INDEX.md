# 《幼学琼林》蒸馏索引

- **作品**：幼学琼林（程登吉，明；通行本四卷，31 门）
- **来源**：Project Gutenberg eBook #52269（公版；source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：幼学琼林知识分类法（`youxue-taxonomy-method`）
- **语料缺口**：以 Gutenberg 通行本为主；增补本异文、注文、译注未收；该本将「妇女」并入「婚姻」
- **版权**：明代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；等级与性别语境中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明 |
| 2 | [youxue-taxonomy-method/SKILL.md](./youxue-taxonomy-method/SKILL.md) | RIA++ 六段；六步：分类→排序→对偶→释义→溯源→蒙学 |
| 2.5 | [知识卡片](../../knowledge-base/cards/幼学琼林-程登吉/card-youxue-taxonomy-method.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/幼学琼林-程登吉/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：知识分类与学习路径](../../knowledge-base/topics/知识分类与学习路径.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加幼学琼林可证伪假设一节 |
| 4 | [test-prompts.json](./youxue-taxonomy-method/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、历史语境中性化 |
| — | [source/](./source/) | 31 门文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/幼学琼林-程登吉_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → youxue-taxonomy-method/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/幼学琼林-程登吉/card-youxue-taxonomy-method.md
      → _index.md
      → topics/知识分类与学习路径.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| youxue-taxonomy-method/SKILL.md | ✓ |
| youxue-taxonomy-method/test-prompts.json | ✓ |
| knowledge-base/cards/幼学琼林-程登吉/ | ✓ |
| knowledge-base/topics/知识分类与学习路径.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（31 门 + 全文 + manifest） | ✓ |
