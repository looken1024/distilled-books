# 《增广贤文》蒸馏索引

- **作品**：增广贤文（佚名，明清；上集 435 条、下集 317 条，共 752 条、9,960 字）
- **来源**：5000言「诗词通典」《增广贤文》全文页（公版；`https://5000yan.com/poet/zengguangxianwen.html`，按上/下集分块、逐段 `pt-book-text` 原文，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：增广贤文谚语汇编法（`zengguangxianwen-proverb-compilation`）
- **语料缺口**：底本含宿命、因果与等级语境，依底本保留、只作历史文本；站点导读、白话翻译与赏析未收
- **版权**：明清作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；宿命因果与处世警戒中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；93 个引文逐字命中、条号 93/93 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；术语取舍与异文保留说明 |
| 2 | [zengguangxianwen-proverb-compilation/SKILL.md](./zengguangxianwen-proverb-compilation/SKILL.md) | RIA++ 六段；六步：立旨→集材→属对→鉴古→分域→劝诫 |
| 2.5 | [知识卡片](../../knowledge-base/cards/增广贤文-佚名/card-zengguangxianwen-proverb-compilation.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/增广贤文-佚名/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：短句表达与审美写作](../../knowledge-base/topics/短句表达与审美写作.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加增广贤文可证伪假设一节 |
| 4 | [test-prompts.json](./zengguangxianwen-proverb-compilation/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、宿命因果与处世警戒中性化 |
| — | [source/](./source/) | 752 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/增广贤文-佚名_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级；93 引文片段）
  → rejected/terms-downgrade.md
  → zengguangxianwen-proverb-compilation/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/增广贤文-佚名/card-zengguangxianwen-proverb-compilation.md
      → _index.md
      → topics/短句表达与审美写作.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| zengguangxianwen-proverb-compilation/SKILL.md | ✓ |
| zengguangxianwen-proverb-compilation/test-prompts.json | ✓ |
| knowledge-base/cards/增广贤文-佚名/ | ✓ |
| knowledge-base/topics/短句表达与审美写作.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（752 条 + 全文 + manifest） | ✓ |
