"""US-02 — Saisir le score d'un match : le test du critère d'acceptation 1.
Les critères 2 et 3 sont les exemples 4 et 7 (tests/test_us02_exemples.py)."""


def test_critere_1_le_score_saisi_change_le_classement(client):
    # Étant donné : l'arbitre 1 a arbitré P1-A-B, le jour même (conftest.py)
    # Quand : il saisit 2–1
    reponse = client.post("/resultats", json={
        "match": "P1-A-B", "arbitre": "Arbitre 1", "buts_equipe1": 2, "buts_equipe2": 1})
    # Alors : la saisie est confirmée…
    assert reponse.status_code == 201
    assert reponse.json()["buts_equipe1"] == 2
    # … et le classement de la poule 1 est à jour (US-01)
    classement = client.get("/poules/1/classement").json()
    a = next(l for l in classement if l["equipe"] == "A")
    b = next(l for l in classement if l["equipe"] == "B")
    assert (a["points"], a["difference"]) == (3, 1)
    assert (b["points"], b["difference"]) == (0, -1)
