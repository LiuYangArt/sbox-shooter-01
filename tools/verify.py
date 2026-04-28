from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DEFAULT_REPORT = ROOT / 'artifacts' / 'reports' / 'verify-latest.json'

REQUIRED_PATHS = [
    'AGENTS.md',
    'docs/codebase_index.md',
    'docs/project_direction.md',
    'docs/runbook.md',
    'docs/task_plan.md',
    'docs/validation.md',
    'docs/agent_workflow.md',
    'docs/agent/debug-rules.md',
    'docs/agent/postmortem-template.md',
    'docs/agent/subagent-rules.md',
    'docs/architecture/shared_weapon_system.md',
    'ProjectSettings/Input.config',
    'ProjectSettings/Collision.config',
    'Assets/scenes/minimal.scene',
    'project_01.sbproj',
    'project_01.slnx',
    'Code/project_01.csproj',
    'Editor/project_01.editor.csproj',
]


def ensure_artifact_dirs() -> None:
    for rel in ['artifacts/logs', 'artifacts/screenshots', 'artifacts/reports']:
        (ROOT / rel).mkdir(parents=True, exist_ok=True)


def check_required_paths() -> list[dict]:
    results = []
    for rel in REQUIRED_PATHS:
        path = ROOT / rel
        results.append({
            'kind': 'path',
            'path': rel,
            'ok': path.exists(),
            'detail': 'exists' if path.exists() else 'missing',
        })
    return results


def check_agents_references() -> list[dict]:
    agents = (ROOT / 'AGENTS.md').read_text(encoding='utf-8')
    required_refs = [
        'docs/agent/debug-rules.md',
        'docs/agent/postmortem-template.md',
        'docs/agent/subagent-rules.md',
        'python tools/verify.py',
        'artifacts/logs/',
        'artifacts/screenshots/',
        'artifacts/reports/',
    ]
    return [{
        'kind': 'agents-ref',
        'path': ref,
        'ok': ref in agents,
        'detail': 'referenced' if ref in agents else 'missing reference',
    } for ref in required_refs]


def run_build() -> dict:
    dotnet = shutil.which('dotnet')
    if not dotnet:
        return {
            'kind': 'build',
            'ok': False,
            'skipped': True,
            'detail': 'dotnet not found in PATH',
            'command': 'dotnet build project_01.slnx',
        }

    cmd = [dotnet, 'build', 'project_01.slnx']
    completed = subprocess.run(
        cmd,
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding='utf-8',
        errors='replace',
    )
    log_path = ROOT / 'artifacts' / 'logs' / 'dotnet-build.log'
    log_path.write_text(
        (completed.stdout or '') + '\n\n[stderr]\n' + (completed.stderr or ''),
        encoding='utf-8'
    )
    return {
        'kind': 'build',
        'ok': completed.returncode == 0,
        'skipped': False,
        'detail': f'exit code {completed.returncode}',
        'command': 'dotnet build project_01.slnx',
        'log_path': str(log_path.relative_to(ROOT)).replace('\\', '/'),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description='Minimal agent-native verification entrypoint.')
    parser.add_argument('--docs-only', action='store_true', help='Only validate docs and required paths.')
    parser.add_argument('--skip-build', action='store_true', help='Skip dotnet build even if available.')
    parser.add_argument('--report', default=str(DEFAULT_REPORT), help='Path to JSON report.')
    args = parser.parse_args()

    ensure_artifact_dirs()

    checks = []
    checks.extend(check_required_paths())
    checks.extend(check_agents_references())

    if not args.docs_only and not args.skip_build:
        checks.append(run_build())

    failed = [c for c in checks if not c.get('ok') and not c.get('skipped', False)]
    skipped = [c for c in checks if c.get('skipped', False)]

    report = {
        'timestamp': datetime.now(timezone.utc).isoformat(),
        'project_root': str(ROOT),
        'ok': not failed,
        'failed_count': len(failed),
        'skipped_count': len(skipped),
        'checks': checks,
    }

    report_path = Path(args.report)
    if not report_path.is_absolute():
        report_path = ROOT / report_path
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')

    print(f'Verification report: {report_path}')
    print(f"Overall status: {'PASS' if report['ok'] else 'FAIL'}")
    print(f"Failed: {len(failed)}, Skipped: {len(skipped)}")
    return 0 if report['ok'] else 1


if __name__ == '__main__':
    sys.exit(main())
