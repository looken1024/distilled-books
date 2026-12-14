# 《博物志》蒸馏索引

- **作品**：博物志（张华，西晋；14 类 316 条原文）
- **来源**：5000言《博物志》原文注释及翻译（公版；`bowuzhi.5000yan.com`，逐条 reading-content 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：博物志博物考辨法（`bowuzhi-classified-inquiry`）
- **语料缺口**：站点行内注释方括号已剔除后拼接为原文；条目分节选/完整/译文三段时按首个括号闭合完整的段落抓取；白话译文、配图未收
- **版权**：西晋作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；神异方术与谶纬中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；行内注释与原文段落处理 |
| 2 | [bowuzhi-classified-inquiry/SKILL.md](./bowuzhi-classified-inquiry/SKILL.md) | RIA++ 六段；六步：立类→征引→纪异→校实→辨疑→破妄 |
| 2.5 | [知识卡片](../../knowledge-base/cards/博物志-张华/card-bowuzhi-classified-inquiry.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/博物志-张华/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：历史判断与史料鉴别](../../knowledge-base/topics/历史判断与史料鉴别.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加博物志可证伪假设一节 |
| 4 | [test-prompts.json](./bowuzhi-classified-inquiry/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、神异方术与谶纬中性化 |
| — | [source/](./source/) | 316 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/博物志-张华_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → bowuzhi-classified-inquiry/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/博物志-张华/card-bowuzhi-classified-inquiry.md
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
| bowuzhi-classified-inquiry/SKILL.md | ✓ |
| bowuzhi-classified-inquiry/test-prompts.json | ✓ |
| knowledge-base/cards/博物志-张华/ | ✓ |
| knowledge-base/topics/历史判断与史料鉴别.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（316 条 + 全文 + manifest） | ✓ |
