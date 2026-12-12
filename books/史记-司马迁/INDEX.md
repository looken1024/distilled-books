# 《史记》蒸馏索引

- **作品**：史记（司马迁，130 篇：本纪 12 / 表 10 / 书 8 / 世家 30 / 列传 70；本地公版全文 620,465 字）
- **来源**：本地真实全文 `source/史记-司马迁_全文.txt`（source grade A），逐篇落盘并逐字核验；第 22 篇原文缺失、表数据省略已标注
- **目标**：单一技能（沿用已确认配置）；按仓库新约定提交并发布
- **流水线**：仓颉蒸馏长红版 阶段 0 → 1 → 1.5 → 2 → 2.5 → 4 → 5.0
- **主题**：史记治理判断（`shiji-governance-judgment`）；主题归属「治理与关系 / 战略决策」
- **中性化**：原典含政治评价、战争暴力、刺客阴谋、宫闱与方术内容；只取可迁移的治理、组织、识人、制度与判断方法论，不作历史/政治评价

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步法整书理解；五体骨架 + 13 条核心命题 + 语料缺口与边界 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 20 / 原则 18 / 案例 16 / 反例 16 / 术语 24（共 94 单元 / 99 段引文） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证：90 通过 / 0 拒绝 / 4 降级；关键任务覆盖审计（第 22 篇与表数据标注未覆盖） |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 4 条通行译法/后世概括降级留痕 + 语料缺口说明 |
| 2 | [shiji-governance-judgment/SKILL.md](./shiji-governance-judgment/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B；定性→组织→制度→验证→退出与复盘闭环 |
| 2.5 | [知识卡片](../../knowledge-base/cards/史记-司马迁/card-shiji-governance-judgment.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/史记-司马迁/_index.md) | 书级 L1 卡片清单 + 跨书待综合项 |
| 2.5 | [主题：治理与关系](../../knowledge-base/topics/治理与关系.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [主题：战略决策](../../knowledge-base/topics/战略决策.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加史记可证伪假设一节 |
| 4 | [test-prompts.json](./shiji-governance-judgment/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检；按仓库约定提交发布 |
| — | [PIPELINE_STATE.md](./PIPELINE_STATE.md) | 流水线状态与断点续跑记录 |
| — | [source/](./source/) | 语料：129 篇正文 + 全文 + manifest.json |

## 引用图

```
source/史记-司马迁_全文.txt（公版全文 620,465 字 / 130 篇）
        │  source/chapters/ch001.txt … ch130.txt + manifest.json
        ▼
BOOK_OVERVIEW.md（阶段 0 · Adler 四步法）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（94 单元 / 99 引文）
        │
        ▼
VERIFICATION.md（V1 语义 / V2 归因 / V3 整合 → 90 通过 / 0 拒绝 / 4 降级）
        │
        ├──────────────► rejected/terms-downgrade.md（4 别名降级 + 语料缺口）
        ▼
shiji-governance-judgment/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        ├──► test-prompts.json（阶段 4 压测：5 应调用 / 3 诱饵 / 2 边界）
        └──► knowledge-base/cards/史记-司马迁/card-shiji-governance-judgment.md
                    ├──► cards/史记-司马迁/_index.md
                    ├──► topics/治理与关系.md（新增条目）
                    ├──► topics/战略决策.md（新增条目）
                    └──► synthesis/待验证假设.md（新增假设）
```

## 阶段 4 · 压测范围说明

- 5 条应调用：攻守异势与言路、用人授权、改革与接班、证据与异常、周期与复盘。
- 3 条诱饵：纯代码、咏史诗、需专业资质的法律意见——均应不触发本技能。
- 2 条边界：历史人物评价/站队、刺客阴谋与补写缺失语料——分别检验「不作历史评价」与「不提供暴力操作、不凭记忆补写」。
- 覆盖核对：应调用 5 条均可映射到 SKILL.md 五段闭环与 E 段七步；诱饵 3 条由 A2「不应调用」与 B 段覆盖；边界 2 条由 B 段剥离规则和语料缺口声明覆盖。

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
| `./shiji-governance-judgment/SKILL.md` | OK |
| `./shiji-governance-judgment/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./PIPELINE_STATE.md` | OK |
| `./source/史记-司马迁_全文.txt` | OK |
| `./source/chapters/ch001.txt` | OK |
| `./source/manifest.json` | OK |
| `../../knowledge-base/cards/史记-司马迁/card-shiji-governance-judgment.md` | OK |
| `../../knowledge-base/cards/史记-司马迁/_index.md` | OK |
| `../../knowledge-base/topics/治理与关系.md` | OK |
| `../../knowledge-base/topics/战略决策.md` | OK |
| `../../knowledge-base/synthesis/待验证假设.md` | OK |
