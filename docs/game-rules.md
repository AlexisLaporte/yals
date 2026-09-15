# Règles du jeu (Slay)

## Units
| Type | Force | Coût | Entretien | Achat |
|------|-------|------|-----------|-------|
| Peasant | 1 | 10g | 2g | direct |
| Spearman | 2 | - | 6g | fusion |
| Knight | 3 | - | 18g | fusion |
| Baron | 4 | - | 54g | fusion |
| Castle | 2 | 15g | 0g | direct |

## Fusion (somme des forces)
- 1+1=2 → Spearman
- 1+2=3 → Knight
- 2+2=4 ou 1+3=4 → Baron

## Combat
- Attaquant doit être **strictement plus fort** que défense
- Défense = unité + adjacents du même territoire + capitale (1) + château (2)

## Économie
- Revenu : 1 or/hex sans arbre
- Territoire 2+ hexes → capitale automatique (stocke l'or)
- Faillite (pas assez d'or pour entretien) → unités meurent

## Mouvement
- Illimité dans son territoire
- Une action offensive/tour (attaque ou couper arbre)

## Arbres
- Bloquent le revenu
- Tombes → arbres au tour suivant
- Pin : pousse avec 2+ voisins pins
- Palmier : côte + 1 voisin palmier

## Couleurs joueurs (pastel)
| ID | Nom | Couleur |
|----|-----|---------|
| 0 | Rose | #F0A8A8 |
| 1 | Sky | #A8C8F0 |
| 2 | Mint | #B8E0B0 |
| 3 | Sunny | #F0E8A8 |
| 4 | Lavender | #D8B8E8 |
| 5 | Peach | #F0C8A8 |

## API WebSocket
Messages reçus : `state`, `new_game`, `turn_start`, `action`, `game_over`
Messages envoyés : `ping`
