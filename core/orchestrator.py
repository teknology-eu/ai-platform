from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Protocol

from agents.planner_agent import Plan, PlanStep, PlannerAgent
from agents.coder_agent import CoderAgent, CodeResult


class Agent(Protocol):
    name: str


@dataclass
class StepResult:
    step_id: str
    agent: str
    ok: bool
    output: Dict[str, Any]


@dataclass
class RunResult:
    goal: str
    plan: Plan
    results: List[StepResult]


class Orchestrator:
    """Coordinates multiple agents to achieve a goal.

    Current design:
    - PlannerAgent produces a Plan (list of PlanStep)
    - Orchestrator routes each step to the appropriate agent
    - Collects StepResult objects

    This is a minimal skeleton meant to be extended with:
    - tool execution
    - retries / error handling
    - memory / state
    - streaming logs
    """

    def __init__(
        self,
        planner: Optional[PlannerAgent] = None,
        coder: Optional[CoderAgent] = None,
    ) -> None:
        self.planner = planner or PlannerAgent()
        self.coder = coder or CoderAgent()

    def run(self, goal: str, context: Optional[Dict[str, Any]] = None) -> RunResult:
        context = context or {}
        plan = self.planner.plan(goal=goal, context=context)

        results: List[StepResult] = []
        for step in plan.steps:
            results.append(self._run_step(step, context=context))

        return RunResult(goal=goal, plan=plan, results=results)

    def _run_step(self, step: PlanStep, context: Dict[str, Any]) -> StepResult:
        if step.agent == self.planner.name:
            # For planner steps, we just echo the step as completed.
            return StepResult(
                step_id=step.id,
                agent=step.agent,
                ok=True,
                output={
                    "title": step.title,
                    "description": step.description,
                    "inputs": step.inputs or {},
                },
            )

        if step.agent == self.coder.name:
            res: CodeResult = self.coder.execute(task=step.description, context=step.inputs)
            return StepResult(
                step_id=step.id,
                agent=step.agent,
                ok=res.ok,
                output={"summary": res.summary, "details": res.details or {}},
            )

        return StepResult(
            step_id=step.id,
            agent=step.agent,
            ok=False,
            output={"error": f"Unknown agent: {step.agent}"},
        )
