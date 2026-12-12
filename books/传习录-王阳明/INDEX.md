# 《传习录》蒸馏索引

- **作品**：传习录（王守仁 / 王阳明，三卷二十三篇，公版校订全文）
- **来源**：`chuanxilu.5000yan.com` 校订公版（source grade A），2026-12-12 抓取并本地落盘
- **目标**：单一技能（沿用本仓库配置）、仅本地、纳入 `distilled-books` 仓库
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：王阳明知行合一行动法（`yangming-zhixing-action`）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；三卷二十三篇骨架 + 八类可蒸馏框架 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 14 / 原则 18 / 案例 15 / 反例 15 / 术语 24（共 86 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：82 通过、4 术语降级 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 4 条术语降级理由（天理人欲 / 万物一体 / 无善无恶 / 童子之情） |
| 2 | [yangming-zhixing-action/SKILL.md](./yangming-zhixing-action/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B；六步行动流程 |
| 2.5 | [知识卡片](../../knowledge-base/cards/传习录-王阳明/card-yangming-zhixing-action.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/传习录-王阳明/_index.md) | 书级 L1 卡片清单 + 跨书待综合项 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：理性决策与认知偏误](../../knowledge-base/topics/理性决策与认知偏误.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加传习录可证伪假设一节 |
| 4 | [test-prompts.json](./yangming-zhixing-action/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检；仅本地、中性化适配 |
| — | [source/](./source/) | 语料：二十三篇分篇文本 + 校订全文 + manifest |

## 引用图

```
source/传习录-王阳明_全文.txt（三卷二十三篇公版校订全文）
        │
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（86 条）
        │
        ▼
VERIFICATION.md（V1 跨域 / V2 预测力 / V3 独特性 → 82 通过）
        │
        ├──────────────► rejected/terms-downgrade.md（4 条术语降级）
        ▼
yangming-zhixing-action/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        ├──► test-prompts.json（阶段 4 压测：5 应调用 / 3 诱饵 / 2 边界）
        └──► knowledge-base/cards/传习录-王阳明/card-yangming-zhixing-action.md
                    ├──► cards/传习录-王阳明/_index.md
                    ├──► topics/目标执行.md（追加本书卡片）
                    ├──► topics/理性决策与认知偏误.md（追加本书卡片）
                    └──► synthesis/待验证假设.md（追加本书假设）
```

## 跨链校验

校验时间：2026-12-12。所有相对链接均指向存在的文件。本 INDEX 使用项目内实际目录 `knowledge-base/`。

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
| `./yangming-zhixing-action/SKILL.md` | OK |
| `./yangming-zhixing-action/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/传习录-王阳明_全文.txt` | OK |
| `../../knowledge-base/cards/传习录-王阳明/card-yangming-zhixing-action.md` | OK |
| `../../knowledge-base/cards/传习录-王阳明/_index.md` | OK |
| `../../knowledge-base/topics/目标执行.md` | OK |
| `../../knowledge-base/topics/理性决策与认知偏误.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
