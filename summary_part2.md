# Speckit 运行总结 (Part 2)

## 用户指令

### 指令 1: `/speckit-plan`

**用户输入**:
> "This game uses pygame as its technology stack, ultimately producing an exe file that allows users to run on Windows, macOS, and other systems without installing additional dependencies."

用户提供了技术栈信息（pygame）和分发方式（独立可执行文件），作为 plan 生成阶段的上下文补充。

### 指令 2: `/speckit-tasks`

**用户输入**: 无（空输入）

基于已有的 plan 和设计文档直接生成任务列表。

---

## Speckit-Plan 运行细节

### 前置检查

1. **读取 `.specify/extensions.yml`** — 检查 `hooks.before_plan` 钩子
2. 发现 `speckit.git.commit` 钩子（`optional: true`），因为可选所以仅输出提示，不自动执行

### Setup 脚本

```bash
bash .specify/scripts/bash/setup-plan.sh --json
```

返回 JSON:
```json
{
  "FEATURE_SPEC": "D:/CC/.../specs/001-super-mario-recreation/spec.md",
  "IMPL_PLAN": "D:/CC/.../specs/001-super-mario-recreation/plan.md",
  "SPECS_DIR": "D:/CC/.../specs/001-super-mario-recreation",
  "BRANCH": "001-super-mario-recreation",
  "HAS_GIT": "true"
}
```

脚本还会将 plan 模板从 `.specify/templates/plan-template.md` 复制到目标路径。

### 上下文加载

读取三份核心文档：
- **spec.md** — 功能规格（3个用户故事、功能需求、验收场景）
- **constitution.md** — 项目宪法（7条原则 + 技术标准 + 工作流门禁）
- **plan.md** — 空白 plan 模板（待填充）

### Constitution Check（宪法检查）

在 Phase 0 研究之前，逐一检查 7 条原则：

| 原则 | 结果 |
|---|---|
| I. 代码质量与架构 | PASS — 模块化实体架构，命名常量 |
| II. 测试驱动开发 | PASS — pytest 已选定 |
| III. 用户体验一致性 | PASS — 固定时间步长 |
| IV. 性能标准 | PASS — 60fps 目标 |
| V. 游戏引擎模块化 | PASS — JSON 关卡数据，数据驱动 |
| 平台与技术标准 | PASS — Python 3.10+, Pygame |
| 开发工作流 | PASS — 约定式提交 |

**Gate Result: PASS** — 无违规。

### Phase 0: 研究

**方法**: 派遣 Agent（subagent_type=general-purpose）并行研究 6 个技术主题：

1. Pygame 平台游戏循环架构 → 固定时间步长 + 累加器模式
2. 2D 平台碰撞检测 → 分轴 AABB 碰撞检测
3. 精灵动画系统 → 状态机驱动动画
4. NES 精确物理参数 → 逆向工程值（像素/帧）
5. 关卡数据格式 → 自定义 JSON
6. PyInstaller 打包 → --onefile 模式 + sys._MEIPASS

**产出**: `research.md`（6个决策，每个含 Decision/Rationale/Alternatives）

### Phase 1: 设计

并行生成 4 份产物：

| 产物 | 路径 | 内容 |
|---|---|---|
| data-model.md | specs/.../data-model.md | 7个实体定义（Mario, Enemy, Block, Item, Level, Platform, Game State）+ 关系图 + 验证规则 |
| level-data-schema.md | specs/.../contracts/ | JSON 关卡格式契约（schema、字段定义、验证规则） |
| build-distribution.md | specs/.../contracts/ | PyInstaller 构建契约（输入/输出、资源路径解析、可执行文件行为） |
| quickstart.md | specs/.../quickstart.md | 开发快速启动指南（环境搭建、运行、测试、构建） |

### CLAUDE.md 更新

将 `<!-- SPECKIT START -->...<!-- SPECKIT END -->` 之间的内容更新为指向生成的 plan 文件：
```
`specs/001-super-mario-recreation/plan.md`
```

### Post-Design Constitution Re-Check

设计完成后重新评估所有原则 → 全部 PASS。

### 后置检查

读取 `hooks.after_plan` → 可选 git commit 钩子，仅提示。

---

## Speckit-Tasks 运行细节

### 前置检查

1. 读取 `.specify/extensions.yml` → `hooks.before_tasks` → 可选 git commit 钩子
2. 运行 `setup-tasks.sh --json` 获取:

```json
{
  "FEATURE_DIR": "D:/CC/.../specs/001-super-mario-recreation",
  "AVAILABLE_DOCS": ["research.md", "data-model.md", "contracts/", "quickstart.md"],
  "TASKS_TEMPLATE": "D:/CC/.../.specify/templates/tasks-template.md"
}
```

### 上下文加载

读取任务模板 + plan.md + spec.md（data-model、research、contracts 已在上下文中）。

### 任务生成逻辑

**组织原则**: 按用户故事（User Story）分组，而非按技术层分组。

从各文档中提取信息映射到任务：

| 来源 | 提取内容 | 映射到 |
|---|---|---|
| spec.md | 3个用户故事 + 优先级 (P1/P2/P3) | Phase 3/4/5 |
| plan.md | 技术栈、项目结构、目录树 | Phase 1/2 |
| data-model.md | 7个实体、状态机、验证规则 | 各 Story 的实体任务 |
| contracts/ | JSON schema、构建契约 | 关卡数据任务、构建任务 |
| research.md | 6个技术决策 | 基础架构任务的具体实现方式 |
| constitution.md | 测试强制要求 | 每个Story包含测试任务 |

### 6个Phase结构

```
Phase 1: Setup (4 tasks)        — 项目初始化
Phase 2: Foundational (16 tasks) — 阻塞所有Story的核心引擎
Phase 3: US1 World 1-1 (18 tasks) — P1 MVP
Phase 4: US2 World 1-2 (8 tasks)  — P2
Phase 5: US3 World 1-3 (7 tasks)  — P3
Phase 6: Polish (11 tasks)        — 跨Story完善
```

### 任务格式

每条任务严格遵循: `- [ ] TXXX [P?] [Story?] 描述 + 文件路径`

- `[P]` = 可并行（不同文件、无依赖）
- `[US1/US2/US3]` = 所属用户故事
- 必须包含具体文件路径

### 依赖图

```
Setup → Foundational → US1 (P1 MVP)
                    → US2 (P2, 与US1可并行)
                    → US3 (P3, 与US1可并行)
所有Story完成 → Polish
```

### 后置检查

`hooks.after_tasks` → 可选 git commit 钩子。

---

## 产出总览

### Speckit-Plan 产出

| 文件 | 用途 |
|---|---|
| `specs/.../plan.md` | 实施计划（技术上下文、宪法检查、项目结构） |
| `specs/.../research.md` | 6个技术决策研究 |
| `specs/.../data-model.md` | 7个实体数据模型 |
| `specs/.../contracts/level-data-schema.md` | 关卡JSON格式契约 |
| `specs/.../contracts/build-distribution.md` | 构建分发契约 |
| `specs/.../quickstart.md` | 开发快速启动 |
| `CLAUDE.md` (更新) | Agent上下文指向plan |

### Speckit-Tasks 产出

| 文件 | 用途 |
|---|---|
| `specs/.../tasks.md` | 64条可执行任务清单 |

### 任务统计

- **总计**: 64 tasks（12 测试 + 52 实现）
- **可并行任务**: ~36 个标记了 [P]
- **MVP 范围**: Phase 1-3（38 tasks）即可交付可玩的 World 1-1
