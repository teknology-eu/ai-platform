from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Protocol


@dataclass
class AgentInput:
    """Input standard per un agente.

    Attributes:
        task: descrizione del task da eseguire.
        context: contesto testuale (es. output precedenti, requisiti).
        metadata: dizionario libero per passare info strutturate.
    """

    task: str
    context: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class AgentOutput:
    """Output standard per un agente.

    Attributes:
        text: output testuale principale.
        data: output strutturato (es. piano, patch, ecc.).
        next_actions: suggerimenti per l'orchestratore (routing, tool, ecc.).
    """

    text: str = ""
    data: Dict[str, Any] = field(default_factory=dict)
    next_actions: List[Dict[str, Any]] = field(default_factory=list)


class BaseAgent(Protocol):
    """Interfaccia base per un agente."""

    name: str

    def run(self, agent_input: AgentInput) -> AgentOutput:
        ...
