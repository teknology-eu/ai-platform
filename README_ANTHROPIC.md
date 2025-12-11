# Orchestratore di Agenti (Ambiente di Test)

Questo repository contiene un progetto di **orchestrazione di agenti** pensato per essere costruito e testato in un ambiente Linux, con supporto a componenti infrastrutturali come **Docker**, **docker-compose** e (opzionalmente) **Nginx**.

## Obiettivo
- Fornire una base per creare un **orchestratore** che coordini più agenti/servizi.
- Permettere l’esecuzione riproducibile in locale tramite container.
- Preparare l’infrastruttura necessaria (servizi, networking, reverse proxy) per scenari di test.

## Componenti previsti
- **Orchestratore**: servizio centrale che gestisce workflow, routing delle richieste e stato.
- **Agenti**: servizi separati (container) che eseguono task specifici.
- **Infrastruttura**: configurazioni per Docker/docker-compose e, se necessario, Nginx come reverse proxy.

## Avvio (placeholder)
Quando saranno presenti i file di configurazione, l’avvio tipico sarà:
- `docker compose up --build`

## Note
Questo README è intenzionalmente breve: la documentazione dettagliata (architettura, API, configurazioni e procedure operative) verrà aggiunta insieme all’implementazione dei servizi.
