# 知识库

本目录存放跨书蒸馏产物：主题（`topics/`）、书籍卡片（`cards/`）与待验证假设（`synthesis/`）。

## 后续蒸馏约定

后续蒸馏出的书籍，统一放到仓库根目录的 `books/` 下，目录命名为 `书名-作者`，结构与已有书籍保持一致：

- `BOOK_OVERVIEW.md`：整书理解与核心命题
- `candidates/`：候选池（`principles.md`、`frameworks.md`、`cases.md`、`counterexamples.md`、`terms.md`）
- `rejected/`：降级或剔除记录
- `<skill-name>/SKILL.md` 与 `test-prompts.json`：可执行技能与测试提示
- `VERIFICATION.md`：核验记录
- `INDEX.md`：产物索引
- `PUBLISH_REPORT.md`：发布报告
- `source/`：原文、章节与清单

同时在 `knowledge-base/cards/<书名-作者>/` 下建立对应卡片目录（`_index.md` + `card-*.md`）。
