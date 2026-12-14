# 《洛阳伽蓝记》蒸馏索引

- **作品**：洛阳伽蓝记（杨衒之，北魏；5 卷 254 条原文）
- **来源**：5000言《洛阳伽蓝记》原文全文页（公版；`luoyangqielanji.5000yan.com`，逐条 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：洛阳伽蓝记空间记忆法（`luoyangqielanji-spatial-memory`）
- **语料缺口**：站点按段分页（254 条），个别相邻条目首句重复按底本保留；白话导读、注释本与配图未收
- **版权**：北魏作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；佛教因果与神异语境中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；分页重复处理 |
| 2 | [luoyangqielanji-spatial-memory/SKILL.md](./luoyangqielanji-spatial-memory/SKILL.md) | RIA++ 六段；六步：定界→定位→记建→状制→系事→按验 |
| 2.5 | [知识卡片](../../knowledge-base/cards/洛阳伽蓝记-杨衒之/card-luoyangqielanji-spatial-memory.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/洛阳伽蓝记-杨衒之/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：城市观察与市井记录](../../knowledge-base/topics/城市观察与市井记录.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加洛阳伽蓝记可证伪假设一节 |
| 4 | [test-prompts.json](./luoyangqielanji-spatial-memory/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、佛教与神异语境中性化 |
| — | [source/](./source/) | 254 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/洛阳伽蓝记-杨衒之_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → luoyangqielanji-spatial-memory/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/洛阳伽蓝记-杨衒之/card-luoyangqielanji-spatial-memory.md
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
| luoyangqielanji-spatial-memory/SKILL.md | ✓ |
| luoyangqielanji-spatial-memory/test-prompts.json | ✓ |
| knowledge-base/cards/洛阳伽蓝记-杨衒之/ | ✓ |
| knowledge-base/topics/城市观察与市井记录.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（254 条 + 全文 + manifest） | ✓ |
