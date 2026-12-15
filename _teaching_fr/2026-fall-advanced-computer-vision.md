---
title: "Vision par ordinateur avancée"
collection: teaching_fr
order: 7
type: "Cours de cycle ingénieur"
permalink: /fr/teaching/2026-fall-advanced-computer-vision
translation: /teaching/2026-fall-advanced-computer-vision
venue: "ENSIAS, Université Mohammed V de Rabat"
date: 2026-09-15
location: "Rabat, Maroc"
---
Ce cours va au-delà de la classification d'images pour aborder les grandes tâches de la vision par ordinateur moderne : détection d'objets, segmentation, vision 3D, vidéo et modèles génératifs. Les TP utilisent Python, OpenCV et TensorFlow/Keras.

## Prérequis
- Le [cours de deep learning](/fr/teaching/2026-fall-deep-learning) (CNN, entraînement, transfer learning)
- Python, NumPy, algèbre linéaire

## Cours

|    | Cours                                               | Slides | Vidéo     |
|:---|:----------------------------------------------------|--------|-----------|
| 1  | Formation des images, filtrage et caractéristiques (rappels d'OpenCV) | [PDF] | [Youtube] |
| 2  | Architectures CNN pour la vision (ResNet, EfficientNet) | [PDF]  | [Youtube] |
| 3  | Détection d'objets (famille R-CNN, YOLO, SSD)       | [PDF]  | [Youtube] |
| 4  | Segmentation sémantique et d'instances (U-Net, Mask R-CNN) | [PDF] | [Youtube] |
| 5  | Vision transformers et apprentissage auto-supervisé | [PDF]  | [Youtube] |
| 6  | Analyse vidéo et reconnaissance d'actions           | [PDF]  | [Youtube] |
| 7  | Vision 3D : géométrie, profondeur, nuages de points et descripteurs de formes 3D | [PDF] | [Youtube] |
| 8  | Modèles génératifs pour la vision (GAN, diffusion)  | [PDF]  | [Youtube] |
| 9  | Vision efficace sur dispositifs embarqués (quantification, élagage, TensorFlow Lite) | [PDF] | [Youtube] |
| 10 | Analyse d'images médicales : une étude de cas       | [PDF]  | [Youtube] |

## Travaux pratiques

|    | TP                                         | Tutoriels/TP   | Corrigés |
|:---|:-------------------------------------------|----------------|-----------|
| 1  | Traitement d'images avec OpenCV            | [Tutoriel](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html) | [Sol] |
| 2  | Transfer learning et fine-tuning           | [Tutoriel](https://www.tensorflow.org/tutorials/images/transfer_learning) | [Sol] |
| 3  | Détection d'objets                         | [TP] | [Sol] |
| 4  | Segmentation d'images avec U-Net           | [Tutoriel](https://www.tensorflow.org/tutorials/images/segmentation) | [Sol] |
| 5  | Vision transformer                         | [Exemples](https://keras.io/examples/vision/) | [Sol] |
| 6  | Déployer un modèle de vision avec TensorFlow Lite | [TP] | [Sol] |

## Mini-projet
En groupes, les étudiants réalisent une application de vision de bout en bout (détection, segmentation ou analyse 3D) sur un jeu de données réel et présentent leurs résultats.

## Ressources
1. [Computer Vision: Algorithms and Applications (R. Szeliski, gratuit en ligne)](https://szeliski.org/Book/)
2. [Notes du cours Stanford CS231n](https://cs231n.github.io/)
3. [Documentation d'OpenCV](https://docs.opencv.org/)
4. [Exemples Keras de vision par ordinateur](https://keras.io/examples/vision/)
