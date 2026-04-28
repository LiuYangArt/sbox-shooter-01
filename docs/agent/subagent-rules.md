# Sub-agent Rules

## When To Use
只有用户明确要求 sub-agent、delegation 或 parallel agent work 时才使用子 agent。

适合委派：
- 代码库探索、架构盘点
- 日志、测试、截图、artifact 分析
- 文档或 API 调研
- 独立 review
- 明确文件边界下的并行实现

不适合委派：
- 主流程下一步被该结果直接阻塞
- 多个任务会改同一批文件
- 需求和验收标准还没定清楚

## Main Agent Responsibilities
- 主 agent 负责需求、设计、拆分、集成、最终验证和用户汇报。
- 子 agent 负责边界清晰、周期短、上下文噪音大的局部任务。

## Worker Prompt Checklist
每个 worker 任务都应写清：
- Goal
- Owned files or modules
- Forbidden areas
- Expected output
- Validation command
- 返回 changed files、verification result、risks
