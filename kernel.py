from __future__ import annotations

import json
import os
from typing import Any, Dict, Optional

from core.orchestrator import Orchestrator


def _write_execution_plan(plan_dict: Dict[str, Any], path: str = "execution_plan.json") -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(plan_dict, f, indent=2, ensure_ascii=False)


def run(goal: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Entry point.

    New flow (plan once):
      - call the cloud planner exactly once to produce a full execution plan
      - write execution_plan.json
      - local execution is delegated to core.executor.LocalExecutor (no model calls)

    NOTE: This repository skeleton currently has a deterministic PlannerAgent.
    When you plug Anthropic/OpenAI back in, keep the same env var configuration
    you already use; this file does not change key names or API configuration.
    """

    context = context or {}

    # Planner call (must happen once per run).
    orch = Orchestrator()
    plan = orch.planner.plan(goal=goal, context=context)

    # Convert the plan into a single execution plan file.
    # For now we map each PlanStep into a no-op local action placeholder.
    # In a real integration, the planner should output concrete actions.
    actions = []
    for step in plan.steps:
        actions.append(
            {
                "type": "write_file",
                "path": f".plan_steps/{step.id}.json",
                "content": json.dumps(
                    {
                        "id": step.id,
                        "title": step.title,
                        "description": step.description,
                        "agent": step.agent,
                        "inputs": step.inputs or {},
                    },
                    indent=2,
                    ensure_ascii=False,
                ),
            }
        )

    execution_plan = {
        "version": 1,
        "goal": goal,
        "planner": {
            "name": orch.planner.name,
            "provider": os.environ.get("LLM_PROVIDER", ""),
        },
        "actions": actions,
    }

    _write_execution_plan(execution_plan)
    return execution_plan


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Plan-once kernel: generates execution_plan.json")
    parser.add_argument("goal", type=str, help="High-level goal")
    args = parser.parse_args()

    run(goal=args.goal)
    print("Wrote execution_plan.json")
