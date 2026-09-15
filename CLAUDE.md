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

# Deploy (tuls.me)
ssh -i ~/.ssh/alexis root@51.15.225.121
cd /opt/yals && git pull && systemctl restart yals
```

## Règles du jeu

Règles complètes (unités, fusion, combat, économie, arbres, couleurs joueurs, protocole WebSocket) : `docs/game-rules.md`.
