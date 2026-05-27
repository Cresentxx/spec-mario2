# Speckit 运行历史总结 (Part 1)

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
- `"timestamp"` — 时间戳前缀（20260527-143022）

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

---

## 四、文件变更总览

| 文件 | 操作 | 说明 |
|------|------|------|
| `.specify/memory/constitution.md` | 创建 → 修改 | 项目宪章 v1.0.0 → v1.0.1 |
| `.specify/feature.json` | 创建 | 活动功能指针 |
| `specs/001-super-mario-recreation/spec.md` | 创建 | 功能规格文档 |
| `specs/001-super-mario-recreation/checklists/requirements.md` | 创建 | 质量验证清单 |
