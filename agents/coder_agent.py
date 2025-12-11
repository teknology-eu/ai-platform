from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional


@dataclass
class CodeResult:
    """Result of a coding/execution step.

    In later iterations this can include diffs, test results, logs, etc.
    """

    ok: bool
    summary: str
    details: Optional[Dict[str, Any]] = None


class CoderAgent:
    """Executes implementation tasks.

    For now it only returns a placeholder result. In future it can:
    - write/modify files
    - run tests/linters
    - call tools (git, docker, etc.)
    """

    name = "coder"

    def execute(self, task: str, context: Optional[Dict[str, Any]] = None) -> CodeResult:
        context = context or {}
        return CodeResult(
            ok=True,
            summary="CoderAgent placeholder executed task (no-op).",
            details={"task": task, "context": context},
        )
