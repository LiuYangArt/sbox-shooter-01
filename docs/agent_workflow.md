# Agent Workflow

## Reading Order
1. `AGENTS.md`
2. `docs/codebase_index.md`
3. `docs/project_direction.md`
4. `docs/runbook.md`
5. `docs/task_plan.md`
6. `docs/architecture/shared_weapon_system.md`

## Default Work Loop
1. 先搜索，再按需读取片段。
2. 如果 gameplay API 不确定，先用 `$sbox-api` 取证。
3. 复用现有模式，做最小充分修改。
4. 用 `python tools/verify.py` 跑最小必要验证。
5. 如果产生日志、截图、报告，写入 `artifacts/` 并在最终回复给出路径。
6. 同一路径第二次修复仍失败，补 `docs/postmortems/...`，模板见 `docs/agent/postmortem-template.md`。

## Delegation Boundary
子 agent 规则见 `docs/agent/subagent-rules.md`。
默认不启用子 agent；只有用户明确授权时才拆分。
