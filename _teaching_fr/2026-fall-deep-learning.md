---
title: "Deep learning"
collection: teaching_fr
order: 2
permalink: /fr/teaching/2026-fall-deep-learning
translation: /teaching/2026-fall-deep-learning
date: 2026-10-01
location: "Rabat, Maroc"
---
Ce cours de deep learning fait suite au cours de machine learning. Il présente les réseaux de neurones depuis leurs fondements, du perceptron et de la rétropropagation jusqu'aux réseaux convolutifs, à l'apprentissage par transfert et aux réseaux récurrents, avec des TP pratiques en TensorFlow/Keras.

# Bienvenue
Le cours s'appuie sur des notebooks Jupyter pour expérimenter chaque modèle et chaque technique d'entraînement. Vous apprendrez comment fonctionnent les réseaux profonds, comment les entraîner de façon fiable et comment les appliquer aux images, aux séquences et au texte.

## Prérequis
- Le [cours de machine learning](/fr/teaching/2014-spring-teaching-1) (évaluation des modèles, régression, descente de gradient)
- Python et NumPy
- Algèbre linéaire, bases d'analyse et de probabilités

## Cours
### Polycopié et examens corrigés

Les deux documents s'affichent dans une liseuse en ligne, en lecture seule.

| Document | Description | Lien |
|:---|:---|:---|
| Polycopié | 10 chapitres avec exercices et corrigés | [PDF](/viewer/?d=ZGx8U3VwcG9ydF9EZWVwTGVhcm5pbmd8cGRmfERlZXAgbGVhcm5pbmcg4oCUIHBvbHljb3Bpw6k&l=fr) |
| Examens corrigés | Sujets d'examens des années précédentes, avec corrigés détaillés | [PDF](/viewer/?d=ZGx8RXhhbWVuc19jb3JyaWdlc19ETHxwZGZ8RGVlcCBsZWFybmluZyDigJQgZXhhbWVucyBjb3JyaWfDqXM&l=fr) |

### Slides

Les slides et les tutoriels s'affichent dans une liseuse en ligne, en lecture seule. Le cours 7 est accompagné d'une vidéo et d'un tutoriel TensorFlow sur l'apprentissage par transfert. Chaque cours renvoie à une lecture conseillée dans le livre gratuit *Dive into Deep Learning*.

|    | Cours | Slides | Tutoriel | Vidéo | Lecture |
|:---|:------|:-------|:---------|:------|:--------|
| 1  | Introduction au deep learning | [PDF](/viewer/?d=ZGwtY291cnNlfEwxX0ludHJvZHVjdGlvbnxwZGZ8Q291cnMgMSDigJQgSW50cm9kdWN0aW9uIGF1IGRlZXAgbGVhcm5pbmc&l=fr) | [Tutoriel 1](/viewer/?d=ZGwtdHV0b3JpYWx8TDFfVHV0b3JpYWxfSW50cm9kdWN0aW9ufG5ifFR1dG9yaWVsIDEg4oCUIEludHJvZHVjdGlvbiBhdSBkZWVwIGxlYXJuaW5n&l=fr) |  | [D2L ch. 1](https://d2l.ai/chapter_introduction/index.html) |
| 2  | Perceptron simple et perceptron multicouche | [PDF](/viewer/?d=ZGwtY291cnNlfEwyX1BlcmNlcHRyb25fTUxQfHBkZnxDb3VycyAyIOKAlCBQZXJjZXB0cm9uIHNpbXBsZSBldCBwZXJjZXB0cm9uIG11bHRpY291Y2hl&l=fr) | [Tutoriel 2](/viewer/?d=ZGwtdHV0b3JpYWx8TDJfVHV0b3JpYWxfUGVyY2VwdHJvbl9NTFB8bmJ8VHV0b3JpZWwgMiDigJQgUGVyY2VwdHJvbiBzaW1wbGUgZXQgcGVyY2VwdHJvbiBtdWx0aWNvdWNoZQ&l=fr) |  | [D2L ch. 5](https://d2l.ai/chapter_multilayer-perceptrons/index.html) |
| 3  | Rétropropagation et différentiation automatique | [PDF](/viewer/?d=ZGwtY291cnNlfEwzX1JldHJvcHJvcGFnYXRpb258cGRmfENvdXJzIDMg4oCUIFLDqXRyb3Byb3BhZ2F0aW9uIGV0IGRpZmbDqXJlbnRpYXRpb24gYXV0b21hdGlxdWU&l=fr) | [Tutoriel 3](/viewer/?d=ZGwtdHV0b3JpYWx8TDNfVHV0b3JpYWxfUmV0cm9wcm9wYWdhdGlvbnxuYnxUdXRvcmllbCAzIOKAlCBSw6l0cm9wcm9wYWdhdGlvbiBldCBkaWZmw6lyZW50aWF0aW9uIGF1dG9tYXRpcXVl&l=fr) |  | [D2L 5.3](https://d2l.ai/chapter_multilayer-perceptrons/backprop.html) |
| 4  | Optimisation (SGD, momentum, Adam, planification du taux d'apprentissage) | [PDF](/viewer/?d=ZGwtY291cnNlfEw0X09wdGltaXNhdGlvbnxwZGZ8Q291cnMgNCDigJQgT3B0aW1pc2F0aW9uIChTR0QsIG1vbWVudHVtLCBBZGFtLCBwbGFuaWZpY2F0aW9uIGR1IHRhdXggZCdhcHByZW50aXNzYWdlKQ&l=fr) | [Tutoriel 4](/viewer/?d=ZGwtdHV0b3JpYWx8TDRfVHV0b3JpYWxfT3B0aW1pc2F0aW9ufG5ifFR1dG9yaWVsIDQg4oCUIE9wdGltaXNhdGlvbiAoU0dELCBtb21lbnR1bSwgQWRhbSwgcGxhbmlmaWNhdGlvbiBkdSB0YXV4IGQnYXBwcmVudGlzc2FnZSk&l=fr) |  | [D2L ch. 12](https://d2l.ai/chapter_optimization/index.html) |
| 5  | Régularisation (weight decay, dropout, batch normalization, augmentation) | [PDF](/viewer/?d=ZGwtY291cnNlfEw1X1JlZ3VsYXJpc2F0aW9ufHBkZnxDb3VycyA1IOKAlCBSw6lndWxhcmlzYXRpb24gKHdlaWdodCBkZWNheSwgZHJvcG91dCwgYmF0Y2ggbm9ybWFsaXphdGlvbiwgYXVnbWVudGF0aW9uKQ&l=fr) | [Tutoriel 5](/viewer/?d=ZGwtdHV0b3JpYWx8TDVfVHV0b3JpYWxfUmVndWxhcmlzYXRpb258bmJ8VHV0b3JpZWwgNSDigJQgUsOpZ3VsYXJpc2F0aW9uICh3ZWlnaHQgZGVjYXksIGRyb3BvdXQsIGJhdGNoIG5vcm1hbGl6YXRpb24sIGF1Z21lbnRhdGlvbik&l=fr) |  | [D2L 3.7](https://d2l.ai/chapter_linear-regression/weight-decay.html), [D2L 5.6](https://d2l.ai/chapter_multilayer-perceptrons/dropout.html) |
| 6  | Réseaux de neurones convolutifs (CNN) | [PDF](/viewer/?d=ZGwtY291cnNlfEw2X0NOTnxwZGZ8Q291cnMgNiDigJQgUsOpc2VhdXggZGUgbmV1cm9uZXMgY29udm9sdXRpZnMgKENOTik&l=fr) | [Tutoriel 6](/viewer/?d=ZGwtdHV0b3JpYWx8TDZfVHV0b3JpYWxfQ05OfG5ifFR1dG9yaWVsIDYg4oCUIFLDqXNlYXV4IGRlIG5ldXJvbmVzIGNvbnZvbHV0aWZzIChDTk4p&l=fr) |  | [D2L ch. 7](https://d2l.ai/chapter_convolutional-neural-networks/index.html) |
| 7  | Architectures CNN modernes et apprentissage par transfert | [PDF](/viewer/?d=ZGwtY291cnNlfEw3X0FyY2hpdGVjdHVyZXNfVHJhbnNmZXJMZWFybmluZ3xwZGZ8Q291cnMgNyDigJQgQXJjaGl0ZWN0dXJlcyBDTk4gbW9kZXJuZXMgZXQgYXBwcmVudGlzc2FnZSBwYXIgdHJhbnNmZXJ0&l=fr) | [Tutoriel 7](/viewer/?d=ZGwtdHV0b3JpYWx8TDdfVHV0b3JpYWxfQXJjaGl0ZWN0dXJlc19UcmFuc2ZlcnxuYnxUdXRvcmllbCA3IOKAlCBBcmNoaXRlY3R1cmVzIENOTiBtb2Rlcm5lcyBldCBhcHByZW50aXNzYWdlIHBhciB0cmFuc2ZlcnQ&l=fr) | [▶ Transfer learning](/viewer/?d=ZGx8ZGwtdHJhbnNmZXItbGVhcm5pbmd8dmlkZW98Q291cnMgNyDigJQgVHJhbnNmZXIgbGVhcm5pbmcgKHZpZMOpbyk&l=fr), [Tutoriel TensorFlow](https://www.tensorflow.org/tutorials/images/transfer_learning) | [D2L ch. 8](https://d2l.ai/chapter_convolutional-modern/index.html) |
| 8  | Réseaux de neurones récurrents (RNN, LSTM, GRU) | [PDF](/viewer/?d=ZGwtY291cnNlfEw4X1JOTl9MU1RNX0dSVXxwZGZ8Q291cnMgOCDigJQgUsOpc2VhdXggZGUgbmV1cm9uZXMgcsOpY3VycmVudHMgKFJOTiwgTFNUTSwgR1JVKQ&l=fr) | [Tutoriel 8](/viewer/?d=ZGwtdHV0b3JpYWx8TDhfVHV0b3JpYWxfUk5OX0xTVE1fR1JVfG5ifFR1dG9yaWVsIDgg4oCUIFLDqXNlYXV4IGRlIG5ldXJvbmVzIHLDqWN1cnJlbnRzIChSTk4sIExTVE0sIEdSVSk&l=fr) |  | [D2L ch. 9](https://d2l.ai/chapter_recurrent-neural-networks/index.html), [ch. 10](https://d2l.ai/chapter_recurrent-modern/index.html) |

### Contenu des cours
1. **Introduction au deep learning** — deep learning et apprentissage automatique classique : du pipeline de caractéristiques conçues à la main à l'apprentissage des représentations ; applications (vision, parole, texte, santé, industrie) ; mise en œuvre : données, tenseurs et outils (TensorFlow/Keras, Colab).
2. **Perceptron simple et perceptron multicouche** — brève histoire des neurones artificiels ; le perceptron simple : structure et activations, classification (portes logiques, Iris) et régression ; le perceptron multicouche et le problème du XOR ; fonctions d'activation (sigmoïde, tanh, ReLU, softmax) ; apprentissage d'un MLP ; TP : classification de MNIST.
3. **Rétropropagation et différentiation automatique** — le cycle d'apprentissage (propagation avant, perte, rétropropagation, mise à jour) ; la règle de dérivation en chaîne ; rétropropagation dans un perceptron multicouche ; un exemple complet pas à pas ; graphes de calcul ; différentiation automatique et `tf.GradientTape`.
4. **Optimisation** — le problème d'optimisation ; descente de gradient par lots, stochastique et par mini-lots ; le choix du taux d'apprentissage ; momentum et Nesterov ; méthodes adaptatives (AdaGrad, RMSProp, Adam) ; planification du taux d'apprentissage ; mise en œuvre avec Keras.
5. **Régularisation** — pourquoi régulariser ; régularisation explicite (L2 / weight decay, L1) ; régularisation empirique (dropout, batch normalization, augmentation de données, arrêt précoce) ; mise en œuvre avec Keras.
6. **Réseaux de neurones convolutifs** — pourquoi des réseaux convolutifs ; l'opération de convolution ; paramètres : remplissage, pas, canaux ; la couche de convolution ; le pooling ; architecture d'un CNN ; démonstration sur MNIST ; travail à faire : classification d'IRM cérébrales (figshare).
7. **Architectures CNN modernes et apprentissage par transfert** — de LeNet à DenseNet (AlexNet, VGG, Inception, ResNet, DenseNet, MobileNet) ; introduction à l'apprentissage par transfert ; les stratégies de transfert (extraction de caractéristiques, fine-tuning partiel et complet) et comment choisir ; un exemple d'implémentation avec Keras.
8. **Réseaux de neurones récurrents** — données séquentielles (signaux, séries temporelles, texte) ; le RNN simple ; rétropropagation dans le temps ; la cellule LSTM ; la cellule GRU ; architectures récurrentes (empilées, bidirectionnelles, séquence à séquence) ; application : classification des battements ECG.


## Travaux pratiques
Les TP utilisent TensorFlow 2 et son API Keras. Exécutez les notebooks en local ou lancez-les dans Google Colab (un GPU gratuit est disponible dans *Exécution > Modifier le type d'exécution*). Faites le tutoriel du cours correspondant *avant* la séance de TP. Énoncés et corrigés s'affichent dans une liseuse en ligne, en lecture seule.

|    | TP | Énoncé | Corrigé |
|:---|:---|:-------|:--------|
| 1  | MNIST : préparation des données, perceptron monocouche et multicouche avec l'API fonctionnelle ; caractéristiques HOG + SVM contre un MLP | [TP 1](/viewer/?d=ZGwtdHB8TDFfVFBfSW50cm9kdWN0aW9uX2Vub25jZXxuYnxUUCAxIOKAlCBJbnRyb2R1Y3Rpb24gYXUgZGVlcCBsZWFybmluZw&l=fr) | [Corrigé 1](/viewer/?d=ZGwtdHB8TDFfVFBfSW50cm9kdWN0aW9uX2NvcnJpZ2V8bmJ8VFAgMSDigJQgY29ycmlnw6k&l=fr) |
| 2  | Portes logiques avec un perceptron NumPy (ET, OU, NON-ET, XOR), Iris, puis un MLP sur MNIST | [TP 2](/viewer/?d=ZGwtdHB8TDJfVFBfUGVyY2VwdHJvbl9NTFBfZW5vbmNlfG5ifFRQIDIg4oCUIFBlcmNlcHRyb24gc2ltcGxlIGV0IHBlcmNlcHRyb24gbXVsdGljb3VjaGU&l=fr) | [Corrigé 2](/viewer/?d=ZGwtdHB8TDJfVFBfUGVyY2VwdHJvbl9NTFBfY29ycmlnZXxuYnxUUCAyIOKAlCBjb3JyaWfDqQ&l=fr) |
| 3  | Un MLP 784-64-10 entièrement en NumPy sur MNIST, vérification numérique du gradient, `GradientTape` | [TP 3](/viewer/?d=ZGwtdHB8TDNfVFBfUmV0cm9wcm9wYWdhdGlvbl9lbm9uY2V8bmJ8VFAgMyDigJQgUsOpdHJvcHJvcGFnYXRpb24gZXQgZGlmZsOpcmVudGlhdGlvbiBhdXRvbWF0aXF1ZQ&l=fr) | [Corrigé 3](/viewer/?d=ZGwtdHB8TDNfVFBfUmV0cm9wcm9wYWdhdGlvbl9jb3JyaWdlfG5ifFRQIDMg4oCUIGNvcnJpZ8Op&l=fr) |
| 4  | Momentum et Adam en NumPy, test de plage du taux d'apprentissage, comparaison des optimiseurs et des calendriers sur MNIST | [TP 4](/viewer/?d=ZGwtdHB8TDRfVFBfT3B0aW1pc2F0aW9uX2Vub25jZXxuYnxUUCA0IOKAlCBPcHRpbWlzYXRpb24gKFNHRCwgbW9tZW50dW0sIEFkYW0sIHBsYW5pZmljYXRpb24gZHUgdGF1eCBkJ2FwcHJlbnRpc3NhZ2Up&l=fr) | [Corrigé 4](/viewer/?d=ZGwtdHB8TDRfVFBfT3B0aW1pc2F0aW9uX2NvcnJpZ2V8bmJ8VFAgNCDigJQgY29ycmlnw6k&l=fr) |
| 5  | Plant Seedlings (12 espèces) : diagnostic du surapprentissage, L2, dropout, batch normalization et augmentation | [TP 5](/viewer/?d=ZGwtdHB8TDVfVFBfUmVndWxhcmlzYXRpb25fZW5vbmNlfG5ifFRQIDUg4oCUIFLDqWd1bGFyaXNhdGlvbiAod2VpZ2h0IGRlY2F5LCBkcm9wb3V0LCBiYXRjaCBub3JtYWxpemF0aW9uLCBhdWdtZW50YXRpb24p&l=fr) | [Corrigé 5](/viewer/?d=ZGwtdHB8TDVfVFBfUmVndWxhcmlzYXRpb25fY29ycmlnZXxuYnxUUCA1IOKAlCBjb3JyaWfDqQ&l=fr) |
| 6  | IRM de tumeurs cérébrales (figshare) : méningiome, gliome ou tumeur hypophysaire avec un CNN | [TP 6](/viewer/?d=ZGwtdHB8TDZfVFBfQ05OX2Vub25jZXxuYnxUUCA2IOKAlCBSw6lzZWF1eCBkZSBuZXVyb25lcyBjb252b2x1dGlmcyAoQ05OKQ&l=fr) | [Corrigé 6](/viewer/?d=ZGwtdHB8TDZfVFBfQ05OX2NvcnJpZ2V8bmJ8VFAgNiDigJQgY29ycmlnw6k&l=fr) |
| 7  | Freiburg Groceries : les trois stratégies d'apprentissage par transfert avec MobileNetV2 | [TP 7](/viewer/?d=ZGwtdHB8TDdfVFBfQXJjaGl0ZWN0dXJlc19UcmFuc2Zlcl9lbm9uY2V8bmJ8VFAgNyDigJQgQXJjaGl0ZWN0dXJlcyBDTk4gbW9kZXJuZXMgZXQgYXBwcmVudGlzc2FnZSBwYXIgdHJhbnNmZXJ0&l=fr) | [Corrigé 7](/viewer/?d=ZGwtdHB8TDdfVFBfQXJjaGl0ZWN0dXJlc19UcmFuc2Zlcl9jb3JyaWdlfG5ifFRQIDcg4oCUIGNvcnJpZ8Op&l=fr) |
| 8  | Arythmies cardiaques : classification des battements ECG (5 classes AAMI), entraînement sur MIT-BIH et test inter-patients puis sur INCART | [TP 8](/viewer/?d=ZGwtdHB8TDhfVFBfUk5OX0xTVE1fR1JVX2Vub25jZXxuYnxUUCA4IOKAlCBSw6lzZWF1eCBkZSBuZXVyb25lcyByw6ljdXJyZW50cyAoUk5OLCBMU1RNLCBHUlUp&l=fr) | [Corrigé 8](/viewer/?d=ZGwtdHB8TDhfVFBfUk5OX0xTVE1fR1JVX2NvcnJpZ2V8bmJ8VFAgOCDigJQgY29ycmlnw6k&l=fr) |


## Mini-projet
Par groupes de 2 ou 3, les étudiants appliquent le deep learning à un jeu de données de leur choix (images, texte, séries temporelles ou audio). Livrables : un notebook contenant toute la chaîne (données, modèle, entraînement, évaluation) et une courte présentation.


## Ressources
### Livres conseillés (gratuits en ligne)
1. [Dive into Deep Learning (A. Zhang et al.)](https://d2l.ai/)
2. [Deep Learning (I. Goodfellow, Y. Bengio, A. Courville)](https://www.deeplearningbook.org/)
3. [Understanding Deep Learning (S. Prince)](https://udlbook.github.io/udlbook/)
4. [Mathematics for Machine Learning (M.P. Deisenroth et al.)](https://mml-book.github.io/book/mml-book.pdf)

### Ressources conseillées
1. [Les tutoriels officiels de TensorFlow](https://www.tensorflow.org/tutorials)
2. [Exemples de code Keras](https://keras.io/examples/)
3. [Stanford CS231n : CNNs for Visual Recognition (notes de cours)](https://cs231n.github.io/)
4. [Cours accéléré de machine learning de Google](https://developers.google.com/machine-learning/crash-course?hl=fr)
