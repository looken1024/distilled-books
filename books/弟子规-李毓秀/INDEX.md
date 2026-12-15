# 《弟子规》蒸馏索引

- **作品**：弟子规（李毓秀，清；92 条原文）
- **来源**：5000言《弟子规》全文逐句解释（公版；`dizigui.5000yan.com`，逐条 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：弟子规行为清单法（`dizigui-behavior-checklist`）
- **语料缺口**：站点按句分页、条目无独立标题，按条目号引用；注释本中的圈码已剔除；白话解释与配图未收
- **版权**：清代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；事亲尊长与圣贤语境中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 96/96、引用位置 96/96 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；圈码与引用定位处理 |
| 2 | [dizigui-behavior-checklist/SKILL.md](./dizigui-behavior-checklist/SKILL.md) | RIA++ 六段；六步：立纲→分层→定序→立条→正反→自检 |
| 2.5 | [知识卡片](../../knowledge-base/cards/弟子规-李毓秀/card-dizigui-behavior-checklist.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/弟子规-李毓秀/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加弟子规可证伪假设一节 |
| 4 | [test-prompts.json](./dizigui-behavior-checklist/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、事亲尊长与圣贤语境中性化 |
| — | [source/](./source/) | 92 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/弟子规-李毓秀_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → dizigui-behavior-checklist/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/弟子规-李毓秀/card-dizigui-behavior-checklist.md
      → _index.md
      → topics/目标执行.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| dizigui-behavior-checklist/SKILL.md | ✓ |
| dizigui-behavior-checklist/test-prompts.json | ✓ |
| knowledge-base/cards/弟子规-李毓秀/ | ✓ |
| knowledge-base/topics/目标执行.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（92 条 + 全文 + manifest） | ✓ |
