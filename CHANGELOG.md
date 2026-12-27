# Changelog

## [1.1.0] - 2026-10

### 进化方向

对照课程原文档、60 页课件 PDF 与子文档「朱莉：第二课作业指南」补齐缺口：
新增**作业评审能力**（课程的 100 分评分表），新增**确定性字数校验脚本**，
修正示例中超出作业字数上限的问题，并把课件里有、v1.0.0 里没有的要点补进知识库。

### 新增

- `scripts/story_check.py` — 识别 8 步、统计核心字数（140–240）、Step 1 ≤30 字、每步句数、篇幅均匀度、笼统表述、「然后」类连接词、Step 2 / Step 5 用词重合
- `subflows/homework-review-subflow.md` — 作业评审子流程（脚本量化 → 10 项取证 → Want/Need 判定 → 打分 → Top 3），Step 1/2/8 只提问不代写
- `templates/homework-review-template.md` — C1–C8 + N1–N2 评分档位、及格判定、10 项提交前自检清单
- `examples/homework-review-example.md` — 问题稿评审示范（脚本输出为实测结果）

### 修正

- `examples/homework-200words-example.md` — 原骨架实测 333 字、Step 1 为 43 字，超出作业 140–240 字与 ≤30 字的要求；已压缩到 240 字，Step 1 为 23 字，脚本 PASS

### 补充

- `frameworks/story-principles.md` — IP 三维度、人为什么爱听故事、媒介演变、AI 时代三理由、A/B 对照法（52 赫兹鲸）、理论源头（亚里士多德六要素、McKee 价值转向、Egri「X 导致 Y」、John Yorke 公式）、三钩子的形态优先级
- `frameworks/story-five-questions.md` — 欲望化身课程例、目标三层分工、Want vs Need 对照表（含判定标准与参考片）、阻碍三层课程例
- `frameworks/story-structures.md` — Yorke 公式对照、不归点三幕实例、三幕式来源、Freytag 金字塔、**结构对齐表**（6 种结构 × 6 个本质节点）
- `frameworks/form-adaptation.md` — 9 种形态的最适配工具、按原作依赖度分类、短剧题材风向与市场规模（标注需核实）
- `frameworks/character-archetype.md` — 海报读故事练习（用五问读一张图）、下节课「12 + 7」原型索引
- `subflows/harmon8-write-subflow.md` — 每步产出要求对齐作业指南的「怎么做 / 常见误区」；Step 4 校验接入脚本；定稿时提示 10 项自检
- `SKILL.md` — 版本 1.1.0；新增入口 F（作业评审）、路由、铁律 8（数字用脚本算）、scripts 索引、与 `story-to-screen` 的分工与下游衔接；补充版权声明

#### 架构变化

```
v1.0.0: SKILL.md → frameworks(5) + templates(4) + subflows(4) + examples(3)
v1.1.0: SKILL.md → frameworks(5) + templates(5) + subflows(5) + examples(4) + scripts(1)
```

**文件总数:** 18 → 22（+4 新文件；修改 9 个。注：v1.0.0 记录的「17」未计入 CHANGELOG 自身之外的全部文件，实际压缩包为 18 个）

---

## [1.0.0] - 2026-10

### 进化方向

首次发布：把「AI 时代的故事策划与 IP 立魂」方法论固化为可复用的 skill，
覆盖「故事五问体检 → 结构选型 → Harmon 8 步写作 → 自查升华 → 形态适配 → 角色原型打磨」全链路。

---

### 变更类型

#### 新增主控入口

- **新增文件:** `SKILL.md`
- **核心内容:** 触发条件、7 阶段工作流、路由逻辑、7 条铁律、四类文件索引表、架构全景图、完整演示。

#### 新增 frameworks（知识库）

- **新增文件:** `frameworks/story-principles.md` — 故事定义、三要素、三钩子、两问句、三种驱动力、ABCD 公式、1/2/3 维 IP 模型。
- **新增文件:** `frameworks/story-five-questions.md` — 故事五问 Q1–Q5 完整拆解与判定标准。
- **新增文件:** `frameworks/story-structures.md` — 六种叙事结构、五结构同源、结构选型表、学习顺序。
- **新增文件:** `frameworks/character-archetype.md` — 角色故事感三层、剪影测试、考古证据、Jung 12 原型。
- **新增文件:** `frameworks/form-adaptation.md` — 9 种应用形态适配与选择决策树。

#### 新增 templates（输出模板）

- **新增文件:** `templates/harmon8-story-template.md`
- **新增文件:** `templates/five-questions-check-template.md`
- **新增文件:** `templates/story-plan-output-template.md`
- **新增文件:** `templates/screenplay-analysis-template.md`

#### 新增 subflows（子工作流）

- **新增文件:** `subflows/harmon8-write-subflow.md`
- **新增文件:** `subflows/structure-selection-subflow.md`
- **新增文件:** `subflows/ai-cocreation-subflow.md`
- **新增文件:** `subflows/screenplay-analysis-subflow.md`

#### 新增 examples（示例）

- **新增文件:** `examples/harmon8-full-example.md`
- **新增文件:** `examples/homework-200words-example.md`
- **新增文件:** `examples/screenplay-analysis-example.md`

#### 架构变化

```
v1.0.0 架构（新建）:
SKILL.md → frameworks(5) + templates(4) + subflows(4) + examples(3)
```

**文件总数:** 0 → 17（+17 个新文件，含 SKILL.md 与 CHANGELOG.md）
**修改文件数:** 0 个（首次发布）

---

### 说明

- 版本号仅在本文件的所属 `SKILL.md` frontmatter 中维护，子文件不带独立版本号。
- 方法论经重新组织与表述，示例均为自建原创。
