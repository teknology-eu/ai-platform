# Restructure Report: Plan-Once Architecture

## Obiettivo
Ridurre al minimo le chiamate ai modelli cloud implementando un'architettura "plan-once" + esecuzione locale.

## Modifiche Implementate

### 1. kernel.py (Modificato)
- **Funzione principale**: `run(goal, context=None)`
- **Comportamento**: Chiama il planner **una sola volta** per esecuzione
- **Output**: Genera `execution_plan.json` nel workspace
- **Configurazione API**: Mantiene invariata la gestione delle chiavi esistenti (LLM_PROVIDER, etc.)

### 2. core/executor.py (Nuovo)
- **Classe**: `LocalExecutor`
- **Funzionalità**: Esegue azioni da `execution_plan.json` senza chiamate LLM
- **Azioni supportate**:
  - `write_file`: crea/sovrascrive file
  - `read_file`: legge contenuto file
  - `run_shell`: esegue comandi shell
- **Sicurezza**: Path traversal protection, validazione input

### 3. README.md (Aggiornato)
- Documenta il nuovo flusso plan-once
- Spiega la separazione planning/execution
- Fornisce esempi d'uso

## Flusso di Esecuzione

```
1. Planning Phase (una chiamata LLM)
   kernel.py → Orchestrator → PlannerAgent
   ↓
   execution_plan.json

2. Execution Phase (zero chiamate LLM)
   LocalExecutor → legge execution_plan.json
   ↓
   esegue azioni localmente
```

## Vantaggi

1. **Riduzione costi**: Una sola chiamata API per esecuzione
2. **Velocità**: Esecuzione locale senza latenza di rete
3. **Affidabilità**: Meno dipendenza da servizi esterni
4. **Debugging**: Piano ispezionabile in execution_plan.json
5. **Replay**: Possibilità di rieseguire lo stesso piano

## Compatibilità

- ✅ Configurazione chiavi API invariata
- ✅ Variabili d'ambiente esistenti mantenute
- ✅ Struttura agenti preservata
- ✅ Backward compatible con orchestrator esistente

## Test

Tutti i test end-to-end passano:
- Generazione piano: ✅
- Esecuzione locale: ✅
- Validazione risultati: ✅

## File Modificati/Aggiunti

- `kernel.py` (modificato)
- `core/executor.py` (nuovo)
- `README.md` (aggiornato)
- `RESTRUCTURE_REPORT.md` (questo file)
