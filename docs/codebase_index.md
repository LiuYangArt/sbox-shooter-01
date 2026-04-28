# Codebase Index

## Purpose
这份索引面向 agent 和后续开发者，目标是快速回答四个问题：
- 当前仓库里已经有什么
- 主要入口文件在哪里
- 哪些目录是源码，哪些是配置或生成物
- 做不同类型的改动时应该先看哪里

## Current State
当前项目仍处于早期骨架阶段。

已存在：
- 项目级规则与 workflow 文档
- s&box 运行时代码工程和 editor 工程
- 一个最小场景
- 输入与碰撞配置
- 初步架构文档，重点覆盖共享武器系统方向

尚未形成完整 gameplay slice：
- `Code\Gameplay\...` 目录还没有正式落地
- 当前 `Code\MyComponent.cs` 仍是模板级最小组件
- 当前 `Editor\MyEditorMenu.cs` 仍是模板级 editor 菜单示例

## Top-Level Map
- `AGENTS.md`
  - 项目规则、开发约束、验证方式、何时使用 `$sbox-api`
- `docs\`
  - 项目文档主目录，含方向、runbook、任务计划、架构和 postmortem
- `Code\`
  - s&box runtime C# 代码工程
- `Editor\`
  - s&box editor 扩展 C# 代码工程
- `Assets\`
  - 场景和资源目录
- `ProjectSettings\`
  - 输入、碰撞等项目配置
- `Libraries\`
  - 外部库或依赖预留目录
- `Localization\`
  - 本地化目录
- `.sbox\`, `.vs\`, `Code\obj\`, `Editor\obj\`
  - 本地缓存或生成物，通常不是功能改动入口

## Key Files
- `AGENTS.md`
  - 先读这个。定义了当前项目的工作方式、验证要求、combat 架构方向、输入策略，以及 `$sbox-api` 的使用边界。
- `docs\project_direction.md`
  - 产品目标和 MVP 范围。用来判断“这个改动是不是当前切片该做的”。
- `docs\runbook.md`
  - 快速运行/验证入口。适合做任务前的环境和验证路径确认。
- `docs\task_plan.md`
  - 当前阶段任务拆解和推进顺序。
- `docs\architecture\shared_weapon_system.md`
  - 当前最重要的 gameplay 架构文档，说明共享 weapon / projectile / mount 方向。
- `project_01.sbproj`
  - s&box 项目文件。
- `project_01.slnx`
  - 解决方案入口。
- `ProjectSettings\Input.config`
  - 输入 action 配置。凡是输入相关改动，都应同步检查这里。
- `ProjectSettings\Collision.config`
  - 碰撞层与相关配置。
- `Assets\scenes\minimal.scene`
  - 当前可见的最小场景入口。
- `Code\project_01.csproj`
  - runtime 代码工程。
- `Editor\project_01.editor.csproj`
  - editor 代码工程。
- `Code\MyComponent.cs`
  - 当前唯一 runtime 示例组件；说明仓库还处于模板期。
- `Editor\MyEditorMenu.cs`
  - 当前唯一 editor 示例入口。

## Directory Guidance

### `Code\`
当前是 runtime C# 代码根目录。

已有：
- `Assembly.cs`
- `MyComponent.cs`
- `Properties\launchSettings.json`
- `project_01.csproj`

预期后续主要扩展位置：
- `Code\Gameplay\Combat\...`
- `Code\Gameplay\Player\...`
- `Code\Gameplay\Enemy\...`
- `Code\Gameplay\Weapons\...`
- `Code\Gameplay\Projectiles\...`
- `Code\Gameplay\Camera\...`

说明：这些 `Gameplay` 子目录是项目方向上的推荐落点，不代表当前已经存在。

### `Editor\`
用于 editor 菜单、检查工具、辅助挂接等编辑器侧扩展。

当前只有模板示例：
- `MyEditorMenu.cs`

除非任务明确涉及 editor tooling，否则大多数 gameplay 工作不应优先改这里。

### `Assets\`
当前主要能确认的内容：
- `Assets\scenes\minimal.scene`
- `Assets\scenes\minimal.scene_c`

如果后续需要做 smoke test、玩家挂接、敌人摆放、weapon mount 验证，场景证据优先从这里收集。

### `ProjectSettings\`
关键配置入口：
- `Input.config`
- `Collision.config`

输入相关任务必须关注这里，因为项目已明确要求 keyboard/mouse 和 Xbox 双优先，不接受只做键鼠映射。

### `docs\`
当前已存在：
- `docs\project_direction.md`
- `docs\runbook.md`
- `docs\task_plan.md`
- `docs\architecture\shared_weapon_system.md`
- `docs\postmortems\`

建议用途：
- 产品边界看 `project_direction.md`
- 操作/验证入口看 `runbook.md`
- 实施顺序看 `task_plan.md`
- 共享系统设计看 `architecture\shared_weapon_system.md`
- 重复失败的修复记录写入 `postmortems\`

## External Dependency: s&box API Lookup
项目外部但强相关的 API 工具根目录：
- `F:\CodeProjects\sbox`

优先入口：
- `python C:\Users\LiuYang\.codex\skills\sbox-api\scripts\run_sbox_api.py stats`
- `python C:\Users\LiuYang\.codex\skills\sbox-api\scripts\run_sbox_api.py type Sandbox.Component --members`
- `python C:\Users\LiuYang\.codex\skills\sbox-api\scripts\run_sbox_api.py member OnUpdate`
- `python C:\Users\LiuYang\.codex\skills\sbox-api\scripts\run_sbox_api.py refresh`

什么时候先用它：
- 不确定某个 Sandbox type/member 是否真实存在
- 不确定 projectile / physics / camera / input / lifecycle hook 的准确命名
- 在写 gameplay C# 前需要先拿到 API 证据
- 在 review 时需要确认代码没有凭空发明 s&box API

## Change Routing
- 改产品范围、切片目标、优先级：先看 `docs\project_direction.md` 和 `docs\task_plan.md`
- 改 gameplay 架构：先看 `docs\architecture\shared_weapon_system.md`
- 改运行时逻辑：主要看 `Code\...`
- 改编辑器工具：主要看 `Editor\...`
- 改输入映射：看 `ProjectSettings\Input.config`
- 改场景挂接或 smoke test：看 `Assets\scenes\...`
- 改流程规则：看 `AGENTS.md`
- 查 s&box API 是否存在：先用 `$sbox-api`

## Verification Pointers
- 文档改动：检查文件存在、路径正确、命令可执行或至少合理
- 输入配置改动：检查 `ProjectSettings\Input.config`
- Gameplay 代码改动：优先做 build/compile 检查，再做场景挂接和短时 smoke test
- 如果同一路径连续失败超过一次：在 `docs\postmortems\` 下补记录

## Generated And Low-Signal Paths
这些路径通常不应作为主要阅读入口，也不应在普通功能任务中手改：
- `.vs\`
- `.sbox\`
- `Code\obj\`
- `Editor\obj\`
- `*.scene_c`

## Suggested Reading Order For New Agents
1. `AGENTS.md`
2. `docs\project_direction.md`
3. `docs\runbook.md`
4. `docs\task_plan.md`
5. `docs\architecture\shared_weapon_system.md`
6. 再按任务进入 `Code\`, `Assets\`, `ProjectSettings\` 对应区域
