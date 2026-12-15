# 《穆天子传》蒸馏索引

- **作品**：穆天子传（佚名，战国；220 条原文、8,532 字）
- **来源**：5000言《穆天子传》原文注释及白话翻译（公版；`https://mutianzizhuan.5000yan.com/`，从目录页收集 220 条条目页，抓取 `para-yuanwen` 干净原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：穆天子传纪日行程法（`mutianzizhuan-itinerary-record`）
- **语料缺口**：原文含 `[缺字]`、`[生僻字详见原文]` 占位，依底本保留、不用于引文、不臆补；白话翻译、题解与注释未收
- **版权**：战国作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；神话仙化与帝王威仪中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；术语取舍与缺字处理说明 |
| 2 | [mutianzizhuan-itinerary-record/SKILL.md](./mutianzizhuan-itinerary-record/SKILL.md) | RIA++ 六段；六步：纪日→系程→录赐→祀典→状物→自省 |
| 2.5 | [知识卡片](../../knowledge-base/cards/穆天子传-佚名/card-mutianzizhuan-itinerary-record.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/穆天子传-佚名/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：城市观察与市井记录](../../knowledge-base/topics/城市观察与市井记录.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加穆天子传可证伪假设一节 |
| 4 | [test-prompts.json](./mutianzizhuan-itinerary-record/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、神话仙化与帝王威仪中性化 |
| — | [source/](./source/) | 220 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/穆天子传-佚名_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → mutianzizhuan-itinerary-record/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/穆天子传-佚名/card-mutianzizhuan-itinerary-record.md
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
| mutianzizhuan-itinerary-record/SKILL.md | ✓ |
| mutianzizhuan-itinerary-record/test-prompts.json | ✓ |
| knowledge-base/cards/穆天子传-佚名/ | ✓ |
| knowledge-base/topics/城市观察与市井记录.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（220 条 + 全文 + manifest） | ✓ |
