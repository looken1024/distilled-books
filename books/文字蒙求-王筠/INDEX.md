# 《文字蒙求》蒸馏索引

- **作品**：文字蒙求（王筠，清；四卷象形/指事/会意/形声，1,975 字条、33,150 字）
- **来源**：5000言「诗词通典」《文字蒙求》全文页（公版；`https://5000yan.com/poet/wenzimengqiu.html`，按卷分块、字头与释义逐条内嵌，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：文字蒙求字形分类识字法（`wenzimengqiu-character-classification`）
- **语料缺口**：原书字旁古文字形网页以 □ 代替，罕见字依底本保留；含 □ 的条目不用于引文；站点导读、注音与组词链接未收
- **版权**：清代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；古代字义与正字观中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；术语替换与取舍说明 |
| 2 | [wenzimengqiu-character-classification/SKILL.md](./wenzimengqiu-character-classification/SKILL.md) | RIA++ 六段；六步：溯源→立类→象形→指事→会意→形声 |
| 2.5 | [知识卡片](../../knowledge-base/cards/文字蒙求-王筠/card-wenzimengqiu-character-classification.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/文字蒙求-王筠/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：知识分类与学习路径](../../knowledge-base/topics/知识分类与学习路径.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加文字蒙求可证伪假设一节 |
| 4 | [test-prompts.json](./wenzimengqiu-character-classification/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、古代字义与正字观中性化 |
| — | [source/](./source/) | 1,975 字条 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/文字蒙求-王筠_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → wenzimengqiu-character-classification/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/文字蒙求-王筠/card-wenzimengqiu-character-classification.md
      → _index.md
      → topics/知识分类与学习路径.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| wenzimengqiu-character-classification/SKILL.md | ✓ |
| wenzimengqiu-character-classification/test-prompts.json | ✓ |
| knowledge-base/cards/文字蒙求-王筠/ | ✓ |
| knowledge-base/topics/知识分类与学习路径.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（1,975 字条 + 全文 + manifest） | ✓ |
