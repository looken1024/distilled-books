# 《西湖梦寻》蒸馏索引

- **作品**：西湖梦寻（张岱，明末清初；自序 + 五卷 72 条原文）
- **来源**：5000言《西湖梦寻》原文注释及翻译（公版；`xihumengxun.5000yan.com`，逐条 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：西湖梦寻记忆书写法（`xihumengxun-memory-writing`）
- **语料缺口**：站点行内注释方括号已剔除后拼接为原文；白话译文、配图未收；部分条目为诗词或短句，按底本保留
- **版权**：明末清初作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；堪舆因果与性别比喻中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；行内注释与引用定位处理 |
| 2 | [xihumengxun-memory-writing/SKILL.md](./xihumengxun-memory-writing/SKILL.md) | RIA++ 六段；六步：立梦→定迹→考旧→状景→系咏→存忆 |
| 2.5 | [知识卡片](../../knowledge-base/cards/西湖梦寻-张岱/card-xihumengxun-memory-writing.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/西湖梦寻-张岱/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：城市观察与市井记录](../../knowledge-base/topics/城市观察与市井记录.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加西湖梦寻可证伪假设一节 |
| 4 | [test-prompts.json](./xihumengxun-memory-writing/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、堪舆因果与性别比喻中性化 |
| — | [source/](./source/) | 72 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/西湖梦寻-张岱_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → xihumengxun-memory-writing/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/西湖梦寻-张岱/card-xihumengxun-memory-writing.md
      → _index.md
      → topics/城市观察与市井记录.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| xihumengxun-memory-writing/SKILL.md | ✓ |
| xihumengxun-memory-writing/test-prompts.json | ✓ |
| knowledge-base/cards/西湖梦寻-张岱/ | ✓ |
| knowledge-base/topics/城市观察与市井记录.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（72 条 + 全文 + manifest） | ✓ |
