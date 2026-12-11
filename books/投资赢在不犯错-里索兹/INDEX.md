# 《投资赢在不犯错》蒸馏索引

- **作品**：投资赢在不犯错（How Not to Invest）
- **作者**：Barry Ritholtz（巴瑞·里索兹）
- **版本**：英文 Harriman House 2025-03；中文繁体 天下杂志 2026-06（译 许恬宁）
- **source grade**：B（medium fidelity）——作者公开要点 + 授权书摘 + 书评访谈，**无完整正文**
- **输出模式**：single（单技能 RIA++，沿用 repo 既有配置）
- **技能 slug**：`how-not-to-invest`
- **主题**：少犯错、非受迫性失误、长期指数化与行为防御
- **流水线**：仓颉蒸馏 阶段 0 → 1 → 1.5 → 2 → 4 → 5.0

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | 整书骨架、主旨、四部十章、11 条好建议、批判评估 |
| 1 | [candidates/](./candidates/) | 五路提取：框架 11 / 原则 18 / 案例 8 / 反例 10 / 术语 20（共 67 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 三重验证 + 中保真度分级 + needs_review |
| 1.5 | [rejected/needs-review.md](./rejected/needs-review.md) | 精确数字/轶事/F–K 降级与存疑 |
| 2 | [how-not-to-invest/SKILL.md](./how-not-to-invest/SKILL.md) | RIA++ 六段：R / I / A1 / A2 / E / B；六步避错流程 |
| 4 | [how-not-to-invest/test-prompts.json](./how-not-to-invest/test-prompts.json) | 10 条压力测试（应调用 5 / 诱饵 3 / 边界 2） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 阶段 5.0 内容预检 |
| — | [source/manifest.json](./source/manifest.json) | 13 条来源审计 + 覆盖缺口 |

## 覆盖的十类问题（单技能内）
输家游戏 / 坏建议过滤 / 媒体降噪 / 分母思维 / 周期估值 / 指数化 / 可避免错误与后悔最小化 / 情绪防护 / 认知偏误 / 好建议计划。

## 引用图

```
作者博客 + 授权书摘 + 书评访谈（source/manifest.json，13 条，grade B）
        │
        ▼
BOOK_OVERVIEW.md（阶段 0 · 四部十章 + 11 条好建议）
        │
        ▼
candidates/{frameworks,principles,cases,counterexamples,terms}.md（67 条）
        │
        ▼
VERIFICATION.md（V1 来源 / V2 可执行 / V3 增益 → 可执行单元）
        │
        ├──────────────► rejected/needs-review.md（降级与存疑）
        ▼
how-not-to-invest/SKILL.md（RIA++：R/I/A1/A2/E/B）
        │
        └──► how-not-to-invest/test-prompts.json（阶段 4 压测：5 应调用 / 3 诱饵 / 2 边界）
```

## 跨链校验

| 链接 | 状态 |
|------|------|
| `./BOOK_OVERVIEW.md` | OK |
| `./candidates/frameworks.md` | OK |
| `./candidates/principles.md` | OK |
| `./candidates/cases.md` | OK |
| `./candidates/counterexamples.md` | OK |
| `./candidates/terms.md` | OK |
| `./VERIFICATION.md` | OK |
| `./rejected/needs-review.md` | OK |
| `./how-not-to-invest/SKILL.md` | OK |
| `./how-not-to-invest/test-prompts.json` | OK |
| `./PUBLISH_REPORT.md` | OK |
| `./source/manifest.json` | OK |

## 使用
复制 `how-not-to-invest/` 到 `~/.config/opencode/skills/`（或 `~/.agents/skills/`）后重启 opencode 即可触发。
