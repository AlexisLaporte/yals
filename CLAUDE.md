# YALS - Yet Another Slay

Clone du jeu de stratégie hexagonal Slay avec IA agentique (Claude).

## Stack

- **Backend**: Python, FastAPI, WebSocket, uvicorn
- **Frontend**: Vanilla JS, Ionic Framework, Canvas API, Chart.js
- **AI**: Anthropic Claude API (agents LLM)
- **DB**: SQLite (parties sauvegardées)

## Architecture

```
server/
  main.py              # Entry point (uvicorn port 7000)
  web/server.py        # FastAPI app, WebSocket, API routes
  game/
    orchestrator.py    # Game loop, turn management
    state.py           # GameState, player/hex data
    board.py           # Hex grid logic
    mapgen.py          # Procedural map generation
    rules.py           # Combat, movement, economy rules
    units.py           # Unit types + merge rules
    controllers/       # Player controllers (human, classic_ai, llm_ai)
    history/           # Snapshot/replay system
  ai/
    agent.py           # Claude agent for LLM AI players
    tools.py           # Agent tools (move, buy, end_turn)

client/
  game.html            # Main game page (Ionic app)
  index.html           # Landing page
  rules.html           # Game rules
  style.css            # Theme (pastel colors, dark mode)
  js/
    app.js             # Main app logic, socket events
    board.js           # Canvas hex rendering
    ui.js              # UI state, modals, controls
    human.js           # Human player input handling
    graph.js           # Stats chart (Chart.js)
    websocket.js       # WebSocket client
```

## Commands

```bash
# Dev local
cd server && python main.py          # http://localhost:7000

# Deploy (tuls.me)
ssh -i ~/.ssh/alexis root@51.15.225.121
cd /opt/yals && git pull && systemctl restart yals
```

## Game Rules (Slay)

### Units
| Type | Force | Coût | Entretien | Achat |
|------|-------|------|-----------|-------|
| Peasant | 1 | 10g | 2g | direct |
| Spearman | 2 | - | 6g | fusion |
| Knight | 3 | - | 18g | fusion |
| Baron | 4 | - | 54g | fusion |
| Castle | 2 | 15g | 0g | direct |

### Fusion (somme des forces)
- 1+1=2 → Spearman
- 1+2=3 → Knight
- 2+2=4 ou 1+3=4 → Baron

### Combat
- Attaquant doit être **strictement plus fort** que défense
- Défense = unité + adjacents du même territoire + capitale (1) + château (2)

### Économie
- Revenu: 1 or/hex sans arbre
- Territoire 2+ hexes → capitale automatique (stocke l'or)
- Faillite (pas assez d'or pour entretien) → unités meurent

### Mouvement
- Illimité dans son territoire
- **Une action offensive/tour** (attaque ou couper arbre)

### Arbres
- Bloquent le revenu
- Tombes → arbres au tour suivant
- Pin: pousse avec 2+ voisins pins
- Palmier: côte + 1 voisin palmier

## Conventions

### Couleurs joueurs (pastel)
| ID | Nom | Couleur |
|----|-----|---------|
| 0 | Rose | #F0A8A8 |
| 1 | Sky | #A8C8F0 |
| 2 | Mint | #B8E0B0 |
| 3 | Sunny | #F0E8A8 |
| 4 | Lavender | #D8B8E8 |
| 5 | Peach | #F0C8A8 |

### API WebSocket
Messages reçus: `state`, `new_game`, `turn_start`, `action`, `game_over`
Messages envoyés: `ping`
