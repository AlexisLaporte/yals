# YALS — Yet Another Slay

Clone du jeu de stratégie hexagonal Slay. Un joueur peut être contrôlé par un agent Claude (LLM AI, `server/ai/`).

## Stack

- Backend : Python, FastAPI, WebSocket, uvicorn (`server/main.py`, port 7000)
- Frontend : Vanilla JS, Ionic Framework, Canvas API, Chart.js (`client/`)
- IA : Anthropic Claude API (agent LLM)
- DB : SQLite (parties sauvegardées)

## Commands

```bash
# Dev local
cd server && python main.py          # http://localhost:7000

# Deploy : automatique au push sur master (.github/workflows/deploy.yml),
# hôte et utilisateur dans les variables du dépôt DEPLOY_HOST et DEPLOY_USER
```

## Règles du jeu

Règles complètes (unités, fusion, combat, économie, arbres, couleurs joueurs, protocole WebSocket) : `docs/game-rules.md`.
