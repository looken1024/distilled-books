# distilled-books

把公版经典蒸馏成可执行 opencode skill 的本地知识库。当前收录 12 本/部，涵盖战略、执行、组织、治理、识人、沟通谈判与逆向思维，全部产物基于本地真实全文，不含凭记忆生成的摘录。

## 目录结构

```
distilled-books/
├── README.md                 # 本文件：目录与产物说明
├── .gitignore                # 忽略下载中间 HTML、Python 缓存等
├── books/                    # 每本书的完整蒸馏流水线产物（12 本）
│   └── <书名-作者>/
│       ├── BOOK_OVERVIEW.md  # 阶段 0：Adler 四步法整书理解 + 核心命题
│       ├── candidates/       # 阶段 1：五路并行提取的候选池
│       │   ├── frameworks.md       # 可复用决策框架
│       │   ├── principles.md       # 可迁移原则 + 反例边界
│       │   ├── cases.md            # 论证性案例与类比
│       │   ├── counterexamples.md  # 失败模式与认知偏误
│       │   └── terms.md            # 核心术语定义与出处
│       ├── VERIFICATION.md   # 阶段 1.5：三重验证 V1/V2/V3 统计与结论
│       ├── rejected/         # 被拒与降级的条目及理由（不进骨架）
│       │   └── terms-downgrade.md
│       ├── <skill-slug>/     # 阶段 2：最终技能
│       │   ├── SKILL.md      # RIA++ 六段：R / I / A1 / A2 / E / B
│       │   └── test-prompts.json  # 阶段 4：10 条压测（应调用/诱饵/边界）
│       ├── INDEX.md          # 全书产物索引 + 引用图 + 跨链校验表
│       ├── PUBLISH_REPORT.md # 阶段 5.0：内容预检（主题分类与合规适配）
│       └── source/           # 原始语料：分章/分篇文本、全文、manifest、提取脚本
└── knowledge-base/           # 跨书知识卡片库
    ├── cards/                # L1 原子卡片（每书一目录，含可证伪声明）
    │   └── <书名-作者>/
    │       ├── card-<slug>.md
    │       └── _index.md
    ├── topics/               # 按主题聚合（卡片清单 + 主题内共识 + 待跨书比对）
    │   ├── 战略决策.md
    │   ├── 沟通谈判.md
    │   ├── 治理与关系.md
    │   ├── 目标执行.md
    │   └── 组织与忠诚.md
    └── synthesis/            # 跨书待验证假设（可证伪口径 + 验证建议 + 状态）
        └── 待验证假设.md
```

## 单本书的阅读顺序

想快速了解一本书，按以下顺序看：

1. `BOOK_OVERVIEW.md` — 整书骨架与核心命题（含逐字原文锚点）
2. `<skill-slug>/SKILL.md` — 最终可执行框架（先看 R 段原文锚点，再看 I 段公式）
3. `VERIFICATION.md` — 哪些候选被保留、拒绝或降级，以及为什么
4. `candidates/` — 需要更多案例/反例/术语时再查
5. `INDEX.md` — 核对产物完整性与相对链接

## 技能清单

| 书 | 技能 slug | 定位 |
|----|-----------|------|
| 三国演义 | `sanguo-strategy-decision` | 弱者翻盘：错位定位 / 枢纽杠杆 / 阶段闸门 / 人心对齐 |
| 西游记 | `xiyouji-quest-execution` | 长期目标执行：立心 / 清单 / 组队 / 辨伪 / 借力 / 审计 |
| 水浒传 | `shuihu-organization-loyalty` | 组织与忠诚：合法性 / 先定人 / 异议退出 / 忠诚校验 |
| 红楼梦 | `hongloumeng-governance-relations` | 治理与关系：周期位势 / 五弊 / 影子结构 / 裁量留面 |
| 孙子兵法 | `sunzi-strategy-decision` | 庙算 / 全胜 / 先胜 / 任势避实 / 先知 / 慎战 |
| 论持久战 | `protracted-strategy-decision` | 长期竞争七因子：诊断 / 分期 / 交换 / 局部优势 / 能动性 / 门槛 / 组织 |
| 战国策 | `persuasion-negotiation` | 说服谈判：利益定位 / 名实 framing / 类比举证 / 约束 / 退出 / 时机 |
| 韩非子 | `institution-power-design` | 制度治理：立规 / 核验 / 授权 / 激励 / 预警 / 迭代 |
| 人物志 | `talent-assessment` | 识人用人：多源观察 / 优势盲区 / 岗位匹配 / 偏差排查 / 情境验证 |
| 道德经 | `reversal-strategy` | 逆向柔性战略：反转识别 / 柔性穿透 / 不争定位 / 最小干预 / 知止 / 慎终 |
| 贞观政要 | `governance-feedback` | 治理反馈：兼听 / 在场权 / 听而能改 / 信息保真 / 问责 / 复盘克终 |
| 穷查理宝典 | `munger-rational-decision` | 理性决策：模型格栅 / 两轨分析 / 逆向证伪 / 误判清单 / 激励·能力圈 / 复盘结账 |

## 使用方法

1. 把 `books/<书名>/<skill-slug>/` 复制到 `~/.agents/skills/`（仓库中已安装一份）。
2. 重启 opencode，新技能才会进入 available skills 列表。
3. 触发方式：直接用自然语言描述场景，例如「我们是个小团队，怎么和头部厂商竞争」，对应技能会自动匹配 triggers。
4. 每个技能的 `test-prompts.json` 含 10 条压测，其中边界用例明确拒绝越界请求（政治立场、操控欺诈、危险操作、专业资质替代等）。

## 蒸馏流水线

仓颉蒸馏长红版：阶段 0（整书理解）→ 阶段 1（五路并行提取）→ 阶段 1.5（三重验证 V1 语义 / V2 归因 / V3 整合）→ 阶段 2（RIA++ 六段技能）→ 阶段 2.5（知识卡片）→ 阶段 4（压测）→ 阶段 5.0（内容预检）。

质量红线：基于本地真实全文、引用逐字准确且每段 ≤150 字、节次归因一致、单一技能、仅本地不发布。涉及政治、权谋、相术等语境的著作一律做中性化抽象，只保留可跨领域迁移的方法论骨架，不输出立场或危险操作。

## 来源

全部取自公版全文（5000言、识典古籍、公开文献源），逐书落盘在 `books/<书名>/source/`，可追溯到分章文本与 `manifest.json`。
