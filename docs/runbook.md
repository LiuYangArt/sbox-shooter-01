# 运行手册

## 仓库根目录
`F:\SBoxProjects\project_01`

## 目的
这份 runbook 是为了让 agent 快速回答三个问题：
- 该改哪里
- 该怎么验证
- 出问题时去哪里看

## 主要工作区域
- Gameplay 代码：`Code\Gameplay\...`
- 场景资源：`Assets\scenes\...`
- 输入配置：`ProjectSettings\Input.config`
- 项目规则：`AGENTS.md`
- 方向与计划：`docs\...`

## 外部 s&box API 查询工具
位置在 `F:\CodeProjects\sbox\tools`。

常用命令：
- `python F:\CodeProjects\sbox\tools\update_sbox_schema.py update`
- `python F:\CodeProjects\sbox\tools\sbox_lookup.py stats`
- `python F:\CodeProjects\sbox\tools\sbox_lookup.py type Sandbox.Component --members`
- `python F:\CodeProjects\sbox\tools\sbox_lookup.py search weapon --assembly Sandbox.Engine`

在凭空猜 s&box API 前，先用这些工具确认。

## 验证梯度
根据改动类型，选择最小合适的验证层级。

### 仅文档改动
- 验证文件存在
- 验证引用路径存在
- 验证引用命令是否合理且便于检查

### 输入或配置改动
- 验证配置文件结构
- 验证 action 是否按预期存在
- 如果引入了新的 action 名称，要记录在当前任务或架构文档里

### Gameplay 代码改动
- 可用时先做 build 或 compile 检查
- 如可行，确认组件能在场景工作流中被看到并挂上
- 运行短时 smoke test
- 记录所有阻塞点路径或缺失的 editor 设置

## 证据要求
调试或验证时，优先留下 agent 后续可直接读取的证据：
- 精确文件路径
- 精确命令行
- 精确错误文本
- 如果问题是视觉类，补截图或录屏
- 如果场景挂法重要，写明 scene 或 object 名称

## Postmortem 触发条件
如果同一条实现路径失败超过一次，在 `docs\postmortems` 下补一份记录。
