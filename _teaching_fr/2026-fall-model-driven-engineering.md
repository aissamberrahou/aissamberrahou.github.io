---
title: "Ingénierie dirigée par les modèles (IDM/MDA)"
collection: teaching_fr
order: 3
permalink: /fr/teaching/2026-fall-model-driven-engineering
translation: /teaching/2026-fall-model-driven-engineering
date: 2021-09-20
location: "Rabat, Maroc"
---

L'ingénierie dirigée par les modèles (IDM) place les modèles au cœur du développement logiciel : on construit des modèles, on les vérifie, on les transforme, et on en génère le code. Ce cours couvre la métamodélisation avec EMF/Ecore, les contraintes avec OCL, l'architecture dirigée par les modèles de l'OMG (MDA : CIM, PIM, PDM, PSM) et les trois façons d'écrire des transformations de modèles : par template (Acceleo), par programmation (Java + API EMF) et par modélisation (ATL).

## Description

Chaque notion est suivie à travers quelques exemples fil rouge familiers : un feu de circulation (structure et machine à états), une bibliothèque (`Library`, `Book`, `Member`, `Loan`) suivie depuis les exigences jusqu'au code Java, Python et SQL, une boutique en ligne, une entreprise avec ses départements et ses employés (OCL), et des familles (`Families2Persons`, ATL).

### Prérequis

* Conception orientée objet et UML 2 (diagrammes de classes, d'objets, de cas d'utilisation et d'états)
* Programmation orientée objet en Java
* Bases des bases de données relationnelles et de XML

### Outils

* JDK 17 ou plus récent
* [Eclipse Modeling Tools](https://www.eclipse.org/downloads/packages/) avec EMF et Ecore Tools
* [Obeo Designer Community](https://www.obeodesigner.com/) / [Sirius](https://eclipse.dev/sirius/) (éditeurs graphiques)
* [Eclipse OCL](https://eclipse.dev/modeling/mdt/ocl/) (OCLinEcore, console OCL)
* [Acceleo 3.7](https://eclipse.dev/acceleo/) (site de mise à jour : `https://download.eclipse.org/acceleo/updates/releases/3.7`)
* [ATL](https://eclipse.dev/atl/)

## Objectifs

À la fin du cours, les étudiants seront capables de :

1. Expliquer ce qu'est un modèle et un métamodèle, et les situer dans l'architecture à quatre niveaux de l'OMG (M0–M3).
2. Définir un métamodèle avec EMF/Ecore, générer son API Java, et créer des modèles conformes (XMI) et des éditeurs graphiques (Sirius).
3. Écrire des contraintes OCL (invariants, pré- et post-conditions, attributs dérivés) et vérifier un modèle par rapport à elles.
4. Appliquer la démarche MDA : passer des exigences (CIM) à un modèle indépendant de la plateforme (PIM), puis à des modèles spécifiques à une plateforme (PSM) et au code.
5. Générer du code (Java, Python, SQL) à partir d'un modèle avec des templates Acceleo.
6. Écrire un générateur de code en Java avec l'API EMF.
7. Écrire des transformations de modèle à modèle avec ATL.
8. Choisir l'approche de transformation adaptée (template, programmation ou modélisation) à un problème donné.

## Cours

### Polycopié et examens corrigés

Les deux documents s'affichent dans une liseuse en ligne, en lecture seule.

| Document | Description | Lien |
|:---|:---|:---|
| Polycopié | *Ingénierie Dirigée par les Modèles : du modèle au code*, avec exercices, quiz, corrigés détaillés et aide-mémoire | [PDF](/viewer/?d=aWRtfHN1cHBvcnQyMDI3fHBkZnxJRE0g4oCUIHBvbHljb3Bpw6k&l=fr) |
| Examens corrigés | Sujets d'examens des années précédentes, avec corrigés détaillés | [PDF](/viewer/?d=aWRtfEV4YW1lbnNfY29ycmlnZXNfSURNfHBkZnxJRE0g4oCUIGV4YW1lbnMgY29ycmlnw6lz&l=fr) |

### Séances de cours

Les slides s'affichent dans une liseuse en ligne, en lecture seule.

|    | Cours | Slides |
|:---|:--------|:-------|
| 1  | Introduction à l'ingénierie dirigée par les modèles : modèles, métamodèles et architecture à quatre niveaux de l'OMG | [PDF](/viewer/?d=aWRtfE1ERV9MZWN0dXJlMV8yMDI3fHBkZnxDb3VycyAxIOKAlCBJbnRyb2R1Y3Rpb24gw6AgbCdJRE0&l=fr) |
| 2  | Architecture dirigée par les modèles (MDA) : CIM, PIM, PDM, PSM et transformations de modèles | [PDF](/viewer/?d=aWRtfE1EQV9MZWN0dXJlMl8yMDI3fHBkZnxDb3VycyAyIOKAlCBBcmNoaXRlY3R1cmUgZGlyaWfDqWUgcGFyIGxlcyBtb2TDqGxlcyAoTURBKQ&l=fr) |
| 3  | Transformation de modèle vers texte par template avec Acceleo | [PDF](/viewer/?d=aWRtfEFjY2VsZW9fTGVjdHVyZTNfMjAyN192MnxwZGZ8Q291cnMgMyDigJQgR8OpbsOpcmF0aW9uIGRlIGNvZGUgYXZlYyBBY2NlbGVv&l=fr) |
| 4  | Transformation par programmation (Java et API EMF) | [PDF](/viewer/?d=aWRtfFByb2dyYW1tYXRpb25fTGVjdHVyZTRfMjAyN3xwZGZ8Q291cnMgNCDigJQgVHJhbnNmb3JtYXRpb24gcGFyIHByb2dyYW1tYXRpb24&l=fr) |
| 5  | Transformation de modèle à modèle avec ATL | [PDF](/viewer/?d=aWRtfEFUTF9MZWN0dXJlNV8yMDI3fHBkZnxDb3VycyA1IOKAlCBUcmFuc2Zvcm1hdGlvbiBkZSBtb2TDqGxlIMOgIG1vZMOobGUgYXZlYyBBVEw&l=fr) |

### Contenu des cours

1. **Introduction à l'ingénierie dirigée par les modèles** — pourquoi « coder d'abord » ne suffit plus (coût des erreurs tardives, règles métier dispersées dans le code), ce qu'est un modèle (représentation, simplification, finalité), modèles descriptifs et prescriptifs, contemplatifs et productifs, l'IDM : définition, apports et limites, la pile à quatre niveaux de l'OMG (M0 monde réel, M1 modèle, M2 métamodèle, M3 MOF/Ecore), « instance de » et « conforme à », vérification de conformité, la même pile dans les mondes UML, Java, XML et bases de données, Ecore et XMI.
2. **Architecture dirigée par les modèles (MDA)** — séparer le métier de la plateforme, la formule *PIM + PDM ⇒ PSM ⇒ Code*, CIM (exigences), PIM (solution indépendante de la plateforme, avec contraintes OCL), PDM (description de la plateforme), PSM (Java/JPA et relationnel), traçabilité des exigences jusqu'au code, les six transformations MDA (raffinement, projection, migration, génération de code, rétro-ingénierie), taxonomie (endogène/exogène, horizontale/verticale, M2M/M2T/T2M), les trois approches de transformation : par template (XSLT, Acceleo), par programmation (Java + EMF) et par modélisation (ATL, QVT).
3. **Génération de code par template avec Acceleo** — pourquoi générer du code, le standard MOFM2T, structure d'un module Acceleo (`[module]`, `[template]`, `@main`, `[file]`), navigation dans un modèle Ecore avec OCL, `[for]` et séparateurs, `[if]`, `[let]`, `[query]` (correspondance des types comme PDM), un fichier par classe, zones protégées, étude de cas complète : générer des classes Python, un script SQL (clés primaires et étrangères) et des classes Java à partir de `library.ecore`, erreurs fréquentes et bonnes pratiques.
4. **Transformation par programmation** — génération impérative et génération par template, création d'un projet Java avec les bibliothèques EMF, chargement d'un modèle avec un `ResourceSet`, des concepts Ecore à l'API EMF (`getEClassifiers()`, `getEAttributes()`, `isMany()`, `isContainment()`), écriture pas à pas d'un générateur, `Library2Python`, `Library2SQL` et `Library2Java`, zones protégées programmées, PyEcore, transformation de modèle à modèle par programmation, template ou programmation ?
5. **Transformation de modèle à modèle avec ATL** — les transformations M2M et leur place dans MDA (PIM → PSM), structure d'un module ATL (en-tête, helpers, règles), règles déclaratives (matched rules : motif source, filtre, motif cible, liaisons `<-`), helpers d'opération et d'attribut, les trois phases d'exécution et la résolution automatique par la trace, l'étude de cas `Families2Persons` de bout en bout dans Eclipse, `Class2Relational`, règles à plusieurs éléments cibles, règles lazy et called, erreurs fréquentes, ATL, Acceleo ou Java ?

### Polycopié

Le polycopié, *Ingénierie Dirigée par les Modèles : du modèle au code*, suit les cours et ajoute deux chapitres sur la métamodélisation avec EMF/Ecore et sur OCL, mis en pratique en TD et en TP.

1. Introduction à l'ingénierie dirigée par les modèles
2. Métamodélisation avec EMF et Ecore (EClass, EAttribute, EReference, containment, multiplicités, références opposées, héritage, `.genmodel` et API Java générée, XMI, éditeurs Sirius)
3. Le langage de contraintes OCL : contexte et `self`, navigation (1, 0..1, \*, associations réflexives, compositions), héritage et opérations sur les types, collections et itérateurs, invariants, pré- et post-conditions, `def`, `derive`, `init`, `body`, OCL au niveau du métamodèle
4. Architecture dirigée par les modèles (MDA)
5. Transformation de modèle vers texte par template avec Acceleo
6. Transformation par programmation (Java et API EMF)
7. Transformation de modèle à modèle avec ATL

Annexes : corrigés de tous les exercices et quiz ; aide-mémoire (OCL, Acceleo 3, API EMF, ATL) et glossaire.

## Travaux dirigés (TD)

|    | TD | Lien |
|:---|:-----------|:-----|
| 1  | Modèles et métamodèles : les niveaux M0–M3, la conformité | [TD1](/viewer/?d=aWRtfFREX0lETV8yMDI3X00wX00zfHBkZnxURCAxIOKAlCBNb2TDqGxlcyBldCBtw6l0YW1vZMOobGVz&l=fr) |
| 2  | Architecture dirigée par les modèles : du CIM au PSM | [TD2](/viewer/?d=aWRtfFREX01EQV8yMDI3fHBkZnxURCAyIOKAlCBBcmNoaXRlY3R1cmUgZGlyaWfDqWUgcGFyIGxlcyBtb2TDqGxlcw&l=fr) |
| 3  | Génération de code avec Acceleo (étude de cas bibliothèque) | [TD3](/viewer/?d=aWRtfFREX0FjY2VsZW9fTGlicmFyeV8yMDI3fHBkZnxURCAzIOKAlCBHw6luw6lyYXRpb24gZGUgY29kZSBhdmVjIEFjY2VsZW8&l=fr) |
| 4  | MDA et Acceleo : exercices combinés | [TD4](/viewer/?d=aWRtfFREX01EQV9BY2NlbGVvXzIwMjd8cGRmfFREIDQg4oCUIE1EQSBldCBBY2NlbGVv&l=fr) |
| 5  | Transformation par programmation avec l'API EMF (étude de cas bibliothèque) | [TD5](/viewer/?d=aWRtfFREX1Byb2dyYW1tYXRpb25fTGlicmFyeV8yMDI3fHBkZnxURCA1IOKAlCBUcmFuc2Zvcm1hdGlvbiBwYXIgcHJvZ3JhbW1hdGlvbg&l=fr) |
| 6  | Transformation de modèle à modèle avec ATL : `Families2Persons` | [TD6](/viewer/?d=aWRtfFREX0FUTF9GYW1pbGllc18yMDI3fHBkZnxURCA2IOKAlCBUcmFuc2Zvcm1hdGlvbiBhdmVjIEFUTA&l=fr) |

## Travaux pratiques (TP)

Les TP se font dans Eclipse Modeling Tools.

|    | TP | Lien |
|:---|:----|:-----|
| 1  | Métamodélisation avec EMF/Ecore et Obeo Designer : construire un métamodèle, générer son API Java, créer un modèle (`.xmi`) et un éditeur graphique | [TP1](/viewer/?d=aWRtfFRQX0lETV8yMDI3X0VNRnxwZGZ8VFAgMSDigJQgTcOpdGFtb2TDqWxpc2F0aW9uIGF2ZWMgRU1GL0Vjb3Jl&l=fr) |
| 2  | Spécification de points de vue avec Sirius : nœuds, arcs, styles et palette d'édition | *bientôt disponible* |
| 3  | Génération de code avec Acceleo à partir du modèle `library.ecore` (Java et SQL) | *bientôt disponible* |
| 4  | Transformation par programmation (Ecore → code Python et Java avec l'API EMF) | *bientôt disponible* |
| 5  | Transformation par modélisation avec ATL : `Families2Persons` | *bientôt disponible* |

## Références

### Livres

1. M. Brambilla, J. Cabot, M. Wimmer, *Model-Driven Software Engineering in Practice*, 2e éd., Morgan & Claypool, 2017
2. D. Steinberg, F. Budinsky, M. Paternostro, E. Merks, *EMF: Eclipse Modeling Framework*, 2e éd., Addison-Wesley, 2008
3. J. Warmer, A. Kleppe, *The Object Constraint Language: Getting Your Models Ready for MDA*, 2e éd., Addison-Wesley, 2003

### Ressources en ligne

1. [OMG Model Driven Architecture](https://www.omg.org/mda/)
2. [Eclipse Modeling Framework (EMF)](https://eclipse.dev/modeling/emf/)
3. [Eclipse OCL](https://eclipse.dev/modeling/mdt/ocl/)
4. [Acceleo](https://eclipse.dev/acceleo/)
5. [Le langage de transformation ATL](https://eclipse.dev/atl/)
6. [Sirius](https://eclipse.dev/sirius/)
7. [PyEcore](https://github.com/pyecore/pyecore), EMF/Ecore pour Python
