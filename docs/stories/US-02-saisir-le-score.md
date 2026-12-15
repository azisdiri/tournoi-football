# US-02 — Saisir le score d'un match

En tant qu'arbitre, je veux saisir le score d'un match que j'ai arbitré, à la fin du match,
afin que le classement soit calculé sans tableau tenu à la main.

**Exigences liées :** REQ-F-01a, RM-21, RM-22

## Exemples
Situation de départ : poule 1 (A, B, C, D), le jour du match est le 5 décembre 2026. Matchs : P1-A-B, P1-A-D (arbitre 1 et arbitre 3, le 5 décembre), P1-C-D (arbitre 2, le 5 décembre, **déjà saisi 1–0**), P1-A-C (arbitre 1, le 12 décembre), P1-B-D (arbitre 1, le 4 décembre).

| #  | Situation et événement | Résultat attendu | Règle | Code HTTP |
|----|------------------------|------------------|-------|-----------|
| 1  | Arbitre 1 saisit 2–1 pour P1-A-B | Résultat enregistré | RM-21 respectée | 201 |
| 2  | Arbitre 3 saisit 0–0 pour P1-A-D | Résultat enregistré (un nul est un score valide) | — | 201 |
| 3  | Arbitre 1 saisit −1–0 pour P1-A-B | Refusée : score invalide | Buts positifs ou nuls | 400 |
| 4  | Arbitre 2 saisit 2–1 pour P1-A-B (arbitré par l'arbitre 1) | Refusée, message qui cite RM-21 | RM-21 : le match qu'il a arbitré | 400 |
| 5  | Arbitre 1 saisit 1–0 pour P1-A-C, programmé le 12 décembre | Refusée, message qui cite RM-21 | RM-21 : le jour même (trop tôt) | 400 |
| 6  | Arbitre 1 saisit 1–0 pour P1-B-D, programmé le 4 décembre | Refusée, message qui cite RM-21 | RM-21 : le jour même (trop tard) | 400 |
| 7  | Arbitre 2 saisit 2–2 pour P1-C-D, déjà saisi 1–0 | Refusée, message qui cite RM-22 ; le résultat 1–0 reste | RM-22 : seul le responsable corrige | 409 |
| 8  | Arbitre 1 saisit 2–2 pour P1-C-D (déjà saisi, arbitré par l'arbitre 2) | Refusée pour RM-21, pas pour RM-22 | Ordre du diagramme : arbitre avant « déjà saisi » | 400 |
| 9  | Arbitre 1 saisit 1–0 pour P1-X-Y, qui n'existe pas | Refusée : le match n'existe pas | — | 400 |
| 10 | Arbitre 2 saisit −1–0 pour P1-A-B (mauvais arbitre **et** score invalide) | Refusée pour score invalide | Ordre du diagramme : buts avant arbitre | 400 |

## Critères d'acceptation
- [ ] Étant donné que l'arbitre 1 a arbitré P1-A-B le jour même, quand il saisit 2–1, alors la saisie est confirmée et le classement de la poule 1 donne A 3 points avec +1 de différence, B 0 point avec −1 (exemple 1 + US-01).
- [ ] Étant donné que P1-A-B a été arbitré par l'arbitre 1, quand l'arbitre 2 saisit le score, alors la saisie est refusée avec un message qui cite RM-21 (exemple 4).
- [ ] Étant donné que P1-C-D a déjà un résultat, quand l'arbitre 2 saisit un autre score, alors la saisie est refusée avec un message qui cite RM-22 et le résultat reste 1–0 (exemple 7).

## Questions ouvertes
- Comment un arbitre est-il identifié, et désigné pour un match ? Hypothèse : le nom de l'arbitre est dans la demande, et le responsable le désigne en programmant le match.
- Quel est le rôle de l'arbitre principal ? Hypothèse : mêmes droits qu'un arbitre.
- Un match qui a déjà un forfait peut-il recevoir un score ? Hypothèse : non géré dans cette version.
