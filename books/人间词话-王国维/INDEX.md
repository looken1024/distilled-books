# 《人间词话》蒸馏索引

- **作品**：人间词话（王国维，1877–1927；64 则，14,254 字）
- **来源**：Project Gutenberg eBook #24112（公版；source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：人间词话境界与审美法（`renjian-cihua-realm-aesthetics`）
- **语料缺口**：以 64 则手定稿为主；未刊稿、删稿、附录未收
- **版权**：王国维 1927 年去世，作品已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；境界 + 六层框架；词人评述中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 88/88 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明 |
| 2 | [renjian-cihua-realm-aesthetics/SKILL.md](./renjian-cihua-realm-aesthetics/SKILL.md) | RIA++ 六段；六步：辨境界→分造写→辨我无→判隔→看气象→校出入 |
| 2.5 | [知识卡片](../../knowledge-base/cards/人间词话-王国维/card-renjian-cihua-realm-aesthetics.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/人间词话-王国维/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：审美与表达](../../knowledge-base/topics/审美与表达.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加人间词话可证伪假设一节 |
| 4 | [test-prompts.json](./renjian-cihua-realm-aesthetics/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、评述中性化 |
| — | [source/](./source/) | 64 则文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/人间词话-王国维_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → renjian-cihua-realm-aesthetics/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/人间词话-王国维/card-renjian-cihua-realm-aesthetics.md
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
| renjian-cihua-realm-aesthetics/SKILL.md | ✓ |
| renjian-cihua-realm-aesthetics/test-prompts.json | ✓ |
| knowledge-base/cards/人间词话-王国维/ | ✓ |
| knowledge-base/topics/审美与表达.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（64 则 + 全文 + manifest） | ✓ |
