# Agent Debug Rules

## Goal
让调试过程可观察、可重复、可追溯，避免 agent 依赖口头描述反复试错。

## Rules
- 先复现，再猜原因。记录精确命令、输入、scene、对象名、路由或操作步骤。
- 先收集机器可读证据：日志、异常栈、截图、录屏、导出物、状态 dump、测试输出。
- 开发阶段默认 let it crash。不要用 broad try/catch、silent fallback、默认数据或模糊日志掩盖失败。
- 如果必须 catch，补足上下文后重新抛出；只有明确恢复策略时才允许吞掉错误。
- 所有调试产物放到 `artifacts/` 下的稳定位置，优先：
  - `artifacts/logs/`
  - `artifacts/screenshots/`
  - `artifacts/reports/`
- 修复后运行最小必要验证，并在最终汇报里给出命令、结果和产物路径。
- 同一路径第二次修复仍失败，必须补 postmortem。

## s&box Project Notes
- 涉及场景挂接时，写明 `Assets/scenes/...` 的具体 scene 路径和 object 名称。
- 涉及输入问题时，同时记录 `ProjectSettings/Input.config` 中的 action 名称和受影响设备。
- 涉及 API 不确定性时，先用 `$sbox-api` 取证，不要凭空猜 Sandbox 类型或成员。
