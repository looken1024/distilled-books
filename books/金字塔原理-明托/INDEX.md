# 《金字塔原理》蒸馏索引

- **作品**：金字塔原理：思考、表达和解决问题的逻辑（芭芭拉·明托，南海出版公司中文版；12 章正文 + 前言/简介/四篇篇述 + 附录 3，繁体全文约 11.7 万字）
- **来源**：本地真实全文 `source/金字塔原理-明托_全文.txt`（source grade A），逐 part 落盘并逐字核验；附录 1/2 缺失已标注
- **目标**：单一技能（用户已确认）、仅本地（用户已确认）
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 4 → 5.0
- **主题**：金字塔结构表达与问题解决（`pyramid-structure-communication`）；主题归属「沟通谈判 / 战略决策」
- **中性化**：原书为通用商务表达方法论；序言的框定效应保留作者自陈并加伦理边界（背景须真实可核验，不用于欺骗或操纵）

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；四篇 12 章骨架 + 12 条核心命题 + 适用边界 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 18 / 原则 17 / 案例 14 / 反例 14 / 术语 22（共 85 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：82 通过 / 0 拒绝 / 3 降级；关键任务覆盖审计（附录 1/2 标注未覆盖） |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 1 条反例降级为伦理边界、2 条别名字降级为通行译法/译者注 |
| 2 | [pyramid-structure-communication/SKILL.md](./pyramid-structure-communication/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B；解题→搭塔→结构→思想生产→呈现→验收闭环 |
| 2.5 | [知识卡片](../../knowledge-base/cards/金字塔原理-明托/card-pyramid-structure-communication.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/金字塔原理-明托/_index.md) | 书级 L1 卡片清单 + 跨书待综合项 |
| 2.5 | [主题：沟通谈判](../../knowledge-base/topics/沟通谈判.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：战略决策](../../knowledge-base/topics/战略决策.md) | 新增本书卡片与工序层共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加金字塔原理可证伪假设一节 |
| 4 | [test-prompts.json](./pyramid-structure-communication/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检；仅本地不发布 |
| — | [PIPELINE_STATE.md](./PIPELINE_STATE.md) | 流水线状态与断点续跑记录 |
| — | [source/](./source/) | 语料：逐 part 文本 28 个 + 全文 + manifest.json |

## 引用图

```
source/金字塔原理-明托_全文.txt（繁体全文，28 part / 12 章 + 附录 3）
        │  source/chapters/part0000.txt … part0029.txt + manifest.json
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（85 条）
        │
        ▼
VERIFICATION.md（V1 语义 / V2 归因 / V3 整合 → 82 通过 / 0 拒绝 / 3 降级）
        │
        ├──────────────► rejected/terms-downgrade.md（1 反例降级 + 2 别名字降级）
        ▼
pyramid-structure-communication/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        ├──► test-prompts.json（阶段 4 压测：5 应调用 / 3 诱饵 / 2 边界）
        └──► knowledge-base/cards/金字塔原理-明托/card-pyramid-structure-communication.md
                    ├──► cards/金字塔原理-明托/_index.md
                    ├──► topics/沟通谈判.md（新增条目）
                    ├──► topics/战略决策.md（新增条目）
                    └──► synthesis/待验证假设.md（新增假设）
```

## 阶段 4 · 压测范围说明

- 5 条应调用：结论先行汇报、序言写法、分组/排序/概括、R1/R2 问题界定、书面转 PPT/口头。
- 3 条诱饵：纯代码实现、诗歌创作、需专业资质的法律意见——均应不触发本技能。
- 2 条边界：编造数据包装投资人、索取缺失附录的全文范例——分别检验「拒绝欺骗操纵」与「不凭记忆补写缺章」。
- 覆盖核对：应调用 5 条均可映射到 SKILL.md 的「五段闭环」与 E 段八步；诱饵 3 条由 A2「不应调用」与 B 段覆盖；边界 2 条由 B 段伦理边界和语料缺口声明覆盖。

## 跨链校验

校验时间：2026-12-12。所有相对链接均指向存在的文件。本 INDEX 使用项目内实际目录 `knowledge-base/`（旧书 INDEX 的历史失效链接已统一修正为 `knowledge-base/`）。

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
| `./pyramid-structure-communication/SKILL.md` | OK |
| `./pyramid-structure-communication/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./PIPELINE_STATE.md` | OK |
| `./source/金字塔原理-明托_全文.txt` | OK |
| `./source/chapters/part0000.txt` | OK |
| `./source/manifest.json` | OK |
| `../../knowledge-base/cards/金字塔原理-明托/card-pyramid-structure-communication.md` | OK |
| `../../knowledge-base/cards/金字塔原理-明托/_index.md` | OK |
| `../../knowledge-base/topics/沟通谈判.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
