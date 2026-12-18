import sys
from decimal import Decimal, InvalidOperation

INFINI = Decimal("Infinity")

# Lecture du fichier et récupération des sommets et des arcs
def lire_graphe(chemin_fichier):
    sommets = []
    arcs = []

    with open(chemin_fichier, "r", encoding="utf-8-sig") as fichier:
        for numero, ligne in enumerate(fichier, start=1):
            elements = ligne.split()

            if not elements:
                continue
            # Une ligne contenant un seul élément représente un sommet isolé
            if len(elements) == 1:
                sommet = elements[0]

                if sommet not in sommets:
                    sommets.append(sommet)

            elif len(elements) == 3:
                depart, arrivee, texte_poids = elements

                try:
                    poids = Decimal(texte_poids)
                except InvalidOperation:
                    raise ValueError(f"Poids incorrect à la ligne {numero}.")

                if not poids.is_finite():
                    raise ValueError(f"Poids incorrect à la ligne {numero}.")

                for sommet in (depart, arrivee):
                    if sommet not in sommets:
                        sommets.append(sommet)

                arcs.append((depart, arrivee, poids))

            else:
                raise ValueError(f"Format incorrect à la ligne {numero}.")

    if not sommets:
        raise ValueError("Le graphe est vide.")

    return sommets, arcs

# Calcul des plus courts chemins avec Bellman-Ford
def bellman_ford(sommets, arcs, source):
    # Initialisation des distances à l'infini et de la source à 0
    distances = {sommet: INFINI for sommet in sommets}
    predecesseurs = {sommet: None for sommet in sommets}

    distances[source] = Decimal(0)
    # Relaxation des arcs pendant V - 1 passages
    for _ in range(len(sommets) - 1):
        for depart, arrivee, poids in arcs:
            if distances[depart] != INFINI:
                candidat = distances[depart] + poids

                if candidat < distances[arrivee]:
                    distances[arrivee] = candidat
                    predecesseurs[arrivee] = depart
    # Détection des cycles de poids négatif accessibles depuis la source
    affectes = set()

    for depart, arrivee, poids in arcs:
        if distances[depart] != INFINI:
            if distances[depart] + poids < distances[arrivee]:
                affectes.add(arrivee)
    # Identification des sommets affectés par un cycle négatif
    for _ in range(len(sommets) - 1):
        for depart, arrivee, poids in arcs:
            if depart in affectes:
                affectes.add(arrivee)

    return distances, predecesseurs, affectes

# Reconstruction du chemin à partir des prédécesseurs
def reconstruire_chemin(destination, predecesseurs):
    chemin = []
    sommet = destination

    while sommet is not None:
        chemin.append(sommet)
        sommet = predecesseurs[sommet]

    chemin.reverse()

    return chemin

# Affichage des distances et des chemins calculés
def afficher_resultats(sommets, source, distances, predecesseurs, affectes):
    print(f"\nPlus courts chemins depuis le noeud {source} :\n")

    if affectes:
        print("Attention : cycle de poids negatif accessible depuis la source.\n")

    for sommet in sommets:
        if sommet == source:
            continue

        if sommet in affectes:
            print(f"Vers {sommet} : distance = -infini, aucun chemin minimal")

        elif distances[sommet] == INFINI:
            print(f"Vers {sommet} : distance = +infini, inaccessible")

        else:
            chemin = reconstruire_chemin(sommet, predecesseurs)
            texte_chemin = " -> ".join(chemin)

            print(f"Vers {sommet} : distance = {distances[sommet]}, chemin : {texte_chemin}")

    if len(sommets) == 1:
        print("Aucun autre sommet.")

# Gestion des arguments et lancement du programme
def main():
    if len(sys.argv) not in (2, 3):
        print("Utilisation : python main.py fichier.txt [source]")
        return 1

    chemin_fichier = sys.argv[1]

    try:
        sommets, arcs = lire_graphe(chemin_fichier)

        if len(sys.argv) == 3:
            source = sys.argv[2]
        else:
            source = sommets[0]

        if source not in sommets:
            raise ValueError("Le sommet source n'existe pas.")

        distances, predecesseurs, affectes = bellman_ford(
            sommets, arcs, source
        )

        afficher_resultats(
            sommets, source, distances, predecesseurs, affectes
        )

    except (OSError, ValueError) as erreur:
        print(f"Erreur : {erreur}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())