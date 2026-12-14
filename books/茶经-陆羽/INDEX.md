# 《茶经》蒸馏索引

- **作品**：茶经（陆羽，唐；122 条原文）
- **来源**：5000言陆羽茶经全文翻译（公版；`chajing.5000yan.com`，逐条 `para-yuanwen` 原文段，source grade A），2026-12-14 抓取并本地落盘
- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库
- **流水线**：阶段 0 → 1 → 1.5 → 2 → 2.5 → 3 → 4 → 5.0
- **主题**：茶经工艺标准法（`chajing-process-standard`）
- **语料缺口**：站点按句分页，条目无独立标题，按条目号引用；夹注与罕见字占位符按底本保留；白话译文、注释与配图未收
- **版权**：唐代作品，已进入公版

## 产物清单

| 阶段 | 产物 | 说明 |
|------|------|------|
| 0 | [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md) | Adler 四步；六层框架；茶性药性与价值语境中性化 |
| 1 | [candidates/](./candidates/) | 框架 10 / 原则 22 / 案例 14 / 反例 14 / 术语 30（共 90 条） |
| 1.5 | [VERIFICATION.md](./VERIFICATION.md) | 90 通过、0 降级；引文 90/90、引用位置 90/90 |
| 1.5 | [rejected/terms-downgrade.md](./rejected/terms-downgrade.md) | 无降级；取舍说明；夹注与异体字处理 |
| 2 | [chajing-process-standard/SKILL.md](./chajing-process-standard/SKILL.md) | RIA++ 六段；六步：辨物→定时→制法→备器→候火择水→九难自检 |
| 2.5 | [知识卡片](../../knowledge-base/cards/茶经-陆羽/card-chajing-process-standard.md) | L1 原子卡片 + 可证伪声明 |
| 2.5 | [卡片索引](../../knowledge-base/cards/茶经-陆羽/_index.md) | 书级 L1 卡片清单 |
| 2.5 | [主题：目标执行](../../knowledge-base/topics/目标执行.md) | 新增本书卡片与共识/比对条目 |
| 2.5 | [待验证假设](../../knowledge-base/synthesis/待验证假设.md) | 追加茶经可证伪假设一节 |
| 4 | [test-prompts.json](./chajing-process-standard/test-prompts.json) | 10 条（5 应调用 / 3 诱饵 / 2 边界） |
| 5.0 | [PUBLISH_REPORT.md](./PUBLISH_REPORT.md) | 内容预检；公版、茶性药性与价值语境中性化 |
| — | [source/](./source/) | 122 条文本 + 全文 + manifest + 提取脚本 |

## 引用图

```
source/茶经-陆羽_全文.txt
  → BOOK_OVERVIEW.md
  → candidates/{frameworks,principles,cases,counterexamples,terms}.md（90 条）
  → VERIFICATION.md（90 通过 / 0 降级）
  → rejected/terms-downgrade.md
  → chajing-process-standard/SKILL.md（RIA++ 六段）
    → test-prompts.json
    → knowledge-base/cards/茶经-陆羽/card-chajing-process-standard.md
      → _index.md
      → topics/目标执行.md
      → synthesis/待验证假设.md
```

## 跨链校验

| 引用 | 存在 |
|------|------|
| BOOK_OVERVIEW.md | ✓ |
| candidates/（5 文件，90 条） | ✓ |
| VERIFICATION.md | ✓ |
| rejected/terms-downgrade.md | ✓ |
| chajing-process-standard/SKILL.md | ✓ |
| chajing-process-standard/test-prompts.json | ✓ |
| knowledge-base/cards/茶经-陆羽/ | ✓ |
| knowledge-base/topics/目标执行.md | ✓ |
| knowledge-base/synthesis/待验证假设.md | ✓ |
| source/（122 条 + 全文 + manifest） | ✓ |
