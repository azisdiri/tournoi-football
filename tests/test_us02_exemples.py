"""US-02 — Saisir le score d'un match : un test par exemple (docs/stories/US-02-saisir-le-score.md).

Chaque exemple est vérifié deux fois :
  - test_regle   : la décision du Service, sans HTTP (la règle, et la bonne) ;
  - test_contrat : ce que reçoit l'arbitre, le code HTTP de la story.
"""
from datetime import date

import pytest

from app.erreurs import Conflit, RegleNonRespectee
from app.modeles import DemandeResultat, Resultat
from tests.outils import AUJOURDHUI, poule_1


@pytest.fixture
def depot():
    """Situation de départ de US-02 (voir la story)."""
    depot = poule_1()                                   # tous les matchs : le 5 déc., arbitre 1
    depot.lire_match("P1-A-D").arbitre = "Arbitre 3"
    depot.lire_match("P1-C-D").arbitre = "Arbitre 2"
    depot.lire_match("P1-A-C").date = date(2026, 12, 12)
    depot.lire_match("P1-B-D").date = date(2026, 12, 4)
    depot.enregistrer_resultat(Resultat("P1-C-D", 1, 0, "Arbitre 2", AUJOURDHUI))
    return depot


# n°, match, arbitre, buts1, buts2, décision, code HTTP
EXEMPLES = [
    (1,  "P1-A-B", "Arbitre 1",  2,  1, "acceptée",       201),
    (2,  "P1-A-D", "Arbitre 3",  0,  0, "acceptée",       201),
    (3,  "P1-A-B", "Arbitre 1", -1,  0, "invalide",       400),
    (4,  "P1-A-B", "Arbitre 2",  2,  1, "RM-21",          400),
    (5,  "P1-A-C", "Arbitre 1",  1,  0, "RM-21",          400),
    (6,  "P1-B-D", "Arbitre 1",  1,  0, "RM-21",          400),
    (7,  "P1-C-D", "Arbitre 2",  2,  2, "RM-22",          409),
    (8,  "P1-C-D", "Arbitre 1",  2,  2, "RM-21",          400),
    (9,  "P1-X-Y", "Arbitre 1",  1,  0, "n'existe pas",   400),
    (10, "P1-A-B", "Arbitre 2", -1,  0, "invalide",       400),
]
IDS = [f"exemple {e[0]}" for e in EXEMPLES]


def decision(service, match, arbitre, buts1, buts2):
    """Ce que décide le Service : « acceptée », ou le message du refus."""
    try:
        service.saisir_resultat(DemandeResultat(match, arbitre, buts1, buts2))
        return "acceptée"
    except (RegleNonRespectee, Conflit) as erreur:
        return str(erreur)


@pytest.mark.parametrize("n, match, arbitre, buts1, buts2, attendu, code", EXEMPLES, ids=IDS)
def test_regle(service, n, match, arbitre, buts1, buts2, attendu, code):
    resultat = decision(service, match, arbitre, buts1, buts2)
    if attendu == "acceptée":
        assert resultat == "acceptée"
    else:
        assert attendu in resultat


@pytest.mark.parametrize("n, match, arbitre, buts1, buts2, attendu, code", EXEMPLES, ids=IDS)
def test_contrat(client, n, match, arbitre, buts1, buts2, attendu, code):
    reponse = client.post("/resultats", json={
        "match": match, "arbitre": arbitre, "buts_equipe1": buts1, "buts_equipe2": buts2})
    assert reponse.status_code == code
    if code != 201:
        assert attendu in reponse.json()["message"]


def test_exemple_7_le_resultat_deja_saisi_reste(service, depot):
    decision(service, "P1-C-D", "Arbitre 2", 2, 2)
    resultat = depot.lire_resultat("P1-C-D")
    assert (resultat.buts_equipe1, resultat.buts_equipe2) == (1, 0)
