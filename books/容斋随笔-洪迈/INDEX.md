# 《容斋随笔》蒸馏索引

- **作品**：容斋随笔（洪迈，南宋；329 则原文、63,039 字）
- **来源**：5000言《容斋随笔》全文白话在线阅读（公版；`https://rongzhai.5000yan.com/`，从目录页收集 329 则条目页，抓取 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：容斋随笔考据辨误法（`rongzhai-evidence-checking`）
- **语料缺口**：每则含干净段与带注释编号段，只取干净段；2 个条目页 404（则112、171）留空、候选未引用；白话翻译、题解与注释未收
- **版权**：南宋作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；古代经史结论与谶纬中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；注释段处理与取舍说明 |
| 2 | [rongzhai-evidence-checking/SKILL.md](./rongzhai-evidence-checking/SKILL.md) | RIA++ 六段；六步：生疑→征引→互证→辨误→下断→存疑 |
| 2.5 | [知识卡片](../../knowledge-base/cards/容斋随笔-洪迈/card-rongzhai-evidence-checking.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/容斋随笔-洪迈/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：历史判断与史料鉴别](../../knowledge-base/topics/历史判断与史料鉴别.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加容斋随笔可证伪假设一节 |
| 4 | [test-prompts.json](./rongzhai-evidence-checking/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、古代经史结论与谶纬中性化 |
| — | [source/](./source/) | 329 则文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/容斋随笔-洪迈_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → rongzhai-evidence-checking/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/容斋随笔-洪迈/card-rongzhai-evidence-checking.md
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
| rongzhai-evidence-checking/SKILL.md | ✓ |
| rongzhai-evidence-checking/test-prompts.json | ✓ |
| knowledge-base/cards/容斋随笔-洪迈/ | ✓ |
| knowledge-base/topics/历史判断与史料鉴别.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（329 则 + 全文 + manifest） | ✓ |
