"""KPI de démonstration sur des ventes fictives."""
import csv
from collections import defaultdict


def chiffre_affaires_par_mois(chemin="data/ventes_fictives.csv"):
    ca = defaultdict(float)
    with open(chemin, encoding="utf-8") as f:
        for ligne in csv.DictReader(f):
            mois = ligne["date"][:7]
            ca[mois] += int(ligne["quantite"]) * float(ligne["prix_unitaire"])
    return dict(ca)


if __name__ == "__main__":
    for mois, total in sorted(chiffre_affaires_par_mois().items()):
        print(mois, round(total, 3))


def panier_moyen_par_magasin(chemin="data/ventes_fictives.csv"):
    totaux, nb = defaultdict(float), defaultdict(int)
    with open(chemin, encoding="utf-8") as f:
        for ligne in csv.DictReader(f):
            m = ligne["magasin"]
            totaux[m] += int(ligne["quantite"]) * float(ligne["prix_unitaire"])
            nb[m] += 1
    return {m: totaux[m] / nb[m] for m in totaux}
