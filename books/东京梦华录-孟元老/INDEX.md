# 《东京梦华录》蒸馏索引

- **作品**：东京梦华录（孟元老，宋；序 + 卷一卷十，按 ○ 小节 87 段）
- **来源**：殆知阁「东京梦华录」公版页（source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：东京梦华录城市田野记录法（`dongjing-urban-field-notes`）
- **语料缺口**：以通行十卷本正文为主；四库提要、注文、他本异文未收；个别字以「□」存疑
- **版权**：宋代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；宫廷与等级语境中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 88/88 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明 |
| 2 | [dongjing-urban-field-notes/SKILL.md](./dongjing-urban-field-notes/SKILL.md) | RIA++ 六段；六步：定坐标→定节律→分行业→记流程→录细节→辨变迁 |
| 2.5 | [知识卡片](../../knowledge-base/cards/东京梦华录-孟元老/card-dongjing-urban-field-notes.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/东京梦华录-孟元老/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：城市观察与市井记录](../../knowledge-base/topics/城市观察与市井记录.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加东京梦华录可证伪假设一节 |
| 4 | [test-prompts.json](./dongjing-urban-field-notes/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、语境中性化 |
| — | [source/](./source/) | 87 节文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/东京梦华录-孟元老_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → dongjing-urban-field-notes/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/东京梦华录-孟元老/card-dongjing-urban-field-notes.md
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
| dongjing-urban-field-notes/SKILL.md | ✓ |
| dongjing-urban-field-notes/test-prompts.json | ✓ |
| knowledge-base/cards/东京梦华录-孟元老/ | ✓ |
| knowledge-base/topics/城市观察与市井记录.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（87 节 + 全文 + manifest） | ✓ |
