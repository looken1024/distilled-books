# 《唐律疏议》蒸馏索引

- **作品**：唐律疏议（长孙无忌等，唐；30 卷 502 条）
- **来源**：殆知阁「唐律疏议」公版页（source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：唐律疏议律文解释法（`tanglv-statute-interpretation`）
- **语料缺口**：以通行 30 卷本正文为主；注文、他本异文、后人辑补未收
- **版权**：唐代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；刑罚与等级语境中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明 |
| 2 | [tanglv-statute-interpretation/SKILL.md](./tanglv-statute-interpretation/SKILL.md) | RIA++ 六段；六步：引律→释文→体系→类举→问答→程序 |
| 2.5 | [知识卡片](../../knowledge-base/cards/唐律疏议-长孙无忌/card-tanglv-statute-interpretation.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/唐律疏议-长孙无忌/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：规则解释与程序复核](../../knowledge-base/topics/规则解释与程序复核.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加唐律疏议可证伪假设一节 |
| 4 | [test-prompts.json](./tanglv-statute-interpretation/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、历史语境中性化 |
| — | [source/](./source/) | 30 卷文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/唐律疏议-长孙无忌_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → tanglv-statute-interpretation/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/唐律疏议-长孙无忌/card-tanglv-statute-interpretation.md
      → _index.md
      → topics/规则解释与程序复核.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| tanglv-statute-interpretation/SKILL.md | ✓ |
| tanglv-statute-interpretation/test-prompts.json | ✓ |
| knowledge-base/cards/唐律疏议-长孙无忌/ | ✓ |
| knowledge-base/topics/规则解释与程序复核.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（30 卷 + 全文 + manifest） | ✓ |
