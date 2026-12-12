# PIPELINE_STATE — pyramid-structure-communication

- **slug**: pyramid-structure-communication
- **书名**: 金字塔原理：思考、表达和解决问题的逻辑
- **作者**: 芭芭拉·明托（Barbara Minto）
- **当前阶段**: 已完成（阶段 0 → 1 → 1.5 → 2 → 2.5 → 4 → 5.0）
- **输出模式**: single（单技能 RIA++，沿用 distilled-books repo 既有配置；用户已确认不安装到 opencode skills）
- **结构**: 对齐 distilled-books（BOOK_OVERVIEW / INDEX / VERIFICATION / PUBLISH_REPORT / candidates / rejected / source / knowledge-base / <slug>/SKILL.md + test-prompts.json）
- **环境**: /home/work/miniconda3/bin/python (3.11) + cangjie validate_skill_pack
- **素材来源**（详见 source/manifest.json，28 个 part，grade A）:
  - 本地繁体全文 `source/金字塔原理-明托_全文.txt`（part0000–part0029）
  - 正文 12 章 + 简介/前言/目录/四篇篇述 + 附录 3；附录 1/2 在语料中缺失，已标注不补写

## 阶段进度
- [x] 阶段 0: BOOK_OVERVIEW.md（Adler 四步；12 条核心命题；语料缺口说明）
- [x] 阶段 1: candidates/ 五路提取（框架 18 / 原则 17 / 案例 14 / 反例 14 / 术语 22，共 85 条）
- [x] 阶段 1.5: VERIFICATION.md（82 通过 / 0 拒绝 / 3 降级）+ rejected/terms-downgrade.md
- [x] 阶段 2: pyramid-structure-communication/SKILL.md（RIA++ 六段；13 段 R 引文逐字核验通过）
- [x] 阶段 2.5: knowledge-base/cards/金字塔原理-明托/{card-pyramid-structure-communication.md,_index.md} + topics/沟通谈判.md + topics/战略决策.md + synthesis/待验证假设.md（追加条目）
- [x] 阶段 4: pyramid-structure-communication/test-prompts.json（10 条：5 应调用 / 3 诱饵 / 2 边界）
- [x] 阶段 5.0: INDEX.md + PUBLISH_REPORT.md（仅本地不发布；版权与伦理留痕）

## 保真度声明
本书语料为本地真实繁体全文（source grade A），所有 R 段与候选池引文均逐字比对通过，繁体原样保留、每段 ≤150 字。附录 1（分析法 vs 科学法／外展推理）与附录 2（七种序言全文范例）在语料中缺失，相关方法不输出、不凭记忆补写。原书为在版商业出版物，非公版；蒸馏产物仅本地个人使用，不公开分发。

## 校验记录
- 候选池引文：85/85 逐字命中对应 part 文件，最长 136 字
- SKILL.md R 段：13/13 逐字命中对应 part 文件，全部 ≤150 字
- `validate_skill_pack.py`：0 errors / 0 warnings（Python 3.11.4）
- INDEX 相对链接：全部指向存在文件（使用 `knowledge-base/` 实际目录名）

## 交付物
- 技能入口：`pyramid-structure-communication/SKILL.md`
- 压测集：`pyramid-structure-communication/test-prompts.json`（可喂给 darwin-skill 进化）
- 安装状态：**未安装**（用户已确认仅留在仓库）
