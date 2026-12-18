# Bellman-Ford

## Présentation

Ce projet a pour objectif d'implémenter l'algorithme de
Bellman-Ford en Python afin de calculer les plus courts
chemins dans un graphe orienté et pondéré.

## Fonctionnalités

- Lecture d'un graphe depuis un fichier texte.
- Choix du sommet de départ.
- Calcul des distances minimales.
- Reconstruction des chemins.
- Gestion des poids positifs, négatifs et décimaux.
- Détection des cycles de poids négatif.
- Gestion des sommets isolés et inaccessibles.
- Gestion des erreurs de saisie et de lecture.

## Prérequis

Python 3 est nécessaire pour exécuter le programme.
Aucune bibliothèque externe n'est nécessaire.

## Utilisation

Pour lancer le programme :

```bash
python main.py graphes/graphe_exemple.txt A
```

Le sommet de départ est facultatif. Si aucun sommet
n'est indiqué, le premier sommet du fichier est utilisé.

```bash
python main.py graphes/graphe_exemple.txt
```

## Format du fichier texte

Chaque ligne représente un arc du graphe avec un sommet
de départ, un sommet d'arrivée et un poids.

Exemple :

```text
A B 4
A C 2
B C -3
B D 2
C D 3
D B 1
```

Pour déclarer un sommet isolé, il suffit d'écrire
son nom seul sur une ligne.

## Exemple de résultat

```text
Plus courts chemins depuis le noeud A :

Vers B : distance = 4, chemin : A -> B
Vers C : distance = 1, chemin : A -> B -> C
Vers D : distance = 4, chemin : A -> B -> C -> D
```

## Fichiers de test

- graphe_exemple.txt : exemple fourni dans l'énoncé.
- graphe_positif.txt : poids positifs et décimaux.
- graphe_cycle_negatif.txt : cycle de poids négatif accessible.
- graphe_non_accessible.txt : sommets inaccessibles et isolés.

## Complexité algorithmique

La complexité temporelle de Bellman-Ford est O(V × E).

- V : nombre de sommets.
- E : nombre d'arcs.

L'algorithme parcourt l'ensemble des arcs V - 1 fois.
Un passage supplémentaire permet de détecter les cycles
de poids négatif accessibles depuis la source.

L'identification des sommets affectés par ces cycles
respecte également cette complexité.

La reconstruction et l'affichage des chemins sont
effectués séparément.

## Technologies utilisées

- Python
- Visual Studio Code
- Git et GitHub