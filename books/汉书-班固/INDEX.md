# 《汉书》蒸馏索引

- **作品**：汉书（班固，东汉；120 篇原文、897,067 字）
- **来源**：5000言《汉书》原文及白话翻译页（公版；`https://qianhanshu.5000yan.com/`，从目录页收集 120 篇条目页，抓取 `article.reading-content` 内原文 `<p>` 段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：汉书断代编纂法（`hanshu-dynastic-compilation`）
- **语料缺口**：站点白话讲解未收；原文依底本，异体通假依原样保留，不臆改
- **版权**：东汉作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；帝王神异与正统观中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；术语取舍与取舍说明 |
| 2 | [hanshu-dynastic-compilation/SKILL.md](./hanshu-dynastic-compilation/SKILL.md) | RIA++ 六段；六步：立旨→断代→立体→分类→系事→撮要 |
| 2.5 | [知识卡片](../../knowledge-base/cards/汉书-班固/card-hanshu-dynastic-compilation.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/汉书-班固/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：历史判断与史料鉴别](../../knowledge-base/topics/历史判断与史料鉴别.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加汉书可证伪假设一节 |
| 4 | [test-prompts.json](./hanshu-dynastic-compilation/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、帝王神异与正统观中性化 |
| — | [source/](./source/) | 120 篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/汉书-班固_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → hanshu-dynastic-compilation/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/汉书-班固/card-hanshu-dynastic-compilation.md
      → _index.md
      → topics/历史判断与史料鉴别.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| hanshu-dynastic-compilation/SKILL.md | ✓ |
| hanshu-dynastic-compilation/test-prompts.json | ✓ |
| knowledge-base/cards/汉书-班固/ | ✓ |
| knowledge-base/topics/历史判断与史料鉴别.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（120 篇 + 全文 + manifest） | ✓ |
