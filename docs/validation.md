# Validation

## Unified Entry
项目统一验证入口：

```powershell
python tools/verify.py
```

常用模式：

```powershell
python tools/verify.py --docs-only
python tools/verify.py --skip-build
python tools/verify.py --report artifacts/reports/verify-latest.json
```

## What It Checks
- 关键文档和目录是否存在
- 关键配置和工程文件是否存在
- `docs/agent/*.md` 和 `AGENTS.md` 引用链是否完整
- 可用时执行 `dotnet build project_01.slnx`

## Expected Artifacts
- 默认报告：`artifacts/reports/verify-latest.json`
- 其它调试日志：`artifacts/logs/`
- 截图或关键帧：`artifacts/screenshots/`
