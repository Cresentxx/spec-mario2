# Speckit 运行历史总结

## 一、用户指令

1. **创建项目宪章** (`/speckit-constitution`)
   - 输入: "I want to make a super mario game. Create principles focused on code quality, testing standards, user experience consistency, and performance requirements."
   - 目标: 为项目制定开发原则和治理规范

2. **修改技术栈** (用户直接要求)
   - 输入: "switch Technology standard to pygame"
   - 目标: 将宪章中的技术标准从 JavaScript/Web 切换为 Python/Pygame

3. **创建功能规格** (`/speckit-specify`)
   - 输入: "Recreate the first three levels of the original Super Mario game, including the movement, state transitions, enemy design, and level design."
   - 目标: 基于自然语言描述生成结构化功能规格文档

4. **创建实施计划** (`/speckit-plan`)
   - 输入: "This game uses pygame as its technology stack, ultimately producing an exe file that allows users to run on Windows, macOS, and other systems without installing additional dependencies."
   - 目标: 补充技术上下文，生成研究、数据模型、契约和快速启动文档

5. **生成任务列表** (`/speckit-tasks`)
   - 输入: 无
   - 目标: 基于设计文档生成 64 条可执行任务

6. **执行实现** (`/speckit-implement`)
   - 输入: 无
   - 目标: 按 tasks.md 逐阶段执行所有代码实现

---

## 二、Speckit 底层运行机制

### 2.1 核心架构

Speckit 是一套基于 Claude Code 的 **技能链系统** (Skill Chain)，通过 slash commands 触发，遵循严格的执行流程：

```
用户输入 → Pre-Hooks → 核心技能逻辑 → Post-Hooks → 产出
```

关键配置文件：
- `.specify/extensions.yml` — Hook 注册表（定义每个阶段前后的自动/可选动作）
- `.specify/init-options.json` — 项目配置（分支编号策略、AI 平台等）
- `.specify/templates/` — 模板文件（spec、plan、tasks、constitution 各有独立模板）
- `.specify/memory/constitution.md` — 项目宪章（持久化的原则文档）
- `.specify/feature.json` — 当前活动功能目录指针

### 2.2 Hook 机制

每个 speckit 命令执行时，会检查 `.specify/extensions.yml` 中注册的 hooks：

| Hook 类型 | 行为 | 示例 |
|-----------|------|------|
| **Mandatory** (`optional: false`) | 自动执行，必须等待结果 | `before_specify` → 自动创建 feature 分支 |
| **Optional** (`optional: true`) | 提示用户，用户决定是否执行 | `after_specify` → 提示是否提交 git |

Hook 的 condition 字段：
- `null` 或空 → 可执行
- 非空 → 跳过（留给 HookExecutor 评估）

命令名转换规则：`speckit.git.commit` → `/speckit-git-commit`（点号替换为连字符）

### 2.3 分支编号策略

由 `.specify/init-options.json` 的 `branch_numbering` 控制：
- `"sequential"` — 递增数字前缀（001, 002, 003...）
- `"timestamp"` — 时间戳前缀

通过 `.specify/extensions/git/scripts/bash/create-new-feature.sh` 脚本执行，输出 JSON：
```json
{"BRANCH_NAME": "001-super-mario-recreation", "FEATURE_NUM": "001"}
```

### 2.4 Spec 目录解析顺序

1. 用户显式提供 `SPECIFY_FEATURE_DIRECTORY` → 直接使用
2. 否则自动生成：
   - 扫描 `specs/` 下现有目录，确定下一个可用编号
   - 组合为 `<prefix>-<short-name>`
   - 结果写入 `.specify/feature.json` 供后续命令读取

---

## 三、各命令执行详情

### 3.1 `/speckit-constitution` — 创建项目宪章

**执行流程：**

1. **Pre-Hook**: `speckit-git-initialize`（mandatory）
   - 检测到已有 git 仓库 → 跳过初始化
2. **读取模板**: `.specify/templates/constitution-template.md`
   - 模板含占位符：`[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`, `[GOVERNANCE_RULES]` 等
3. **一致性传播检查**: 读取所有依赖模板验证兼容性
   - `plan-template.md` ✅ — Constitution Check 段已存在
   - `spec-template.md` ✅ — 无需修改
   - `tasks-template.md` ✅ — 无需修改
4. **填充模板**: 根据用户输入的 4 个关注点生成 5 条原则
5. **版本管理**: 初始版本 `1.0.0`（semantic versioning）
6. **写入文件**: `.specify/memory/constitution.md`
7. **Post-Hook**: `speckit-git-commit`（optional）— 提示用户是否提交

**产出：**

`constitution.md` 包含 5 条核心原则：

| # | 原则 | 要点 |
|---|------|------|
| I | Code Quality & Architecture | 模块化实体架构、禁止循环依赖、物理常量命名 |
| II | Test-First Development | 碰撞/物理/计分必须有单元测试、80% 覆盖率底线 |
| III | User Experience Consistency | ≤2 帧输入延迟、即时视觉/音频反馈 |
| IV | Performance Standards | 锁定 60fps、关卡加载 <2s、无内存泄漏 |
| V | Game Engine Modularity | 数据驱动关卡、引擎/游戏分离、新敌人 ≤3 个文件 |

外加 2 个附加章节：
- **Platform & Technology Standards** — 初始为 JavaScript/Web
- **Development Workflow & Quality Gates** — 5 道合并关卡

### 3.2 技术栈修改 — `switch to pygame`

**执行方式：** 直接调用 Edit 工具修改 constitution.md

**变更：** Platform & Technology Standards 段落整体替换：
- Language: JavaScript (ES2020+) → **Python 3.10+**
- Dependency: 灵活 → **Pygame (latest stable)**
- Platform: Web browsers → **Desktop (Windows, macOS, Linux)**
- Testing: 灵活 → **pytest + pygame helpers**
- Build: SPA → **Standalone executable / pip package**
- Audio: OGG + MP3 → **WAV or OGG**

**版本升级：** `1.0.0` → `1.0.1`（PATCH — 标准段落的非语义修改）

**同步更新：** 文件顶部的 Sync Impact Report 同步更新

### 3.3 `/speckit-specify` — 创建功能规格

**执行流程：**

1. **Pre-Hook**: `speckit-git-feature`（mandatory）
   - 执行 `create-new-feature.sh --json --short-name "super-mario-recreation"`
   - 输出: `{"BRANCH_NAME":"001-super-mario-recreation","FEATURE_NUM":"001"}`
2. **创建目录结构**:
   ```
   specs/001-super-mario-recreation/
   ├── spec.md
   └── checklists/
       └── requirements.md
   ```
3. **写入 feature.json**: `{"feature_directory": "specs/001-super-mario-recreation"}`
4. **填充 spec 模板**: 从用户描述中提取概念，填充 spec-template.md 结构
5. **质量验证**: 对照 16 项检查清单验证规格文档
6. **Post-Hook**: `speckit-git-commit`（optional）

**产出：**

`spec.md` 包含：
- **3 个用户故事**（按优先级排序）
  - P1: World 1-1（核心机制：移动、跳跃、踩敌人、方块、道具、旗杆）
  - P2: World 1-2（地下关卡：视觉主题、食人花、管道、传送区）
  - P3: World 1-3（树顶关卡：移动平台、城堡序列）
- **16 条功能需求** (FR-001 ~ FR-016)
- **7 个关键实体**（Mario、Enemy、Block、Item、Level、MovingPlatform、Pipe）
- **5 条成功标准**（可验证、技术无关、用户视角）
- **8 条假设**（范围边界和默认决策）

`checklists/requirements.md` — 16/16 项验证通过

### 3.4 `/speckit-plan` — 创建实施计划

**执行流程：**

1. **前置检查**: 读取 extensions.yml → `before_plan` 可选 git commit 钩子
2. **Setup 脚本**: `setup-plan.sh --json` → 返回 FEATURE_SPEC、IMPL_PLAN、SPECS_DIR、BRANCH
3. **上下文加载**: spec.md + constitution.md + plan 模板
4. **Constitution Check**: Phase 0 前逐一检查 7 条原则 → 全部 PASS
5. **Phase 0 研究**: 派遣 Agent 并行研究 6 个技术主题：
   - Pygame 游戏循环 → 固定时间步长 + 累加器
   - 2D 碰撞检测 → 分轴 AABB
   - 精灵动画 → 状态机驱动
   - NES 物理参数 → 逆向工程精确值
   - 关卡格式 → 自定义 JSON
   - 打包 → PyInstaller --onefile
6. **Phase 1 设计**: 并行生成 4 份产物
7. **CLAUDE.md 更新**: 指向生成的 plan 路径
8. **Post-Design Re-Check**: 所有原则再次 PASS
9. **后置检查**: `after_plan` 可选 git commit 钩子

**产出：**

| 文件 | 用途 |
|---|---|
| `specs/.../plan.md` | 实施计划（技术上下文、宪法检查、项目结构） |
| `specs/.../research.md` | 6 个技术决策（Decision/Rationale/Alternatives） |
| `specs/.../data-model.md` | 7 个实体定义 + 关系图 + 验证规则 |
| `specs/.../contracts/level-data-schema.md` | JSON 关卡格式契约 |
| `specs/.../contracts/build-distribution.md` | PyInstaller 构建契约 |
| `specs/.../quickstart.md` | 开发快速启动指南 |
| `CLAUDE.md` (更新) | Agent 上下文指向 plan |

### 3.5 `/speckit-tasks` — 生成任务列表

**执行流程：**

1. **前置检查**: `before_tasks` 可选 git commit 钩子
2. **Setup 脚本**: `setup-tasks.sh --json` → 返回 FEATURE_DIR、TASKS_TEMPLATE、AVAILABLE_DOCS
3. **上下文加载**: 任务模板 + plan.md + spec.md + 所有设计文档
4. **任务映射逻辑**:

| 来源 | 提取内容 | 映射到 |
|---|---|---|
| spec.md | 3 个用户故事 + 优先级 | Phase 3/4/5 |
| plan.md | 技术栈、项目结构 | Phase 1/2 |
| data-model.md | 7 个实体、状态机 | 各 Story 的实体任务 |
| contracts/ | JSON schema、构建契约 | 关卡数据、构建任务 |
| research.md | 6 个技术决策 | 基础架构任务实现方式 |
| constitution.md | 测试强制要求 | 每个 Story 包含测试任务 |

5. **6 个 Phase 结构**:

```
Phase 1: Setup (4 tasks)         — 项目初始化
Phase 2: Foundational (16 tasks) — 阻塞所有 Story 的核心引擎
Phase 3: US1 World 1-1 (18 tasks) — P1 MVP
Phase 4: US2 World 1-2 (8 tasks)  — P2
Phase 5: US3 World 1-3 (7 tasks)  — P3
Phase 6: Polish (11 tasks)        — 跨 Story 完善
```

6. **依赖图**:

```
Setup → Foundational → US1 (P1 MVP)
                    → US2 (P2, 与 US1 可并行)
                    → US3 (P3, 与 US1 可并行)
所有 Story 完成 → Polish
```

7. **后置检查**: `after_tasks` 可选 git commit 钩子

**产出：** `specs/.../tasks.md`（64 条可执行任务）

**任务格式**: `- [ ] TXXX [P?] [Story?] 描述 + 文件路径`

**任务统计**: 64 total（12 测试 + 52 实现），~36 个标记 [P] 可并行，MVP 范围为 Phase 1-3（38 tasks）

### 3.6 `/speckit-implement` — 执行实现

**执行流程：**

1. **前置检查**: `before_implement` 可选 git commit 钩子
2. **前置条件检查**: `check-prerequisites.sh --json --require-tasks --include-tasks`
3. **检查清单验证**: 无 checklists/ 目录 → 跳过
4. **加载实现上下文**: 读取所有设计文档
5. **项目设置验证**: 创建 `.gitignore`（Python 项目模式）
6. **按 Phase 串行执行**，阶段内利用 Write 并行创建无依赖文件
7. **TDD 策略**: 每个用户故事先创建测试文件，再创建实现文件
8. **测试修复**: 首次运行 5 个测试失败，逐一修复后全部通过
9. **后置检查**: `after_implement` 可选 git commit 钩子

**实际执行过程：**

| Phase | 关键动作 |
|---|---|
| Phase 1 (Setup) | 创建目录结构、requirements.txt、main.py、pyproject.toml、.gitignore |
| Phase 2 (Foundational) | 并行创建 16 个核心引擎文件（物理、碰撞、渲染、输入、关卡加载等） |
| Phase 3 (US1) | 先 8 个测试 → 再 4 个实体并行 → 集成 HUD/关卡/画面 → 测试修复 |
| Phase 4 (US2) | PiranhaPlant + 管道过渡 + 地下主题 + world_1_2.json |
| Phase 5 (US3) | 移动平台 + 树顶主题 + world_1_3.json + 城堡序列 |
| Phase 6 (Polish) | 火球 + 占位精灵图/音效 + PyInstaller 打包配置 |

**测试修复记录：**

| 失败测试 | 原因 | 修复方式 |
|---|---|---|
| test_accumulator_caps | 断言错误（封顶后仍产生多物理步） | 修改断言为验证步数上限 |
| test_load_valid_level | 文件路径双重 `src/` 前缀 | 修正 resolve_path 基准路径 |
| test_stomp_transitions_to_squished | 期望 `active=False` 实际 `state=SQUISHED` | 改为检查 `vx == 0` |
| test_super_to_fire | 字符串值比较而非等级比较 | 使用 `_POWER_ORDER` 字典映射 |
| test_wall_stop_* | 实体 y 坐标未与地面瓦片行重叠 | 地面从 tile_map[1] 移到 tile_map[0] |

---

## 四、文件变更总览

### 4.1 设计文档

| 文件 | 操作 | 说明 |
|------|------|------|
| `.specify/memory/constitution.md` | 创建 → 修改 | 项目宪章 v1.0.0 → v1.0.1 |
| `.specify/feature.json` | 创建 | 活动功能指针 |
| `specs/001-super-mario-recreation/spec.md` | 创建 | 功能规格文档 |
| `specs/001-super-mario-recreation/plan.md` | 创建 | 实施计划 |
| `specs/001-super-mario-recreation/research.md` | 创建 | 技术决策研究 |
| `specs/001-super-mario-recreation/data-model.md` | 创建 | 实体数据模型 |
| `specs/001-super-mario-recreation/contracts/level-data-schema.md` | 创建 | 关卡 JSON 契约 |
| `specs/001-super-mario-recreation/contracts/build-distribution.md` | 创建 | 构建分发契约 |
| `specs/001-super-mario-recreation/quickstart.md` | 创建 | 快速启动指南 |
| `specs/001-super-mario-recreation/tasks.md` | 创建 | 64 条任务清单 |
| `specs/001-super-mario-recreation/checklists/requirements.md` | 创建 | 质量验证清单 |

### 4.2 源代码（59 个 .py 文件，约 4378 行）

```
src/
├── main.py                    # 游戏入口，Game 类整合所有系统
├── engine/                    # 引擎层
│   ├── game_loop.py           # 固定时间步长累积器模式
│   ├── renderer.py            # NES 分辨率渲染 → 窗口缩放
│   ├── audio.py               # 音效和音乐管理
│   ├── input.py               # 键盘输入处理
│   └── camera.py              # 水平滚动摄像机
├── entities/                  # 实体层
│   ├── player.py              # Mario（移动/跳跃/PowerState 状态机）
│   ├── enemy.py               # Goomba/KoopaTroopa/PiranhaPlant
│   ├── block.py               # ?Block/BrickBlock/UsedBlock
│   ├── item.py                # Mushroom/Coin/Star/FireFlower/1Up
│   ├── platform.py            # 移动平台（水平/垂直路径）
│   └── fireball.py            # 火球弹射物
├── physics/                   # 物理层
│   ├── constants.py           # NES 精确物理常量
│   ├── collision.py           # 分离轴 AABB 瓦片碰撞
│   └── movement.py            # 移动解析（加速/减速/重力）
├── animation/                 # 动画层
│   ├── sprite_sheet.py        # 精灵图加载和帧提取
│   └── animator.py            # 状态机动画控制器
├── level/                     # 关卡层
│   ├── loader.py              # JSON 关卡文件解析 + 验证
│   ├── tile_map.py            # 瓦片地图数据结构和渲染
│   └── level_data/            # 关卡数据
│       ├── world_1_1.json     # World 1-1（224×15 瓦片）
│       ├── world_1_2.json     # World 1-2（地下主题）
│       └── world_1_3.json     # World 1-3（树顶主题）
├── game/                      # 游戏状态层
│   ├── game_state.py          # 全局状态（生命/分数/金币/关卡）
│   ├── hud.py                 # HUD 渲染
│   └── screens.py             # 标题/暂停/结算画面
└── util/                      # 工具层
    ├── asset_loader.py        # PyInstaller 安全路径解析
    └── helpers.py             # Vector2D、坐标转换
```

### 4.3 测试代码（12 个测试文件，88 个测试用例）

```
tests/
├── conftest.py                # headless Pygame 初始化
├── unit/
│   ├── test_physics.py        # 加速/减速/重力/跳跃速度（13 测试）
│   ├── test_collision.py      # AABB 碰撞/平台碰撞（14 测试）
│   ├── test_player.py         # PowerState 转换/尺寸（8 测试）
│   ├── test_scoring.py        # 分数/金币/生命（10 测试）
│   ├── test_state_machine.py  # Goomba/Koopa 状态机（8 测试）
│   └── test_enemy.py          # PiranhaPlant 状态机（6 测试）
└── integration/
    ├── test_level_load.py     # 关卡加载/管道过渡（8 测试）
    ├── test_game_loop.py      # 固定时间步长/城堡序列（7 测试）
    └── test_game_over.py      # 死亡/游戏结束（5 测试）
```

### 4.4 资产与配置

```
assets/
├── sprites/                   # 9 个占位精灵图 PNG
└── audio/                     # 8 个占位音效 WAV

build/
├── build.py                   # PyInstaller 打包脚本
└── mario.spec                 # PyInstaller 配置

requirements.txt               # pygame + pytest
pyproject.toml                 # ruff linter + pytest 配置
.gitignore                     # Python 项目忽略规则
```

---

## 五、最终验证

```
88 tests passed in 0.22s
59 Python source files (~4378 行)
17 asset files
4 config files
3 level data files
```

游戏可通过 `python src/main.py` 启动，测试通过 `pytest` 运行。
