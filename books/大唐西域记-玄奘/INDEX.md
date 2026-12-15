# 《大唐西域记》蒸馏索引

- **作品**：大唐西域记（玄奘述、辩机编次，唐；序、叙、十二卷、记赞共 15 篇、127,222 字）
- **来源**：5000言《大唐西域记》原文全文页（公版；`https://xiyuji.5000yan.com/`，从目录页收集 15 个条目页，抓取 `article.reading-content` 内原文 `<p>` 段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：大唐西域记实地考察法（`xiyuji-field-observation`）
- **语料缺口**：生僻字注音括注依底本保留；站点导读与白话讲解未收；原文以「。」作分句符，引文逐字保留
- **版权**：唐代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；佛教宇宙观与王朝颂词中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；标点与括注处理说明 |
| 2 | [xiyuji-field-observation/SKILL.md](./xiyuji-field-observation/SKILL.md) | RIA++ 六段；六步：立行→亲践→分际→编目→征信→载述 |
| 2.5 | [知识卡片](../../knowledge-base/cards/大唐西域记-玄奘/card-xiyuji-field-observation.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/大唐西域记-玄奘/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：城市观察与市井记录](../../knowledge-base/topics/城市观察与市井记录.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加大唐西域记可证伪假设一节 |
| 4 | [test-prompts.json](./xiyuji-field-observation/test-prompts.json) | 12 条（5 应调用 / 3 诱饵 / 4 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、佛教宇宙观与王朝颂词中性化 |
| — | [source/](./source/) | 15 篇文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/大唐西域记-玄奘_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → xiyuji-field-observation/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/大唐西域记-玄奘/card-xiyuji-field-observation.md
      → _index.md
      → topics/城市观察与市井记录.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| xiyuji-field-observation/SKILL.md | ✓ |
| xiyuji-field-observation/test-prompts.json | ✓ |
| knowledge-base/cards/大唐西域记-玄奘/ | ✓ |
| knowledge-base/topics/城市观察与市井记录.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（15 篇 + 全文 + manifest） | ✓ |
