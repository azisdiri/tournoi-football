# Tournoi de football inter-facultés : classement

Projet d'équipe de Génie Logiciel (sujet 18) — classe 3 BIS 2.

**Équipe :** Zakaria Ben Mohamed, Aziz Sdiri, Feryel Ben Yahia

## Le projet
L'association sportive d'une université organise chaque année un tournoi de football entre les facultés
(12 équipes, 3 poules de 4). Le classement tenu à la main a été contesté deux fois l'an dernier.
Le projet vise un site qui calcule automatiquement un classement juste, sanctions comprises.
Le client est l'enseignant.

## Organisation du dépôt
- `docs/` : documents du projet
  - `docs/exigences.md` : exigences (version 2), règles métier, hors périmètre, questions ouvertes
  - `docs/backlog.md` : Product Backlog (priorités, stories prêtes)
  - `docs/stories/` : une User Story par fichier (`US-xx-titre-court.md`)
  - `docs/modeles/` : diagrammes draw.io (cas d'utilisation, modèle du domaine, 3 diagrammes de séquence)
  - `docs/api/openapi.yaml` : contrat d'API de US-01, US-02 et US-05
  - `docs/adr/` : décision d'architecture (ADR-001)
- `app/` : code (API → Service → Dépôt, ADR-001)
- `tests/` : tests `pytest` (un test par exemple de story)
- `.github/` : intégration continue et modèle de pull request
- `tp/` : réponses aux questions des TP (`TP1-cadrage.md`, ...)

## Avancement
- TP1 : cadrage — `tp/TP1-cadrage.md`
- TP2 : exigences v2, User Stories, backlog, story principale (US-01)
- TP3 : modèles et contrat d'API — `docs/modeles/`, `docs/api/openapi.yaml`
- TP4 : US-02 codée et testée (`app/`, `tests/`), intégration continue (`.github/workflows/tests.yml`), pull request relue — `tp/TP4-reponses.md`

## Lancer les tests
```bash
pip install -r requirements.txt
pytest
```
Lancer le serveur : `uvicorn app.main:app --reload`, puis http://127.0.0.1:8000/docs
