# 《洗冤集录》蒸馏索引

- **作品**：洗冤集录（宋慈，南宋；原序 + 卷一至卷三，17,242 字）
- **来源**：中医笈成（jicheng.tw）公版全文（浙江大學圖書館掃描本，source grade A），2026-12-13 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：洗冤集录现场检验法（`xiyuan-inspection-method`）
- **语料缺口**：卷四至卷五（具体死因条目）未收；本次聚焦卷一至卷三核心检验方法
- **版权**：南宋作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；原序+卷一至卷三 + 六层框架；尸检/毒物/刑罚中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 88 通过、2 降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 滴骨亲/救死方/毒物/刑罚 降级理由 |
| 2 | [xiyuan-inspection-method/SKILL.md](./xiyuan-inspection-method/SKILL.md) | RIA++ 六段；六步：接案→现场→印证→辨别→记录→复检 |
| 2.5 | [知识卡片](../../knowledge-base/cards/洗冤集录-宋慈/card-xiyuan-inspection-method.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/洗冤集录-宋慈/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：治理与关系](../../knowledge-base/topics/治理与关系.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加洗冤集录可证伪假设一节 |
| 4 | [test-prompts.json](./xiyuan-inspection-method/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、尸检/毒物/刑罚中性化 |
| — | [source/](./source/) | 22 节文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/洗冤集录-宋慈_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（88 通过 / 2 降级）
  → rejected/terms-downgrade.md
  → xiyuan-inspection-method/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/洗冤集录-宋慈/card-xiyuan-inspection-method.md
      → _index.md
      → topics/理性决策与认知偏误.md
      → topics/治理与关系.md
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
| `./xiyuan-inspection-method/SKILL.md` | OK |
| `./xiyuan-inspection-method/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/洗冤集录-宋慈_全文.txt` | OK |
| `../../knowledge-base/cards/洗冤集录-宋慈/card-xiyuan-inspection-method.md` | OK |
| `../../knowledge-base/cards/洗冤集录-宋慈/_index.md` | OK |
| `../../knowledge-base/topics/理性决策与认知偏误.md` | OK |
| `../../knowledge-base/topics/治理与关系.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
