"""Le Service : applique les règles métier (ADR-001). Aucun code HTTP ici."""
from datetime import date
from typing import Callable

from app.erreurs import Conflit, RegleNonRespectee
from app.modeles import DemandeResultat, Resultat


class Service:
    def __init__(self, depot, aujourdhui: Callable[[], date] = date.today):
        self.depot = depot
        self.aujourdhui = aujourdhui   # injectable : les tests fixent « le jour même »

    # ------------------------------------------------------------------
    # US-01 — Consulter le classement d'une poule
    # ------------------------------------------------------------------
    def classement(self, poule: int) -> list[dict]:
        if poule not in (1, 2, 3):
            raise RegleNonRespectee("Il n'y a que 3 poules (numéros 1 à 3) (RM-02).")

        equipes = self.depot.equipes_de(poule)
        stats = {e: {"equipe": e, "joues": 0, "points": 0, "buts_pour": 0,
                     "buts_contre": 0, "forfaits": 0} for e in equipes}
        forfaits = {f.match: f.equipe for f in self.depot.forfaits_de(poule)}
        for equipe in forfaits.values():
            stats[equipe]["forfaits"] += 1
        exclues = {e for e, s in stats.items() if s["forfaits"] >= 2}      # RM-06

        # score compté de chaque match : {équipe: (buts pour, buts contre)}
        comptes = {}
        for m in self.depot.matchs_de(poule):
            resultat = self.depot.lire_resultat(m.id)
            if m.id in forfaits:                                            # RM-05
                absente = forfaits[m.id]
                autre = m.equipe2 if absente == m.equipe1 else m.equipe1
                comptes[m.id] = {absente: (0, 3), autre: (3, 0)}
            elif resultat is not None:                                      # RM-07
                comptes[m.id] = {m.equipe1: (resultat.buts_equipe1, resultat.buts_equipe2),
                                 m.equipe2: (resultat.buts_equipe2, resultat.buts_equipe1)}
            elif m.equipe1 in exclues or m.equipe2 in exclues:              # RM-08
                comptes[m.id] = {e: ((0, 3) if e in exclues else (3, 0))
                                 for e in (m.equipe1, m.equipe2)}
            # sinon : match reporté ou pas encore joué -> ne compte pas (RM-12)

        for score in comptes.values():
            for equipe, (pour, contre) in score.items():
                s = stats[equipe]
                s["joues"] += 1
                s["buts_pour"] += pour
                s["buts_contre"] += contre
                s["points"] += 3 if pour > contre else 1 if pour == contre else 0   # RM-04
        for s in stats.values():
            s["difference"] = s["buts_pour"] - s["buts_contre"]
            s["exclue"] = s["equipe"] in exclues

        # RM-26 : points, différence, buts marqués ; RM-09 : les exclues sont dernières
        cle = lambda s: (s["exclue"], -s["points"], -s["difference"], -s["buts_pour"], s["equipe"])
        classees = self._depart_face_a_face(sorted(stats.values(), key=cle), poule)
        for rang, s in enumerate(classees, start=1):
            s["rang"] = rang
        return [{"rang": s["rang"], "equipe": s["equipe"], "joues": s["joues"],
                 "points": s["points"], "buts_pour": s["buts_pour"],
                 "buts_contre": s["buts_contre"], "difference": s["difference"],
                 "forfaits": s["forfaits"], "exclue": s["exclue"]} for s in classees]

    def _depart_face_a_face(self, classees: list[dict], poule: int) -> list[dict]:
        """RM-26 (3e critère) : deux équipes encore à égalité -> le match entre elles décide.
        Le tirage au sort (RM-27) n'est pas codé : on garde l'ordre alphabétique."""
        resultat = []
        i = 0
        while i < len(classees):
            j = i + 1
            ref = classees[i]
            while (j < len(classees) and classees[j]["exclue"] == ref["exclue"]
                   and classees[j]["points"] == ref["points"]
                   and classees[j]["difference"] == ref["difference"]
                   and classees[j]["buts_pour"] == ref["buts_pour"]):
                j += 1
            groupe = classees[i:j]
            if len(groupe) == 2 and self._vainqueur(groupe[0]["equipe"], groupe[1]["equipe"], poule) == groupe[1]["equipe"]:
                groupe = [groupe[1], groupe[0]]
            resultat += groupe
            i = j
        return resultat

    def _vainqueur(self, a: str, b: str, poule: int):
        for m in self.depot.matchs_de(poule):
            if {m.equipe1, m.equipe2} == {a, b}:
                r = self.depot.lire_resultat(m.id)
                if r is None or r.buts_equipe1 == r.buts_equipe2:
                    return None
                return m.equipe1 if r.buts_equipe1 > r.buts_equipe2 else m.equipe2
        return None

    # ------------------------------------------------------------------
    # US-02 — Saisir le score d'un match
    # (ordre des vérifications = diagramme sequence-saisir-score.drawio.png)
    # ------------------------------------------------------------------
    def saisir_resultat(self, demande: DemandeResultat) -> Resultat:
        # 1. Buts valides ?
        if demande.buts_equipe1 < 0 or demande.buts_equipe2 < 0:
            raise RegleNonRespectee("Score invalide : les buts doivent être positifs ou nuls.")

        # 2. Lire le match
        match = self.depot.lire_match(demande.match)
        if match is None:
            raise RegleNonRespectee(f"Le match {demande.match} n'existe pas.")

        # 3. Bon arbitre ? (RM-21)
        if match.arbitre != demande.arbitre:
            raise RegleNonRespectee(
                f"{demande.arbitre} n'a pas arbitré le match {match.id} : "
                "un arbitre saisit seulement le match qu'il a arbitré (RM-21).")

        # 3. Jour du match ? (RM-21)
        if match.date != self.aujourdhui():
            raise RegleNonRespectee(
                f"Le match {match.id} a lieu le {match.date} : "
                "le score se saisit le jour même (RM-21).")

        # 4. Résultat déjà saisi ? (RM-22)
        if self.depot.lire_resultat(match.id) is not None:
            raise Conflit(
                f"Un résultat est déjà saisi pour le match {match.id} : "
                "seul le responsable du tournoi peut le corriger (RM-22).")

        # 5. Enregistrer le résultat
        return self.depot.enregistrer_resultat(Resultat(
            match=match.id, buts_equipe1=demande.buts_equipe1,
            buts_equipe2=demande.buts_equipe2, arbitre=demande.arbitre,
            date=self.aujourdhui()))
