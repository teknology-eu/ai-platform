from __future__ import annotations

import json
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


class ExecutionPlanError(RuntimeError):
    pass


@dataclass
class ActionResult:
    index: int
    type: str
    ok: bool
    stdout: str = ""
    stderr: str = ""
    exit_code: Optional[int] = None
    path: Optional[str] = None


class LocalExecutor:
    """Executes an execution plan locally without any model calls.

    Supported actions:
      - write_file: {path, content}
      - read_file: {path}
      - run_shell: {command, cwd?}

    The plan file format is expected to be:
      {
        "version": 1,
        "goal": "...",
        "actions": [ {"type": "write_file", ...}, ... ]
      }
    """

    def __init__(self, workspace_root: Optional[str] = None) -> None:
        self.workspace_root = Path(workspace_root or os.getcwd()).resolve()

    def load_plan(self, plan_path: str = "execution_plan.json") -> Dict[str, Any]:
        p = (self.workspace_root / plan_path).resolve()
        if not p.exists():
            raise ExecutionPlanError(f"Plan file not found: {p}")
        with p.open("r", encoding="utf-8") as f:
            return json.load(f)

    def run(self, plan_path: str = "execution_plan.json") -> List[ActionResult]:
        plan = self.load_plan(plan_path=plan_path)
        actions = plan.get("actions")
        if not isinstance(actions, list):
            raise ExecutionPlanError("Invalid plan: missing 'actions' list")

        results: List[ActionResult] = []
        for i, action in enumerate(actions):
            results.append(self._execute_one(i, action))
            if not results[-1].ok:
                break
        return results

    def _execute_one(self, index: int, action: Dict[str, Any]) -> ActionResult:
        if not isinstance(action, dict):
            return ActionResult(index=index, type="unknown", ok=False, stderr="Action is not an object")

        a_type = action.get("type")
        if a_type == "write_file":
            return self._write_file(index, action)
        if a_type == "read_file":
            return self._read_file(index, action)
        if a_type == "run_shell":
            return self._run_shell(index, action)

        return ActionResult(index=index, type=str(a_type), ok=False, stderr=f"Unsupported action type: {a_type}")

    def _safe_resolve_path(self, raw_path: str) -> Path:
        if not raw_path or not isinstance(raw_path, str):
            raise ExecutionPlanError("Invalid or missing 'path'")

        # Resolve against workspace root and prevent path traversal outside workspace.
        p = (self.workspace_root / raw_path).resolve()
        if self.workspace_root not in p.parents and p != self.workspace_root:
            raise ExecutionPlanError(f"Refusing to access path outside workspace: {raw_path}")
        return p

    def _write_file(self, index: int, action: Dict[str, Any]) -> ActionResult:
        try:
            path = self._safe_resolve_path(action.get("path"))
            content = action.get("content", "")
            if not isinstance(content, str):
                raise ExecutionPlanError("write_file.content must be a string")

            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            return ActionResult(index=index, type="write_file", ok=True, path=str(path))
        except Exception as e:
            return ActionResult(index=index, type="write_file", ok=False, stderr=str(e), path=str(action.get("path")))

    def _read_file(self, index: int, action: Dict[str, Any]) -> ActionResult:
        try:
            path = self._safe_resolve_path(action.get("path"))
            if not path.exists():
                raise ExecutionPlanError(f"File not found: {path}")
            data = path.read_text(encoding="utf-8")
            return ActionResult(index=index, type="read_file", ok=True, stdout=data, path=str(path))
        except Exception as e:
            return ActionResult(index=index, type="read_file", ok=False, stderr=str(e), path=str(action.get("path")))

    def _run_shell(self, index: int, action: Dict[str, Any]) -> ActionResult:
        try:
            cmd = action.get("command")
            if not cmd or not isinstance(cmd, str):
                raise ExecutionPlanError("run_shell.command must be a string")

            cwd_raw = action.get("cwd")
            cwd = self.workspace_root
            if cwd_raw is not None:
                cwd = self._safe_resolve_path(cwd_raw)

            completed = subprocess.run(
                cmd,
                shell=True,
                cwd=str(cwd),
                capture_output=True,
                text=True,
                env=os.environ.copy(),
            )
            ok = completed.returncode == 0
            return ActionResult(
                index=index,
                type="run_shell",
                ok=ok,
                stdout=completed.stdout,
                stderr=completed.stderr,
                exit_code=completed.returncode,
            )
        except Exception as e:
            return ActionResult(index=index, type="run_shell", ok=False, stderr=str(e))
