# 《鬼谷子》蒸馏索引

- **作品**：鬼谷子（旧题鬼谷先生，21 篇公版全文，10,223 字）
- **来源**：`guiguzi.5000yan.com`（source grade A），2026-12-12 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：鬼谷子探询说服法（`guiguzi-persuasion-inquiry`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；21 篇三组骨架 + 六类框架 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 20（含 2 补充）/ 案例 12 / 反例 12 / 术语 24（共 78 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 75 通过、3 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 钓语钩箝/神灵道/制人牧人/蓍龟占卜 降级理由 |
| 2 | [guiguzi-persuasion-inquiry/SKILL.md](./guiguzi-persuasion-inquiry/SKILL.md) | RIA++ 六段；六步：先定自知→捭阖开合→反听验证→量权揣情→摩意契合→决断顺势 |
| 2.5 | [知识卡片](../../knowledge-base/cards/鬼谷子-鬼谷先生/card-guiguzi-persuasion-inquiry.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/鬼谷子-鬼谷先生/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：沟通谈判](../../knowledge-base/topics/沟通谈判.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：判断与决策](../../knowledge-base/topics/战略决策.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加鬼谷子可证伪假设一节 |
| 4 | [test-prompts.json](./guiguzi-persuasion-inquiry/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 21 篇分篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/鬼谷子-鬼谷先生_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（78 条）
  → VERIFICATION.md（75 通过 / 3 降级）
  → rejected/terms-downgrade.md
  → guiguzi-persuasion-inquiry/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/鬼谷子-鬼谷先生/card-guiguzi-persuasion-inquiry.md
      → _index.md
      → topics/沟通谈判.md
      → topics/战略决策.md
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
| `./guiguzi-persuasion-inquiry/SKILL.md` | OK |
| `./guiguzi-persuasion-inquiry/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/鬼谷子-鬼谷先生_全文.txt` | OK |
| `../../knowledge-base/cards/鬼谷子-鬼谷先生/card-guiguzi-persuasion-inquiry.md` | OK |
| `../../knowledge-base/cards/鬼谷子-鬼谷先生/_index.md` | OK |
| `../../knowledge-base/topics/沟通谈判.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
