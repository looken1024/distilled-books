# 《中国哲学简史》蒸馏索引

- **作品**：中国哲学简史（冯友兰，1948 英文初版；中译 28 章，178,920 字）
- **来源**：`chinesebooks.github.io` 28 章正文（source grade A−，扫描整理本含少量 OCR 误字），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：中国哲学境界与读法（`zhongguozhexue-realm-method`）
- **版权**：作者 1990 年去世，作品未进入公版；仅本地个人学习与短引文锚点，不对外分发全文

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；28 章五段分期 + 六层框架；中性化边界 |
| 1 | [candidates/](./candidates/) | 框架 13 / 原则 25 / 案例 14 / 反例 14 / 术语 37（共 103 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 99 通过、4 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 大同/阴阳/独尊/性别比附 降级理由 |
| 2 | [zhongguozhexue-realm-method/SKILL.md](./zhongguozhexue-realm-method/SKILL.md) | RIA++ 六段；六步：定问题→察背景→辨方法→求统一→定境界→通古今 |
| 2.5 | [知识卡片](../../knowledge-base/cards/中国哲学简史-冯友兰/card-zhongguozhexue-realm-method.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/中国哲学简史-冯友兰/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：治理与关系](../../knowledge-base/topics/治理与关系.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加中国哲学简史可证伪假设一节 |
| 4 | [test-prompts.json](./zhongguozhexue-realm-method/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 28 章文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/中国哲学简史-冯友兰_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（103 条）
  → VERIFICATION.md（99 通过 / 4 降级）
  → rejected/terms-downgrade.md
  → zhongguozhexue-realm-method/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/中国哲学简史-冯友兰/card-zhongguozhexue-realm-method.md
      → _index.md
      → topics/治理与关系.md
      → topics/理性决策与认知偏误.md
      → synthesis/待验证假设.md
```

## 跨链校验

校验时间：2026-12-13。所有相对链接均指向存在的文件；使用项目内实际目录 `knowledge-base/`。

| 链接 | 状态 |
|------|------|
| `./BOOK_OVERVIEW.md` | OK |
| `./candidates/frameworks.md` | OK |
| `./candidates/principles.md` | OK |
| `./candidates/cases.md` | OK |
| `./candidates/counterexamples.md` | OK |
| `./candidates/terms.md` | OK |
| `./VERIFICATION.md` | OK |
| `./rejected/terms-downgrade.md` | OK |
| `./zhongguozhexue-realm-method/SKILL.md` | OK |
| `./zhongguozhexue-realm-method/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/中国哲学简史-冯友兰_全文.txt` | OK |
| `../../knowledge-base/cards/中国哲学简史-冯友兰/card-zhongguozhexue-realm-method.md` | OK |
| `../../knowledge-base/cards/中国哲学简史-冯友兰/_index.md` | OK |
| `../../knowledge-base/topics/治理与关系.md` | OK |
| `../../knowledge-base/topics/理性决策与认知偏误.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
