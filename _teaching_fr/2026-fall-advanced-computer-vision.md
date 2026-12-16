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
Ce cours fait suite au cours de deep learning et couvre les trois grandes tâches de la vision par ordinateur moderne : classification d'images, détection d'objets et segmentation, jusqu'aux vision transformers et à l'apprentissage auto-supervisé. Les TP utilisent TensorFlow 2 / Keras et Ultralytics YOLO.

## Prérequis
- Le [cours de deep learning](/fr/teaching/2026-fall-deep-learning) (CNN, entraînement, transfer learning)
- Python, NumPy, algèbre linéaire

## Cours
### Polycopié

Le polycopié s'affiche dans un lecteur en ligne, en lecture seule.

| Document | Description | Lien |
|:---|:---|:---|
| Polycopié | 5 chapitres (81 pages) avec exemples, code Keras, exercices corrigés et bibliographie | [PDF](/viewer/?d=Y3YtY291cnNlfFBvbHljb3BpZV9WaXNpb25fQXZhbmNlZXxwZGZ8VmlzaW9uIHBhciBvcmRpbmF0ZXVyIGF2YW5jw6llIOKAlCBwb2x5Y29wacOp&l=fr) |

### Supports de cours

Les supports et les tutoriels s'affichent dans un lecteur en ligne, en lecture seule.

|    | Cours | Slides | Tutoriel | Lecture |
|:---|:------|:-------|:---------|:--------|
| 1  | Introduction à la vision par ordinateur par le deep learning | [PDF](/viewer/?d=Y3YtY291cnNlfENWMV9JbnRyb2R1Y3Rpb258cGRmfENvdXJzIDEg4oCUIEludHJvZHVjdGlvbiDDoCBsYSB2aXNpb24gcGFyIG9yZGluYXRldXIgcGFyIGxlIGRlZXAgbGVhcm5pbmc&l=fr) | [Tutoriel 1](/viewer/?d=Y3YtdHV0b3JpYWx8Q1YxX1R1dG9yaWFsX0ludHJvZHVjdGlvbnxuYnxUdXRvcmllbCAxIOKAlCBJbnRyb2R1Y3Rpb24gw6AgbGEgdmlzaW9uIHBhciBvcmRpbmF0ZXVyIHBhciBsZSBkZWVwIGxlYXJuaW5n&l=fr) | [CS231n: CNNs](https://cs231n.github.io/convolutional-networks/), [D2L ch. 7](https://d2l.ai/chapter_convolutional-neural-networks/index.html) |
| 2  | Classification par les architectures CNN pour la vision (ResNet, EfficientNet) | [PDF](/viewer/?d=Y3YtY291cnNlfENWMl9DbGFzc2lmaWNhdGlvbnxwZGZ8Q291cnMgMiDigJQgQ2xhc3NpZmljYXRpb24gcGFyIGxlcyBhcmNoaXRlY3R1cmVzIENOTiBwb3VyIGxhIHZpc2lvbiAoUmVzTmV0LCBFZmZpY2llbnROZXQp&l=fr) | [Tutoriel 2](/viewer/?d=Y3YtdHV0b3JpYWx8Q1YyX1R1dG9yaWFsX0FyY2hpdGVjdHVyZXN8bmJ8VHV0b3JpZWwgMiDigJQgQ2xhc3NpZmljYXRpb24gcGFyIGxlcyBhcmNoaXRlY3R1cmVzIENOTiBwb3VyIGxhIHZpc2lvbiAoUmVzTmV0LCBFZmZpY2llbnROZXQp&l=fr) | [D2L ch. 8](https://d2l.ai/chapter_convolutional-modern/index.html) |
| 3  | Détection d'objets (famille R-CNN, YOLO, SSD) | [PDF](/viewer/?d=Y3YtY291cnNlfENWM19EZXRlY3Rpb258cGRmfENvdXJzIDMg4oCUIETDqXRlY3Rpb24gZCdvYmpldHMgKGZhbWlsbGUgUi1DTk4sIFlPTE8sIFNTRCk&l=fr) | [Tutoriel 3](/viewer/?d=Y3YtdHV0b3JpYWx8Q1YzX1R1dG9yaWFsX0RldGVjdGlvbnxuYnxUdXRvcmllbCAzIOKAlCBEw6l0ZWN0aW9uIGQnb2JqZXRzIChmYW1pbGxlIFItQ05OLCBZT0xPLCBTU0Qp&l=fr) | [D2L 14.3–14.8](https://d2l.ai/chapter_computer-vision/bounding-box.html) |
| 4  | Segmentation sémantique et d'instances (U-Net, Mask R-CNN) | [PDF](/viewer/?d=Y3YtY291cnNlfENWNF9TZWdtZW50YXRpb258cGRmfENvdXJzIDQg4oCUIFNlZ21lbnRhdGlvbiBzw6ltYW50aXF1ZSBldCBkJ2luc3RhbmNlcyAoVS1OZXQsIE1hc2sgUi1DTk4p&l=fr) | [Tutoriel 4](/viewer/?d=Y3YtdHV0b3JpYWx8Q1Y0X1R1dG9yaWFsX1NlZ21lbnRhdGlvbnxuYnxUdXRvcmllbCA0IOKAlCBTZWdtZW50YXRpb24gc8OpbWFudGlxdWUgZXQgZCdpbnN0YW5jZXMgKFUtTmV0LCBNYXNrIFItQ05OKQ&l=fr) | [D2L 14.9–14.11](https://d2l.ai/chapter_computer-vision/semantic-segmentation-and-dataset.html) |
| 5  | Vision transformers et apprentissage auto-supervisé | [PDF](/viewer/?d=Y3YtY291cnNlfENWNV9WaVRfQXV0b1N1cGVydmlzZXxwZGZ8Q291cnMgNSDigJQgVmlzaW9uIHRyYW5zZm9ybWVycyBldCBhcHByZW50aXNzYWdlIGF1dG8tc3VwZXJ2aXPDqQ&l=fr) | [Tutoriel 5](/viewer/?d=Y3YtdHV0b3JpYWx8Q1Y1X1R1dG9yaWFsX1ZpVHxuYnxUdXRvcmllbCA1IOKAlCBWaXNpb24gdHJhbnNmb3JtZXJzIGV0IGFwcHJlbnRpc3NhZ2UgYXV0by1zdXBlcnZpc8Op&l=fr) | [D2L 11.8](https://d2l.ai/chapter_attention-mechanisms-and-transformers/vision-transformer.html) |

### Contenu des cours
1. **Introduction à la vision par deep learning** — les tâches de la vision (classification, détection, segmentation) ; l'image comme tenseur ; des filtres conçus à la main aux convolutions apprises ; le défi ImageNet et la rupture du deep learning ; chaîne de données et augmentation ; interpréter un CNN (filtres appris, Grad-CAM).
2. **Architectures CNN pour la vision** — le problème de dégradation et l'apprentissage résiduel (ResNet, blocs bottleneck) ; convolutions séparables en profondeur et MobileNet ; squeeze-and-excitation ; EfficientNet et la mise à l'échelle composée (MBConv) ; choisir un backbone : exactitude, taille et latence ; transfert, fine-tuning et augmentation au test.
3. **Détection d'objets** — boîtes, formats et IoU ; suppression des non-maxima ; détecteurs à deux étapes (R-CNN, Fast R-CNN, Faster R-CNN, ancres et RPN) ; détecteurs à une étape (YOLO, SSD, focal loss et RetinaNet) ; régression des boîtes ; évaluation par courbes précision-rappel, AP et mAP.
4. **Segmentation sémantique et d'instances** — segmentation sémantique, d'instances et panoptique ; réseaux entièrement convolutifs ; suréchantillonnage (convolutions transposées et dilatées) ; U-Net et connexions de saut ; pertes et métriques (entropie croisée, Dice, IoU, mIoU) ; Mask R-CNN et RoIAlign ; segmentation d'instances avec YOLO.
5. **Vision transformers et apprentissage auto-supervisé** — auto-attention et attention multi-têtes ; le Vision Transformer (patchs, jeton [CLS], plongements de position) ; biais inductifs et besoin en données ; apprentissage auto-supervisé : méthodes contrastives (SimCLR, NT-Xent), modélisation d'images masquées (MAE) ; évaluation linéaire et fine-tuning.

## Travaux pratiques
Les TP utilisent TensorFlow 2 et son API Keras ; les cours 3 et 4 utilisent aussi [Ultralytics YOLO](https://docs.ultralytics.com/). Exécutez les notebooks dans Google Colab avec un GPU (*Exécution > Modifier le type d'exécution*). Faites le tutoriel du cours correspondant *avant* la séance de TP. Les énoncés et les corrigés s'affichent dans un lecteur en ligne, en lecture seule.

|    | TP | Énoncé | Corrigé |
|:---|:---|:-------|:--------|
| 1  | CIFAR-10 : un CNN de zéro, augmentation de données, matrice de confusion et Grad-CAM | [TP 1](/viewer/?d=Y3YtdHB8Q1YxX1RQX0ludHJvZHVjdGlvbl9lbm9uY2V8bmJ8VFAgMSDigJQgSW50cm9kdWN0aW9uIMOgIGxhIHZpc2lvbiBwYXIgb3JkaW5hdGV1ciBwYXIgbGUgZGVlcCBsZWFybmluZw&l=fr) | [Corrigé 1](/viewer/?d=Y3YtdHB8Q1YxX1RQX0ludHJvZHVjdGlvbl9jb3JyaWdlfG5ifFRQIDEg4oCUIGNvcnJpZ8Op&l=fr) |
| 2  | tf_flowers : transfert avec ResNet50, MobileNetV2 et EfficientNetB0 (exactitude, taille, latence), fine-tuning, label smoothing, augmentation au test | [TP 2](/viewer/?d=Y3YtdHB8Q1YyX1RQX0FyY2hpdGVjdHVyZXNfZW5vbmNlfG5ifFRQIDIg4oCUIENsYXNzaWZpY2F0aW9uIHBhciBsZXMgYXJjaGl0ZWN0dXJlcyBDTk4gcG91ciBsYSB2aXNpb24gKFJlc05ldCwgRWZmaWNpZW50TmV0KQ&l=fr) | [Corrigé 2](/viewer/?d=Y3YtdHB8Q1YyX1RQX0FyY2hpdGVjdHVyZXNfY29ycmlnZXxuYnxUUCAyIOKAlCBjb3JyaWfDqQ&l=fr) |
| 3  | Calcul de l'AP et de la mAP à la main ; entraînement de YOLOv8n sur African Wildlife ; résolution et seuils ; analyse des faux positifs et faux négatifs | [TP 3](/viewer/?d=Y3YtdHB8Q1YzX1RQX0RldGVjdGlvbl9lbm9uY2V8bmJ8VFAgMyDigJQgRMOpdGVjdGlvbiBkJ29iamV0cyAoZmFtaWxsZSBSLUNOTiwgWU9MTywgU1NEKQ&l=fr) | [Corrigé 3](/viewer/?d=Y3YtdHB8Q1YzX1RQX0RldGVjdGlvbl9jb3JyaWdlfG5ifFRQIDMg4oCUIGNvcnJpZ8Op&l=fr) |
| 4  | Oxford-IIIT Pet : U-Net de zéro contre encodeur MobileNetV2, perte entropie croisée + Dice, erreurs aux contours ; segmentation d'instances avec YOLOv8-seg | [TP 4](/viewer/?d=Y3YtdHB8Q1Y0X1RQX1NlZ21lbnRhdGlvbl9lbm9uY2V8bmJ8VFAgNCDigJQgU2VnbWVudGF0aW9uIHPDqW1hbnRpcXVlIGV0IGQnaW5zdGFuY2VzIChVLU5ldCwgTWFzayBSLUNOTik&l=fr) | [Corrigé 4](/viewer/?d=Y3YtdHB8Q1Y0X1RQX1NlZ21lbnRhdGlvbl9jb3JyaWdlfG5ifFRQIDQg4oCUIGNvcnJpZ8Op&l=fr) |
| 5  | ViT contre CNN selon la quantité de données ; la perte NT-Xent ; pré-entraînement SimCLR et évaluation linéaire avec peu d'étiquettes | [TP 5](/viewer/?d=Y3YtdHB8Q1Y1X1RQX1ZpVF9BdXRvU3VwZXJ2aXNlX2Vub25jZXxuYnxUUCA1IOKAlCBWaXNpb24gdHJhbnNmb3JtZXJzIGV0IGFwcHJlbnRpc3NhZ2UgYXV0by1zdXBlcnZpc8Op&l=fr) | [Corrigé 5](/viewer/?d=Y3YtdHB8Q1Y1X1RQX1ZpVF9BdXRvU3VwZXJ2aXNlX2NvcnJpZ2V8bmJ8VFAgNSDigJQgY29ycmlnw6k&l=fr) |

## Mini-projet
En groupes, les étudiants réalisent une application de vision de bout en bout (classification, détection ou segmentation) sur un jeu de données réel et présentent leurs résultats.

## Ressources
1. [Computer Vision: Algorithms and Applications (R. Szeliski, gratuit en ligne)](https://szeliski.org/Book/)
2. [Dive into Deep Learning — chapitre Computer vision](https://d2l.ai/chapter_computer-vision/index.html)
3. [Notes du cours Stanford CS231n](https://cs231n.github.io/)
4. [Exemples Keras de vision par ordinateur](https://keras.io/examples/vision/)
5. [Documentation d'Ultralytics YOLO](https://docs.ultralytics.com/)
