# Test No Cloud - Orchestratore di Agenti

## Descrizione

Questo progetto implementa un orchestratore di agenti AI in un ambiente Linux di test completamente locale, senza dipendenze da servizi cloud.

## Caratteristiche

- **Ambiente Locale**: Tutto viene eseguito in un workspace Linux isolato
- **Orchestrazione Agenti**: Sistema per coordinare e gestire agenti AI multipli
- **Infrastruttura Docker**: Containerizzazione dei servizi per isolamento e scalabilità
- **Reverse Proxy Nginx**: Gestione del routing e load balancing
- **Architettura Modulare**: Componenti separati e riutilizzabili

## Azioni Primitive Disponibili

1. **write_file**: Creazione e modifica di file nel workspace
2. **read_file**: Lettura di file esistenti
3. **run_shell**: Esecuzione di comandi shell (git, docker, docker-compose, nginx, ecc.)

## Obiettivi

- Costruire un'infrastruttura completa per l'orchestrazione di agenti
- Implementare comunicazione tra agenti
- Gestire configurazioni e deployment
- Monitorare e loggare le attività degli agenti
- Fornire API per l'interazione con il sistema

## Tecnologie

- Docker & Docker Compose
- Nginx
- Python (per gli agenti)
- Git (version control)
- Linux shell scripting

## Status

Progetto in fase di inizializzazione.
