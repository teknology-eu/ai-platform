# AI Agents Orchestrator (Python) — Skeleton

Questo repository contiene una struttura iniziale (minimale) per un orchestratore di agenti AI in Python.

## Nuovo flusso: Plan una volta, esegui in locale

Obiettivo: **ridurre al minimo le chiamate ai modelli cloud**.

### 1) Planning (una sola chiamata al modello)
- `kernel.py` è l'entrypoint.
- Per ogni esecuzione, il planner (Anthropic/OpenAI quando integrato) viene chiamato **una sola volta**.
- Il risultato del planning viene serializzato nel workspace come `execution_plan.json`.

### 2) Esecuzione (solo locale, zero chiamate LLM)
- `core/executor.py` contiene `LocalExecutor`.
- `LocalExecutor` legge `execution_plan.json` ed esegue in locale le azioni:
  - `write_file`
  - `read_file`
  - `run_shell`

Nessuna ulteriore chiamata a modelli cloud avviene durante l'esecuzione.

## Struttura

- `agents/`
  - `planner_agent.py`
    - `PlannerAgent`: genera un `Plan` a partire da un obiettivo (goal).
    - `Plan` / `PlanStep`: dataclass per rappresentare un piano strutturato e i suoi step.
  - `coder_agent.py`
    - `CoderAgent`: esecutore dei task di implementazione (attualmente placeholder/no-op).
    - `CodeResult`: risultato strutturato dell'esecuzione.

- `core/`
  - `orchestrator.py`
    - `Orchestrator`: coordina gli agenti (skeleton).
  - `executor.py`
    - `LocalExecutor`: esegue un piano già materializzato (`execution_plan.json`) senza LLM.

- `kernel.py`
  - genera `execution_plan.json` (planning una volta)

## Esempio d'uso

1) Genera il piano:
- `python kernel.py "Il mio obiettivo"`

2) Esegui il piano localmente:
- `python -c "from core.executor import LocalExecutor; print(LocalExecutor().run())"`

## Note

- La configurazione di chiavi/API esistenti non viene modificata: `kernel.py` non rinomina variabili d'ambiente né cambia il modo in cui vengono lette.
- Questo repository resta uno skeleton: l'integrazione reale con Anthropic/OpenAI può essere collegata al planner mantenendo invariata la configurazione attuale.
