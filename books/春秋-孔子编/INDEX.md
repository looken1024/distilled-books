# 《春秋》蒸馏索引

- **作品**：春秋（旧题孔子编，12 组 59 年条目公版全文，5,258 字）
- **来源**：`chunqiu.5000yan.com`（source grade A），2026-12-12 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：春秋纪事判断法（`chunqiu-chronicle-judgment`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；12 组骨架 + 六类框架 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 20（含 2 补充）/ 案例 12 / 反例 12 / 术语 24（共 78 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 74 通过、4 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 等级尊王/灾异天命/弑君叙事/道德化书法 降级理由 |
| 2 | [chunqiu-chronicle-judgment/SKILL.md](./chunqiu-chronicle-judgment/SKILL.md) | RIA++ 六段；六步：正名定分→一字定性→时位有序→异常入档→关系离合→终始闭环 |
| 2.5 | [知识卡片](../../knowledge-base/cards/春秋-孔子编/card-chunqiu-chronicle-judgment.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/春秋-孔子编/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：战略决策](../../knowledge-base/topics/战略决策.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：治理与关系](../../knowledge-base/topics/治理与关系.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加春秋可证伪假设一节 |
| 4 | [test-prompts.json](./chunqiu-chronicle-judgment/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 12 组分年文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/春秋-孔子编_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（78 条）
  → VERIFICATION.md（74 通过 / 4 降级）
  → rejected/terms-downgrade.md
  → chunqiu-chronicle-judgment/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/春秋-孔子编/card-chunqiu-chronicle-judgment.md
      → _index.md
      → topics/战略决策.md
      → topics/治理与关系.md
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
| `./chunqiu-chronicle-judgment/SKILL.md` | OK |
| `./chunqiu-chronicle-judgment/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/春秋-孔子编_全文.txt` | OK |
| `../../knowledge-base/cards/春秋-孔子编/card-chunqiu-chronicle-judgment.md` | OK |
| `../../knowledge-base/cards/春秋-孔子编/_index.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/topics/治理与关系.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
