# TP4 — De la story au code testé

**Équipe : Zakaria Ben Mohamed, Aziz Sdiri, Feryel Ben Yahia — Classe 3 BIS 2**
**Story codée : US-02 — Saisir le score d'un match** (`docs/stories/US-02-saisir-le-score.md`)

## Partie 1 — Un test par exemple

**Lire un exemple (exemple 4 : l'arbitre 2 saisit un match arbitré par l'arbitre 1).**

- _Étant donné_ : la fonction `depot` de `tests/test_us02_exemples.py` (poule 1, P1-A-B arbitré par l'arbitre 1 le 5 décembre), reçue par chaque test via `service` ou `client`.
  _Quand_ : `service.saisir_resultat(...)` dans `test_regle` ; `client.post("/resultats", ...)` dans `test_contrat`.
  _Alors_ : l'`assert` qui attend « RM-21 » dans le message, puis le code 400.
- `test_regle` vérifie la décision du Service, sans HTTP : la saisie est refusée, et pour la bonne règle. `test_contrat` vérifie ce que reçoit l'arbitre : le code de la story. Une règle peut être juste avec un mauvais code : si « résultat déjà saisi » levait `RegleNonRespectee`, l'arbitre recevrait 400 au lieu de 409, et seul `test_contrat` échouerait.

**Les exemples qui échouaient avant le code** (`11 failed, 22 passed` : 10 tests pour 5 exemples, + 1 test supplémentaire sur l'exemple 7) :

| Exemple | Le test attend      | Le code donnait | Pourquoi                                                 |
| ------- | ------------------- | --------------- | -------------------------------------------------------- |
| 4       | refusée, RM-21, 400 | acceptée, 201   | RM-21 (bon arbitre) pas codée                            |
| 5       | refusée, RM-21, 400 | acceptée, 201   | RM-21 (jour du match, trop tôt) pas codée                |
| 6       | refusée, RM-21, 400 | acceptée, 201   | RM-21 (jour du match, trop tard) pas codée               |
| 7       | refusée, RM-22, 409 | acceptée, 201   | RM-22 pas codée : le résultat 1–0 était écrasé           |
| 8       | refusée, RM-21, 400 | acceptée, 201   | RM-21 pas codée (et l'ordre des vérifications est testé) |

Les exemples 1, 2, 3, 9 et 10 passaient déjà : ils protègent ce qui marche (les exemples 3 et 10 fixent l'ordre « buts valides » avant « bon arbitre »).

## Partie 2 — Faire passer les tests

Trois commits, un par règle : RM-21 bon arbitre (11 → 7 tests en échec), RM-21 jour du match (→ 3), RM-22 résultat déjà saisi (→ 0).
Les vérifications suivent l'ordre du diagramme `sequence-saisir-score.drawio.png` : buts valides, lire le match, bon arbitre et jour du match, résultat déjà saisi, enregistrer.

| Règle                 | Refus                    | Pourquoi                                                                                                                           |
| --------------------- | ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------- |
| Score invalide        | `RegleNonRespectee`, 400 | La demande elle-même est incorrecte : renvoyée telle quelle, elle sera toujours refusée.                                           |
| RM-21 (arbitre, jour) | `RegleNonRespectee`, 400 | Même raison : un autre arbitre ou un autre jour donnera un autre résultat. _(Hypothèse : le contrat OpenAPI classe RM-21 en 400.)_ |
| RM-22 (déjà saisi)    | `Conflit`, 409           | La demande est correcte ; c'est l'état actuel (résultat déjà saisi) qui l'empêche. Le responsable peut corriger (US-06).           |

Le critère d'acceptation 1 a son test dans `tests/test_us02_criteres.py` ; les critères 2 et 3 sont les exemples 4 et 7.

## Partie 3 — Intégration continue

- Le workflow `.github/workflows/tests.yml` se lance à chaque envoi (`on: push`), sur n'importe quelle branche, et à chaque pull request. Chaque lancement se fait sur une machine neuve de GitHub (`runs-on: ubuntu-latest`), pas dans le Codespace : le workflow installe Python 3.12 et les versions exactes de `requirements.txt`, puis lance `pytest`.
- Historique de l'onglet Actions : rouge pour « un test par exemple », « RM-21 le bon arbitre », « RM-21 le jour du match » ; vert pour « RM-22 », « test du critère 1 », « critères cochés » ; les commits de `main` (socle, intégration continue) sont verts.
- Sans le workflow, une erreur entrerait dans `main` sans que rien ne la signale, et casserait le travail de toute l'équipe. Avec lui, l'envoi devient rouge sur le commit et sur la pull request : le relecteur le voit avant de lire le code. GitHub n'empêche pas la fusion ; la règle de l'équipe est de ne pas fusionner une pull request rouge.

## Partie 4 — Pull request et revue

- Pull request : https://github.com/azisdiri/tournoi-football/pull/1
- Relecteur : https://github.com/ZakariabenMohamed
- Après la fusion, l'envoi sur `main` est vert dans l'onglet Actions.

## Limites connues (à dire à l'enseignant)

- Le tirage au sort (RM-27) et le tapis vert (RM-14 à RM-17, qui dépend de US-03 et US-04) ne sont pas codés : les exemples 6 à 9, 14 et 16 de US-01 n'ont pas de test.
- L'exemple 5 de US-02 (saisie trop tôt) et l'exemple 6 (trop tard) supposent que « le jour même » est la date du match ; à confirmer avec le client.
