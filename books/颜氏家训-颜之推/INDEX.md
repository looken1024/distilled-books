# 《颜氏家训》蒸馏索引

- **作品**：颜氏家训（颜之推，北齐—隋；20 篇，40,842 字）
- **来源**：Project Gutenberg eBook #25365（公版），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：颜氏家训家教法（`yanshi-family-cultivation`）
- **语料缺口**：无（20 篇完整）；叙录/集解未收
- **版权**：南北朝作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；20 篇四组 + 六层框架；宗教/性别/军事/丧葬中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 86 通过、4 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 后娶/诫兵/归心/终制 降级理由 |
| 2 | [yanshi-family-cultivation/SKILL.md](./yanshi-family-cultivation/SKILL.md) | RIA++ 六段；六步：早教→威慈→均爱→治家→勉学→立身 |
| 2.5 | [知识卡片](../../knowledge-base/cards/颜氏家训-颜之推/card-yanshi-family-cultivation.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/颜氏家训-颜之推/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：治理与关系](../../knowledge-base/topics/治理与关系.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加颜氏家训可证伪假设一节 |
| 4 | [test-prompts.json](./yanshi-family-cultivation/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、宗教/性别/体罚语境中性化 |
| — | [source/](./source/) | 20 篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/颜氏家训-颜之推_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（86 通过 / 4 降级）
  → rejected/terms-downgrade.md
  → yanshi-family-cultivation/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/颜氏家训-颜之推/card-yanshi-family-cultivation.md
      → _index.md
      → topics/治理与关系.md
      → topics/目标执行.md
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
| `./yanshi-family-cultivation/SKILL.md` | OK |
| `./yanshi-family-cultivation/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/颜氏家训-颜之推_全文.txt` | OK |
| `../../knowledge-base/cards/颜氏家训-颜之推/card-yanshi-family-cultivation.md` | OK |
| `../../knowledge-base/cards/颜氏家训-颜之推/_index.md` | OK |
| `../../knowledge-base/topics/治理与关系.md` | OK |
| `../../knowledge-base/topics/目标执行.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
