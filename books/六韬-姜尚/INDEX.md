# 《六韬》蒸馏索引

- **作品**：六韬（旧题姜尚，战国；60 篇，分文、武、龙、虎、豹、犬六组）
- **来源**：殆知阁「六韬」公版页（source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：六韬文武兼备法（`liutao-civil-military-method`）
- **语料缺口**：以通行 60 篇本正文为主；注文、他本异文、后人辑补未收；个别脱误字保留原样
- **版权**：先秦作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；战术与权谋语境中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 86/86 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明 |
| 2 | [liutao-civil-military-method/SKILL.md](./liutao-civil-military-method/SKILL.md) | RIA++ 六段；六步：文→武→将→阵→战→后 |
| 2.5 | [知识卡片](../../knowledge-base/cards/六韬-姜尚/card-liutao-civil-military-method.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/六韬-姜尚/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：组织治理与竞争布局](../../knowledge-base/topics/组织治理与竞争布局.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加六韬可证伪假设一节 |
| 4 | [test-prompts.json](./liutao-civil-military-method/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、历史语境中性化 |
| — | [source/](./source/) | 60 篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/六韬-姜尚_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → liutao-civil-military-method/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/六韬-姜尚/card-liutao-civil-military-method.md
      → _index.md
      → topics/组织治理与竞争布局.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| liutao-civil-military-method/SKILL.md | ✓ |
| liutao-civil-military-method/test-prompts.json | ✓ |
| knowledge-base/cards/六韬-姜尚/ | ✓ |
| knowledge-base/topics/组织治理与竞争布局.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（60 篇 + 全文 + manifest） | ✓ |
