# 《新工具》BOOK_OVERVIEW（阶段 0 · Adler 四步法）

## 来源与分级

- **作品**：《新工具》（Novum Organum，1620）；清单题名《工具论》，实为培根针对亚里士多德《工具论》而作，故常被混称
- **作者**：弗朗西斯·培根（Francis Bacon，1561–1626）
- **来源**：Project Gutenberg eBook #45988（Joseph Devey 编订英译本，公版）
- **语料规模**：序言 + 第一卷 130 条格言 + 第二卷 52 条格言，约 91,222 词；逐节落盘 `source/chapters/ch001.txt`–`ch003.txt`
- **source grade**：A —— 本地真实全文（公版英译本），逐卷逐条可定位；R 段英文引文 ≤100 词/段
- **语料缺口**：无。原书即未完成之作（培根计划的《伟大的复兴》仅本书较完整）；中文技能为本地二次整理
- **版权说明**：1620 年原著及所据英译本均已进入公版；本库可存全文
- **蒸馏定位**：单一技能 `bacon-induction-method`（培根归纳法）
- **中性化前提**：只取「清心—定问—集例—三表—渐升—实验」的归纳方法论；书中的「征服自然」、炼金与术数语境与宗教引文作历史背景，不输出对自然的掠夺式开发、伪科学或政治立场。**与《论衡》《墨子》互补：二者给「检验与论证」的中国传统资源，本书给近代科学归纳的操作程序；与《金字塔原理》互补：后者给表达结构，本书给发现结构。**

## 一、结构（Adler 第一步）

### 1. 全书总骨架：先破后立

《新工具》是「破—立」两卷结构。第一卷（130 条）是**破坏部分**：批判旧逻辑与四种心灵假相，论证现有知识停滞的原因，并给出希望与新方法的总纲。第二卷（52 条）是**建设部分**：正面给出归纳法的操作程序——自然史与事例收集、三表法、排除法、渐升公理、交叉实例与「第一次收获」。

| 部分 | 内容 | 回答的问题 | 关键概念 |
|------|------|-----------|---------|
| 序言 | 写作目的与方法总纲 | 为什么要重造工具 | 两种方法、指路向导、方尖碑比喻 |
| 第一卷 | 破：旧逻辑与四假相 | 为什么知识停滞、如何清心 | 四假相、两条道路、简单枚举、蚂蚁/蜘蛛/蜜蜂 |
| 第二卷 | 立：归纳操作程序 | 如何从经验得出公理并反哺实验 | 三表、排除法、渐升、交叉实例、第一次收获 |

### 2. 六层可蒸馏框架

| 层 | 代表条目 | 中性化后的框架 |
|----|----------|----------------|
| 清心层 | I.38–I.68 | 识别并排除种族/洞穴/市场/剧场四假相 |
| 定问层 | I.1–I.3 | 面向自然与事实；知识即力量，服从自然以支配自然 |
| 集例层 | II.10–II.14 | 先建自然史与事例库，收集时不预判 |
| 三表层 | II.11–II.13 | 本质表（肯定）、差异表（否定/接近中的缺乏）、程度表（比较） |
| 渐升层 | I.19、I.104–I.106、II.19–II.20 | 从特殊到中间公理再到最普遍公理，用排除法而非简单枚举 |
| 实验层 | II.10、II.36、II.52 | 从公理推出新实验，做交叉验证，再用于事功并迭代 |

### 3. 叙述装置

- **格言体（aphorism）**：短条编号，便于逐条检验与引用，本身即「可拆解、可组合」的方法单元。
- **比喻**：方尖碑（工具的必要）、蚂蚁/蜘蛛/蜜蜂（经验与理性的配比）、剧场（哲学体系如舞台幻象）。
- **对照**：旧逻辑 vs 新工具、预想自然 vs 解释自然、光的实验 vs 果实的实验。

## 二、诠释（Adler 第二步：核心命题，均已原文核验）

1. **人是自然的臣相**：「Man, as the minister and interpreter of nature, does and understands as much as his observations on the order of nature … permit him.」（I.1）
2. **工具必要**：「The unassisted hand and the understanding left to itself possess but little power.」（I.2）
3. **知识即力量**：「Knowledge and human power are synonymous … for nature is only subdued by submission.」（I.3）
4. **两条道路**：一条「hurries on rapidly from the senses and particulars to the most general axioms」，另一条「ascending continually and gradually」。（I.19）
5. **四假相**：「Four species of idols beset the human mind … Idols of the Tribe … of the Den … of the Market … of the Theatre.」（I.39）
6. **种族假相**：「man’s sense is falsely asserted to be the standard of things.」（I.41）
7. **洞穴假相**：各人有「his own individual den or cavern, which intercepts and corrupts the light of nature.」（I.42）
8. **市场假相**：「words are formed at the will of the generality … a wonderful obstruction to the mind.」（I.43）
9. **剧场假相**：哲学体系如「so many plays brought out and performed, creating fictitious and theatrical worlds.」（I.44）
10. **蚂蚁/蜘蛛/蜜蜂**：经验家如蚂蚁只收集，推理家如蜘蛛只织网，蜜蜂则「extracts matter … but works and fashions it by its own efforts.」（I.95）
11. **简单枚举不可靠**：「The induction which proceeds by simple enumeration is puerile … exposed to danger from one contradictory instance.」（I.105）
12. **排除法**：「should separate nature by proper rejections and exclusions, and then conclude for the affirmative, after collecting a sufficient number of negatives.」（I.105）
13. **检验公理**：要看公理是「only fitted … for the particular instances」还是「more extensive and general」。（I.106）
14. **三表**：本质/具有表、差异/缺乏表、程度/比较表。（II.11–II.13）
15. **第一次收获**：「the commencement of interpretation, or the first vintage.」（II.20）
16. **旧逻辑不足**：三段论只能固定错误，不能发现新知识。（I.11–I.14）
17. **希望与进步**：不因古人成就而绝望，也不因现有体系而止步。（I.108–I.109、I.129）
18. **解释自然**：与「预想自然」（anticipation of the mind）相对，是「interpretation of nature」。（序言）

## 三、评价（Adler 第三步）

**价值**
- 提供一套**可操作的归纳程序**：不是「多观察」，而是「清心—集例—三表—排除—渐升—实验」的完整流水线。
- 「四假相」是跨领域适用的**认知偏误检查表**，可用于研究、决策、产品与组织判断。
- 「三表 + 排除法 + 交叉实例」把「从经验到规律」拆成可核验步骤，避免从少数事例跳结论。
- 「知识即力量」「服从自然以支配自然」确立了近代科学「理解为了行动」的取向。
- 与《论衡》「效验」、《墨子》「三表」、《金字塔原理》「结构化」互补：分别给中国传统检验、论证与表达结构。

**边界**
- 本书是 1620 年的方法论纲领，带有时代局限（如对假相的分类、对形式的理解）；不能替代现代统计、因果推断与实验设计。
- 「征服自然」应中性化为「理解规律并据此行动」，不构成对自然的掠夺式开发或技术万能论。
- 炼金术、巫术与宗教引文只作历史语境，不输出伪科学或宗教主张。
- 「四假相」用于自检，不用于给人贴「偏见者」标签。

## 四、应用（Adler 第四步）

- **目标**：单一技能、仅本地、纳入 `distilled-books` 仓库。
- **建议定位**：`bacon-induction-method`（培根归纳法）
- **触发场景**：从经验中提炼规律、设计调研与实验、识别认知偏误、评估证据质量、把观察转成可检验假设、避免从个案跳结论。
- **预期产物**：RIA++ 六段 SKILL.md + test-prompts.json + 知识卡片 + INDEX + PUBLISH_REPORT。

## 五、阶段 0 待确认

沿用用户已确认的配置（单一技能 / 仅本地 / 纳入仓库），不再单独确认，直接进入阶段 1。
