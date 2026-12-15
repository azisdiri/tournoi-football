# Product Backlog

| ID    | Titre                                      | Exigences                                   | Priorité | Prêt ? |
|-------|--------------------------------------------|---------------------------------------------|----------|--------|
| US-01 | Consulter le classement d'une poule        | REQ-F-02, REQ-F-03                          | Must     | Oui    |
| US-02 | Saisir le score d'un match                 | REQ-F-01a                                   | Must     | Oui    |
| US-03 | Saisir les joueurs alignés d'un match      | REQ-F-01b, REQ-F-12                         | Must     | Non    |
| US-04 | Saisir les cartons d'un match              | REQ-F-01c, REQ-F-14                         | Must     | Non    |
| US-05 | Enregistrer un forfait                     | REQ-F-11, REQ-F-13                          | Must     | Non    |
| US-06 | Corriger un résultat                       | REQ-F-08                                    | Should   | Non    |
| US-07 | Corriger un carton                         | REQ-F-09                                    | Should   | Non    |
| US-08 | Annuler un carton donné par erreur         | REQ-F-10                                    | Should   | Non    |
| US-09 | Consulter les suspensions de mes joueurs   | REQ-F-04                                    | Should   | Non    |
| US-10 | Programmer un match                        | REQ-F-06                                    | Should   | Non    |
| US-11 | Reporter un match                          | REQ-F-07                                    | Should   | Non    |
| US-12 | Consulter les statistiques du tournoi      | REQ-F-15                                    | Should   | Non    |
| US-13 | Inscrire une équipe et ses joueurs         | REQ-F-05a                                   | Could    | Non    |
| US-14 | Retirer un joueur                          | REQ-F-05b                                   | Could    | Non    |
| US-15 | Statistiques individuelles (buteurs)       | R14                                         | Won't    | Non    |

Non couvertes : aucune exigence fonctionnelle (REQ-F) n'est sans story.

Rôles couverts : arbitre (US-02 à US-04), responsable du tournoi (US-05 à US-08, US-10 à US-14), capitaine (US-09), supporter (US-01, US-15).
Le rôle exact de l'arbitre principal n'est pas défini par le client : il n'a pas de story pour l'instant (voir Questions ouvertes de `exigences.md`).

Priorités (appui sur R8 : « saisir les résultats et les cartons, et obtenir un classement juste, sanctions comprises ») :
- **Must :** US-01 à US-05. Sans elles, il n'y a ni résultat saisi, ni classement juste, ni sanction.
- **Should :** corrections, suspensions visibles, calendrier, statistiques (R13 « importantes pour nous »). La première version peut démarrer sans elles.
- **Could :** US-13 et US-14, car R8 dit que les équipes et leurs joueurs seront importés depuis les fiches d'inscription.
- **Won't :** US-15, car R14 exclut les statistiques individuelles de la première version.
