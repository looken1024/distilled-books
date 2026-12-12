# 《论语》蒸馏索引

- **作品**：论语（孔子及弟子，20 篇公版全文，24,720 字）
- **来源**：`lunyu.5000yan.com`（source grade A），2026-12-12 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：论语为学与修身法（`lunyu-learning-cultivation`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；20 篇四组骨架 + 六类框架 |
| 1 | [candidates/](./candidates/) | 框架 12 / 原则 18（含 2 补充）/ 案例 12 / 反例 12 / 术语 24（共 78 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 74 通过、4 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 君子喻于义/为政以德/礼/孝 + 君子小人对立/复古礼制 降级理由 |
| 2 | [lunyu-learning-cultivation/SKILL.md](./lunyu-learning-cultivation/SKILL.md) | RIA++ 六段；六步：学而时习→三省→认知诚实→敏事改过→忠恕沟通→身正弘毅 |
| 2.5 | [知识卡片](../../knowledge-base/cards/论语-孔子/card-lunyu-learning-cultivation.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/论语-孔子/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：沟通谈判](../../knowledge-base/topics/沟通谈判.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加论语可证伪假设一节 |
| 4 | [test-prompts.json](./lunyu-learning-cultivation/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 20 篇分篇文本 + 全文 + manifest |

## 引用图

```
source/论语-孔子_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（78 条）
  → VERIFICATION.md（74 通过 / 4 降级）
  → rejected/terms-downgrade.md
  → lunyu-learning-cultivation/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/论语-孔子/card-lunyu-learning-cultivation.md
      → _index.md
      → topics/目标执行.md
      → topics/沟通谈判.md
      → synthesis/待验证假设.md
```

## 跨链校验

校验时间：2026-12-12。所有相对链接均指向存在的文件；使用项目内实际目录 `knowledge-base/`。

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
| `./lunyu-learning-cultivation/SKILL.md` | OK |
| `./lunyu-learning-cultivation/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/论语-孔子_全文.txt` | OK |
| `../../knowledge-base/cards/论语-孔子/card-lunyu-learning-cultivation.md` | OK |
| `../../knowledge-base/cards/论语-孔子/_index.md` | OK |
| `../../knowledge-base/topics/目标执行.md` | OK |
| `../../knowledge-base/topics/沟通谈判.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
