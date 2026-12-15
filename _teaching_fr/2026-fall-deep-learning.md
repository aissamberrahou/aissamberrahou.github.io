---
title: "Deep learning"
collection: teaching_fr
order: 2
permalink: /fr/teaching/2026-fall-deep-learning
translation: /teaching/2026-fall-deep-learning
date: 2026-10-01
location: "Rabat, Maroc"
---
Ce cours de deep learning fait suite au cours de machine learning. Il présente les réseaux de neurones depuis leurs fondements, du perceptron et de la rétropropagation jusqu'aux réseaux convolutifs, aux réseaux récurrents et aux transformers, avec des TP pratiques en TensorFlow/Keras.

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

Les slides s'affichent dans une liseuse en ligne, en lecture seule, et certains cours sont accompagnés d'une vidéo. Chaque cours renvoie à une lecture conseillée dans le livre gratuit *Dive into Deep Learning*.

|    | Cours                                    | Slides | Vidéo | Lecture |
|:---|:-----------------------------------------|--------|-------|-----------|
| 1  | Introduction au deep learning            | [PDF](/viewer/?d=ZGx8TDAxX2ludHJvZHVjdGlvbnxwZGZ8Q291cnMgMSDigJQgSW50cm9kdWN0aW9uIGF1IGRlZXAgbGVhcm5pbmc&l=fr) | | [D2L ch. 1](https://d2l.ai/chapter_introduction/index.html) |
| 2  | Perceptron et perceptrons multicouches   | [PDF](/viewer/?d=ZGx8TDAyX3BlcmNlcHRyb25fbWxwfHBkZnxDb3VycyAyIOKAlCBQZXJjZXB0cm9uIGV0IHBlcmNlcHRyb25zIG11bHRpY291Y2hlcw&l=fr) | | [D2L ch. 5](https://d2l.ai/chapter_multilayer-perceptrons/index.html) |
| 3  | Rétropropagation et différentiation automatique | [PDF](/viewer/?d=ZGx8TDAzX2JhY2twcm9wX2F1dG9kaWZmfHBkZnxDb3VycyAzIOKAlCBSw6l0cm9wcm9wYWdhdGlvbiBldCBkaWZmw6lyZW50aWF0aW9uIGF1dG9tYXRpcXVl&l=fr) | | [D2L 5.3](https://d2l.ai/chapter_multilayer-perceptrons/backprop.html) |
| 4  | Optimisation (SGD, momentum, Adam, planification du taux d'apprentissage) | [PDF](/viewer/?d=ZGx8TDA0X29wdGltaXNhdGlvbnxwZGZ8Q291cnMgNCDigJQgT3B0aW1pc2F0aW9u&l=fr) | | [D2L ch. 12](https://d2l.ai/chapter_optimization/index.html) |
| 5  | Régularisation (weight decay, dropout, batch normalization) | [PDF](/viewer/?d=ZGx8TDA1X3JlZ3VsYXJpc2F0aW9ufHBkZnxDb3VycyA1IOKAlCBSw6lndWxhcmlzYXRpb24&l=fr) | | [D2L 3.7](https://d2l.ai/chapter_linear-regression/weight-decay.html), [D2L 5.6](https://d2l.ai/chapter_multilayer-perceptrons/dropout.html) |
| 6  | Réseaux de neurones convolutifs (CNN)    | [PDF](/viewer/?d=ZGx8TDA2X2NubnxwZGZ8Q291cnMgNiDigJQgUsOpc2VhdXggZGUgbmV1cm9uZXMgY29udm9sdXRpZnMgKENOTik&l=fr) | | [D2L ch. 7](https://d2l.ai/chapter_convolutional-neural-networks/index.html) |
| 7  | Architectures CNN modernes et transfer learning | [PDF](/viewer/?d=ZGx8TDA3X2Nubl9tb2Rlcm5lc190cmFuc2ZlcnR8cGRmfENvdXJzIDcg4oCUIEFyY2hpdGVjdHVyZXMgQ05OIG1vZGVybmVzIGV0IHRyYW5zZmVyIGxlYXJuaW5n&l=fr) | [▶ Transfer learning](/viewer/?d=ZGx8ZGwtdHJhbnNmZXItbGVhcm5pbmd8dmlkZW98Q291cnMgNyDigJQgVHJhbnNmZXIgbGVhcm5pbmcgKHZpZMOpbyk&l=fr) | [D2L ch. 8](https://d2l.ai/chapter_convolutional-modern/index.html) |
| 8  | Réseaux de neurones récurrents (RNN, LSTM, GRU) | [PDF](/viewer/?d=ZGx8TDA4X3Jubl9sc3RtX2dydXxwZGZ8Q291cnMgOCDigJQgUsOpc2VhdXggZGUgbmV1cm9uZXMgcsOpY3VycmVudHM&l=fr) | | [D2L ch. 9](https://d2l.ai/chapter_recurrent-neural-networks/index.html), [ch. 10](https://d2l.ai/chapter_recurrent-modern/index.html) |
| 9  | Attention et transformers                | [PDF](/viewer/?d=ZGx8TDA5X2F0dGVudGlvbl90cmFuc2Zvcm1lcnN8cGRmfENvdXJzIDkg4oCUIEF0dGVudGlvbiBldCB0cmFuc2Zvcm1lcnM&l=fr) | | [D2L ch. 11](https://d2l.ai/chapter_attention-mechanisms-and-transformers/index.html) |
| 10 | Modèles génératifs (autoencodeurs, VAE, GAN) | [PDF](/viewer/?d=ZGx8TDEwX21vZGVsZXNfZ2VuZXJhdGlmc3xwZGZ8Q291cnMgMTAg4oCUIE1vZMOobGVzIGfDqW7DqXJhdGlmcw&l=fr) | | [D2L ch. 20](https://d2l.ai/chapter_generative-adversarial-networks/index.html) |

### Contenu des cours
1. **Introduction au deep learning** — IA, machine learning et deep learning, caractéristiques apprises et caractéristiques conçues à la main, historique (perceptron, rétropropagation, AlexNet, Transformers), le cadre de l'apprentissage supervisé (données, modèle, fonction de perte, optimiseur), découpage apprentissage/validation/test, sous-apprentissage et surapprentissage, un premier réseau Keras sur Fashion-MNIST.
2. **Perceptron et perceptrons multicouches** — le neurone formel, régression linéaire simple, polynomiale et multiple, régression logistique et sigmoïde, MSE et entropie croisée, descente de gradient, le problème du XOR, architecture d'un MLP et nombre de paramètres, fonctions d'activation (sigmoïde, tanh, ReLU, Softmax).
3. **Rétropropagation et différentiation automatique** — la boucle d'entraînement (propagation avant, perte, rétropropagation, mise à jour), dérivation de la rétropropagation avec la règle de la chaîne, un exemple numérique entièrement détaillé, initialisation des poids (He, Glorot), graphes de calcul, différentiation automatique en mode avant et en mode inverse, `tf.GradientTape`, boucles d'entraînement personnalisées, vérification des gradients.
4. **Optimisation** — descente de gradient par lots, stochastique et par mini-lots, choix du taux d'apprentissage, mauvais conditionnement et ravins, momentum et Nesterov, AdaGrad, RMSProp, Adam (avec correction du biais), AdamW, planification du taux d'apprentissage (par paliers, exponentielle, cosinus, warm-up, reduce-on-plateau, one-cycle).
5. **Régularisation** — compromis biais-variance, régularisation L2 et weight decay, L1, dropout, batch normalization et layer normalization, augmentation de données, arrêt précoce, leur combinaison dans Keras.
6. **Réseaux de neurones convolutifs** — limites des MLP sur les images, convolution, pas et marge (stride, padding), taille de sortie $O=(W-F+2P)/S+1$, nombre de paramètres, max pooling et average pooling, aplatissement, entraînement d'un CNN, étude de cas sur MNIST (précision > 99 %).
7. **Architectures CNN modernes et transfer learning** — ImageNet, AlexNet, VGG (filtres 3×3 empilés), Inception et convolutions 1×1, global average pooling, ResNet et connexions résiduelles, DenseNet, MobileNet (convolutions séparables en profondeur), EfficientNet, extraction de caractéristiques et fine-tuning avec MobileNetV2.
8. **Réseaux de neurones récurrents** — données séquentielles, le RNN simple et son graphe déplié, configurations d'entrée et de sortie, rétropropagation dans le temps, disparition et explosion des gradients, écrêtage des gradients, préparation des séries temporelles et du texte (fenêtrage, padding, embeddings), cellules LSTM et GRU, modèles empilés, bidirectionnels et encodeur-décodeur.
9. **Attention et transformers** — limites des RNN seq2seq, attention de Bahdanau, requêtes/clés/valeurs et attention par produit scalaire normalisé, auto-attention, attention multi-têtes, masquage causal, encodage positionnel, l'encodeur-décodeur Transformer, BERT, GPT, T5 et Vision Transformers, un bloc Transformer dans Keras.
10. **Modèles génératifs** — modèles discriminatifs et génératifs, variables latentes, autoencodeurs (sous-complets, débruitants, convolutifs) et détection d'anomalies, autoencodeurs variationnels (ELBO, divergence de Kullback-Leibler, astuce de reparamétrisation), GAN (jeu minimax, entraînement, effondrement des modes, DCGAN, WGAN, GAN conditionnel), introduction aux modèles de diffusion.


## Travaux pratiques
Les TP utilisent TensorFlow 2 et son API Keras. Exécutez les notebooks en local ou lancez-les dans Google Colab (un GPU gratuit est disponible dans *Exécution > Modifier le type d'exécution*). Consultez le tutoriel correspondant *avant* la séance de TP.

|    | Sujet                        | Tutoriels/TP | Corrigés |
|:---|:-----------------------------|----------------|-----------|
| 1  | Bases de TensorFlow : tenseurs et différentiation automatique | [Tenseurs](https://www.tensorflow.org/guide/tensor), [GradientTape](https://www.tensorflow.org/guide/autodiff) | [Sol] |
| 2  | MLP à partir de zéro avec NumPy, puis avec Keras | [Tutoriel](https://www.tensorflow.org/tutorials/quickstart/beginner), [TP] | [Sol] |
| 3  | Entraîner un classifieur (optimiseurs, régularisation) | [TP] | [Sol] |
| 4  | Classification d'images avec un CNN | [Tutoriel](https://www.tensorflow.org/tutorials/images/cnn) | [Sol] |
| 5  | Transfer learning | [Vidéo](/viewer/?d=ZGx8ZGwtdHJhbnNmZXItbGVhcm5pbmd8dmlkZW98VHJhbnNmZXIgbGVhcm5pbmcgKHZpZMOpbyk&l=fr), [Tutoriel](https://www.tensorflow.org/tutorials/images/transfer_learning) | [Sol] |
| 6  | Modélisation de séquences avec LSTM | [Tutoriel](https://www.tensorflow.org/text/tutorials/text_classification_rnn) | [Sol] |
| 7  | Transformers et attention | [Tutoriel](https://www.tensorflow.org/text/tutorials/transformer) | [Sol] |
| 8  | Autoencodeurs et modèles génératifs | [Tutoriel](https://www.tensorflow.org/tutorials/generative/autoencoder) | [Sol] |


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
