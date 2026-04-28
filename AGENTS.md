# F:\SBoxProjects\project_01 Agent 指南

## 项目目标
- 在 s&box 中制作一个 3D 渲染、2D 操作的横板魂斗罗风垂直切片 demo。
- 开发模式以 AI-first 为主：agent 应尽量能自主观察、运行、验证和迭代，减少依赖人工解释。

## 产品方向
- 镜头：固定侧视角，3D 渲染，玩法限制在 2D 平面。
- 输入：键盘鼠标和 Xbox 手柄都必须是一等支持。
- 战斗：玩家和敌人共用同一套武器系统。
- 装备模型：角色通过 socket 或 mount 挂武器，武器再驱动 projectile 或命中逻辑。
- 范围原则：优先做出可玩的垂直切片，不要一开始扩成大而全。

## 当前垂直切片目标
- 一个可玩的角色，支持跑、跳、瞄准、开火。
- 一条玩家和敌人共用的武器链路。
- 至少两把可切换武器。
- 至少一种 projectile 武器；若 API 适配明确，再补一种 hit-scan 或 burst 变体。
- 至少一种敌人原型，复用同一套受伤和武器契约。
- 一张短流程测试关卡，包含出生、战斗段和失败状态。

## 早期非目标
- 不做大而全内容管线。
- 除非用户明确要求，否则不做多人联机。
- 不做与当前 gameplay 垂直切片无关的大范围重构。
- 不做隐藏运行时错误的 fallback 式容错。

## 工作方式
- 先搜索，再按需读取相关文件或片段。
- 写 gameplay C# 代码前，只要类型/成员不确定、API 命名模糊，或特性可能依赖引擎支持（如 projectile、hit-scan、physics、camera、input、component 生命周期），优先先用 `$sbox-api` 确认。
- `$sbox-api` 是默认入口：用于确认 Sandbox 类型/成员是否真实存在、刷新本地 schema、以及在写或审 gameplay 代码前拿到精确 API 证据。
- 优先复用项目内已有模式；若当前没有，就引入最小且清晰、后续可扩展的结构。
- 架构或工作流变化后，要同步更新文档。

## 代码结构规则
- 优先用 Component 组合，而不是深继承。
- 玩家特有逻辑要和可复用战斗逻辑分开。
- 共享战斗逻辑应放在中性的 gameplay 命名空间下，不要塞进 player 或 enemy 目录。
- 武器定义和 projectile 定义在可行时应尽量数据驱动。
- 玩家和敌人应尽量共用 damage、faction、weapon mount、ammo、fire-control 等核心概念。

## 错误处理
- 开发阶段默认 let-it-crash。
- 不要吞异常。
- 如果必须 catch，除非用户明确要求容错，否则要补上下文后重新抛出。

## 验证
- 在声称完成前，先运行最小但有意义的验证。
- 若只是文档改动，至少验证文件存在、引用路径存在，以及相关命令是否便宜且可检查。
- 若是 gameplay 代码，优先做：编译/构建检查、场景挂接验证、输入映射验证、以及可用时的短时运行 smoke test。
- 如果有验证没跑，要明确说明跳过了什么、为什么跳过。

## 启动与常用命令
- 仓库根目录：`F:\SBoxProjects\project_01`
- s&box API 工具根目录：`F:\CodeProjects\sbox`
- 首选 s&box API skill 入口：
  - `python C:\Users\LiuYang\.codex\skills\sbox-api\scripts\run_sbox_api.py stats`
  - `python C:\Users\LiuYang\.codex\skills\sbox-api\scripts\run_sbox_api.py type Sandbox.Component --members`
  - `python C:\Users\LiuYang\.codex\skills\sbox-api\scripts\run_sbox_api.py member OnUpdate`
  - `python C:\Users\LiuYang\.codex\skills\sbox-api\scripts\run_sbox_api.py search projectile --assembly Sandbox.Engine`
- 需要时刷新 API schema：
  - `python C:\Users\LiuYang\.codex\skills\sbox-api\scripts\run_sbox_api.py refresh`
- 如果 skill wrapper 本身需要排查，可退回原始工具：
  - `python F:\CodeProjects\sbox\tools\update_sbox_schema.py update`
  - `python F:\CodeProjects\sbox\tools\sbox_lookup.py stats`
  - `python F:\CodeProjects\sbox\tools\sbox_lookup.py type Sandbox.Component --members`
  - `python F:\CodeProjects\sbox\tools\sbox_lookup.py member OnUpdate`
- 本地源码搜索：
  - `rg -n "Weapon|Projectile|Damage|Health|Camera" Code Assets`

## 文件与目录约定
- Gameplay 代码：`Code\Gameplay\...`
- 项目文档：`docs\...`
- 架构说明：`docs\architecture\...`
- Postmortem：`docs\postmortems\YYYY-MM-DD-short-title.md`


## Agent 闭环入口
- 统一验证入口：`python tools/verify.py`
- 仅文档/规则检查：`python tools/verify.py --docs-only`
- 跳过构建：`python tools/verify.py --skip-build`
- 调试规则：`docs/agent/debug-rules.md`
- Postmortem 模板：`docs/agent/postmortem-template.md`
- 子 agent 规则：`docs/agent/subagent-rules.md`
- Agent 工作流：`docs/agent_workflow.md`
- 验证说明：`docs/validation.md`

## Artifacts 目录约定
- 日志：`artifacts/logs/`
- 截图或关键帧：`artifacts/screenshots/`
- 验证报告与结构化结果：`artifacts/reports/`

## 产物约定
- 若某个流程产生截图、录屏、导出配置、生成报告等，必须写到明确路径，并在最终回复里给出该路径。
- 优先使用项目内固定目录：`artifacts/logs/`、`artifacts/screenshots/`、`artifacts/reports/`。
- 能产出机器可读结果时，优先机器可读。
- 不要把运行证据只埋在口头描述里。

## Postmortem 规则
- 如果同一个 bug 或同一条受阻实现路径经过一次修复后仍然失败，再来第二轮时就要补 postmortem。
- Postmortem 默认使用模板：`docs/agent/postmortem-template.md`。
- Postmortem 需要记录：症状、根因、错误假设、修复方式、验证结果、后续排查入口。

## 输入策略
- 从第一版开始就保持键鼠和 Xbox 映射对齐。
- 不要做只能键盘操作的切片。
- 优先用明确的 gameplay action 名称，不要直接散落设备级判断。

## 战斗架构方向
- 使用共享战斗栈：
  - `FactionComponent`
  - `HealthComponent`
  - `DamageReceiver` 或等价契约
  - `WeaponMountComponent`
  - `WeaponComponent`
  - `AmmoComponent`（如需要）
  - `ProjectileComponent`
- Character 持有 mount point。
- Mount point 持有已装备武器引用。
- Weapon 负责射速、弹药规则、散布、枪口 origin，以及生成的 projectile 或命中逻辑。
- Projectile 负责飞行、命中检测、伤害应用、生命周期和 VFX hook。

## Windows 编辑说明
- 文档和配置更新优先使用确定性写入。
- 非 trivial 脚本优先 Python，而不是 PowerShell。
- `__pycache__` 不进版本控制。
