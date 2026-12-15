---
title: "Machine learning"
collection: teaching_fr
order: 1
permalink: /fr/teaching/2014-spring-teaching-1
translation: /teaching/2014-spring-teaching-1
date: 2021-01-01
location: "Rabat, Maroc"
---

Ce cours d'introduction au machine learning couvre les principales méthodes supervisées (KNN, régression linéaire, SVM), la validation et l'évaluation d'un modèle, ainsi que les principales méthodes de clustering (K-means, classification hiérarchique ascendante, DBSCAN). Chaque cours est accompagné d'un TP pratique en Python avec scikit-learn.

## Description

Le cours alterne séances de cours et TP. Chaque algorithme est d'abord déroulé à la main sur un petit exemple jouet tiré des slides (quelques fleurs, un test de dépistage, le rendement d'un champ en fonction de la température…), puis réimplémenté pas à pas avec NumPy, comparé à scikit-learn, et enfin appliqué à un jeu de données réel (Iris, Breast Cancer, Diabetes, Wine, `make_moons`).

### Prérequis

* Programmation en Python (fonctions, listes, boucles)
* Algèbre linéaire, bases d'analyse et de probabilités
* Statistiques de base (moyenne, variance, distances)

### Outils

* Python 3 avec [Jupyter](https://jupyter.org/) ou [Google Colab](https://colab.research.google.com/)
* [NumPy](https://numpy.org/), [pandas](https://pandas.pydata.org/), [Matplotlib](https://matplotlib.org/)
* [scikit-learn](https://scikit-learn.org/) et [SciPy](https://scipy.org/)

## Objectifs

À la fin du cours, les étudiants seront capables de :

1. Expliquer la démarche du machine learning et distinguer apprentissage supervisé et non supervisé.
2. Évaluer correctement un modèle : découpage apprentissage/test, validation croisée à k plis, matrice de confusion, précision, rappel, F1-score, courbe ROC et AUC.
3. Ajuster une régression linéaire par moindres carrés et par descente de gradient, et l'évaluer avec la MSE et le R².
4. Classer avec l'algorithme des k plus proches voisins et choisir *k* par validation croisée.
5. Entraîner une machine à vecteurs de support (marge dure et marge souple, astuce du noyau) et régler ses hyperparamètres *C* et γ.
6. Regrouper des données avec K-means, la classification hiérarchique ascendante et DBSCAN, et choisir le nombre de clusters (méthode du coude, silhouette, dendrogramme, courbe des k-distances).
7. Reconnaître le sous-apprentissage et le surapprentissage, et l'influence des hyperparamètres et de la normalisation des données.
8. Implémenter ces algorithmes à partir de zéro avec NumPy et les utiliser en pratique avec scikit-learn.

## Cours

### Polycopié et examens corrigés

Les deux documents s'affichent dans une liseuse en ligne, en lecture seule.

| Document | Description | Lien |
|:---|:---|:---|
| Polycopié | Le cours complet en un seul document, avec exemples et exercices | [PDF](/viewer/?d=bWx8UG9seWNvcGllX01MfHBkZnxNYWNoaW5lIGxlYXJuaW5nIOKAlCBwb2x5Y29wacOp&l=fr) |
| Examens corrigés | Sujets d'examens des années précédentes, avec corrigés détaillés | [PDF](/viewer/?d=bWx8RXhhbWVuc19jb3JyaWdlc19NTHxwZGZ8TWFjaGluZSBsZWFybmluZyDigJQgZXhhbWVucyBjb3JyaWfDqXM&l=fr) |

### Séances de cours

Les slides s'affichent dans une liseuse en ligne, en lecture seule.

||Cours|Slides|
|-|-|-|
|1|Introduction au machine learning|[Slides](/viewer/?d=bWx8TGVjdHVyZTFfSW50cm9kdWN0aW9ufHBkZnxDb3VycyAxIOKAlCBJbnRyb2R1Y3Rpb24gYXUgbWFjaGluZSBsZWFybmluZw&l=fr)|
|2|Validation et évaluation des modèles|[Slides](/viewer/?d=bWx8TGVjdHVyZTJfVmFsaWRhdGlvbnxwZGZ8Q291cnMgMiDigJQgVmFsaWRhdGlvbiBldCDDqXZhbHVhdGlvbg&l=fr)|
|3|Régression linéaire|[Slides](/viewer/?d=bWx8TGVjdHVyZTNfUmVncmVzc2lvbnxwZGZ8Q291cnMgMyDigJQgUsOpZ3Jlc3Npb24gbGluw6lhaXJl&l=fr)|
|4|K plus proches voisins (KNN)|[Slides](/viewer/?d=bWx8TGVjdHVyZTRfS05OfHBkZnxDb3VycyA0IOKAlCBLIHBsdXMgcHJvY2hlcyB2b2lzaW5zIChLTk4p&l=fr)|
|5|Machines à vecteurs de support (SVM)|[Slides](/viewer/?d=bWx8TGVjdHVyZTVfU1ZNfHBkZnxDb3VycyA1IOKAlCBNYWNoaW5lcyDDoCB2ZWN0ZXVycyBkZSBzdXBwb3J0IChTVk0p&l=fr)|
|6|Clustering avec K-means|[Slides](/viewer/?d=bWx8TGVjdHVyZTZfS01lYW5zfHBkZnxDb3VycyA2IOKAlCBDbHVzdGVyaW5nIGF2ZWMgSy1tZWFucw&l=fr)|
|7|Classification hiérarchique ascendante (CAH)|[Slides](/viewer/?d=bWx8TGVjdHVyZTdfQ0FIfHBkZnxDb3VycyA3IOKAlCBDbGFzc2lmaWNhdGlvbiBoacOpcmFyY2hpcXVlIGFzY2VuZGFudGU&l=fr)|
|8|Clustering par densité (DBSCAN)|[Slides](/viewer/?d=bWx8TGVjdHVyZThfREJTQ0FOfHBkZnxDb3VycyA4IOKAlCBDbHVzdGVyaW5nIHBhciBkZW5zaXTDqSAoREJTQ0FOKQ&l=fr)|

## Travaux pratiques

Les TP sont des notebooks Jupyter, affichés dans une liseuse en ligne, en lecture seule. Chaque TP dure environ 2 heures et suit la même structure : objectifs, rappel de cours, exemple jouet déroulé pas à pas, étude de cas sur un jeu de données réel, influence des hyperparamètres, trois exercices (facile, moyen, défi) avec leurs corrigés, et une synthèse.

||TP|Notebook|
|-|-|-|
|1|Introduction au machine learning : bases de NumPy, un modèle jouet ŷ = w·x, exploration d'Iris, un premier KNN et un premier K-means|[TP 1](/viewer/?d=bWx8VFBfMV9JbnRyb2R1Y3Rpb258bmJ8VFAgMSDigJQgSW50cm9kdWN0aW9uIGF1IG1hY2hpbmUgbGVhcm5pbmc&l=fr)|
|2|Validation et évaluation : métriques à la main, classes déséquilibrées, courbe ROC pas à pas, hold-out et k plis sur Breast Cancer, seuil de décision|[TP 2](/viewer/?d=bWx8VFBfMl9WYWxpZGF0aW9ufG5ifFRQIDIg4oCUIFZhbGlkYXRpb24gZXQgw6l2YWx1YXRpb24&l=fr)|
|3|Régression linéaire : moindres carrés à la main, descente de gradient, régression simple et multiple sur Diabetes, résidus, surapprentissage polynomial|[TP 3](/viewer/?d=bWx8VFBfM19SZWdyZXNzaW9ufG5ifFRQIDMg4oCUIFLDqWdyZXNzaW9uIGxpbsOpYWlyZQ&l=fr)|
|4|K plus proches voisins : distances et vote, Iris, choix de *k* par validation croisée, frontières de décision, normalisation sur Wine|[TP 4](/viewer/?d=bWx8VFBfNF9LTk58bmJ8VFAgNCDigJQgSyBwbHVzIHByb2NoZXMgdm9pc2lucw&l=fr)|
|5|Machines à vecteurs de support : hyperplan et marge, marge souple et *C*, astuce du noyau, noyau RBF sur `make_moons`, Breast Cancer|[TP 5](/viewer/?d=bWx8VFBfNV9TVk18bmJ8VFAgNSDigJQgTWFjaGluZXMgw6AgdmVjdGV1cnMgZGUgc3VwcG9ydA&l=fr)|
|6|K-means : l'algorithme pas à pas, minima locaux, méthode du coude et silhouette sur Iris, `init` et `n_init`|[TP 6](/viewer/?d=bWx8VFBfNl9LTWVhbnN8bmJ8VFAgNiDigJQgSy1tZWFucw&l=fr)|
|7|Classification hiérarchique ascendante : matrice des distances, critères d'agrégation, dendrogramme et coupure, Iris|[TP 7](/viewer/?d=bWx8VFBfN19DQUh8bmJ8VFAgNyDigJQgQ2xhc3NpZmljYXRpb24gaGnDqXJhcmNoaXF1ZSBhc2NlbmRhbnRl&l=fr)|
|8|DBSCAN : ε-voisinages, points cœurs, frontières et bruit, choix de ε avec la courbe des k-distances, clusters non convexes|[TP 8](/viewer/?d=bWx8VFBfOF9EQlNDQU58bmJ8VFAgOCDigJQgREJTQ0FO&l=fr)|

## Références

### Livres

1. A. Géron, *Hands-On Machine Learning with Scikit-Learn, Keras and TensorFlow*, 3e éd., O'Reilly, 2022
2. A. Müller, S. Guido, *Introduction to Machine Learning with Python*, O'Reilly, 2016
3. G. James, D. Witten, T. Hastie, R. Tibshirani, [*An Introduction to Statistical Learning*](https://www.statlearning.com/), 2e éd., Springer, 2021 (gratuit en ligne)
4. M.P. Deisenroth, A.A. Faisal, C.S. Ong, [*Mathematics for Machine Learning*](https://mml-book.github.io/), Cambridge University Press, 2020 (gratuit en ligne)

### Ressources en ligne

1. [Guide de l'utilisateur de scikit-learn](https://scikit-learn.org/stable/user_guide.html)
2. [Bases de Python (Automate the Boring Stuff)](https://automatetheboringstuff.com/3e/)
3. [Scientific Python Lectures (J.R. Johansson)](https://github.com/jrjohansson/scientific-python-lectures)
4. [Cours accéléré de machine learning de Google](https://developers.google.com/machine-learning/crash-course?hl=fr)
