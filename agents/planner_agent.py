from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass
class PlanStep:
    """A single step in a plan produced by the PlannerAgent."""

    id: str
    title: str
    description: str
    agent: str = "coder"  # default executor
    inputs: Optional[Dict[str, Any]] = None


@dataclass
class Plan:
    """A structured plan containing ordered steps."""

    goal: str
    steps: List[PlanStep]


class PlannerAgent:
    """Creates a structured plan from a high-level goal.

    This is intentionally minimal: later you can plug in an LLM, tools, memory, etc.
    """

    name = "planner"

    def plan(self, goal: str, context: Optional[Dict[str, Any]] = None) -> Plan:
        context = context or {}

        # Minimal deterministic plan template.
        steps = [
            PlanStep(
                id="step_1",
                title="Analyze goal",
                description="Understand requirements, constraints, and expected outputs.",
                agent="planner",
                inputs={"goal": goal, "context": context},
            ),
            PlanStep(
                id="step_2",
                title="Implement changes",
                description="Apply code changes in the workspace according to the plan.",
                agent="coder",
                inputs={"goal": goal},
            ),
            PlanStep(
                id="step_3",
                title="Summarize",
                description="Provide a concise summary of what was changed and why.",
                agent="planner",
                inputs={"goal": goal},
            ),
        ]

        return Plan(goal=goal, steps=steps)
