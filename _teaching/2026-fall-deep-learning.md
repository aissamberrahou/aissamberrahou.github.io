---
title: "Deep learning"
collection: teaching
order: 2
permalink: /teaching/2026-fall-deep-learning
translation: /fr/teaching/2026-fall-deep-learning
date: 2026-10-01
location: "Rabat, Morocco"
---
This deep learning course follows on from the machine learning course. It covers neural networks from the ground up, from the perceptron and backpropagation to convolutional networks, transfer learning and recurrent networks, with hands-on labs in TensorFlow/Keras.

# Welcome
The course is built around Jupyter notebooks so you can experiment with every model and training technique. You'll learn how deep networks work, how to train them reliably, and how to apply them to images, sequences and text.

## Prerequisites
- The [Machine learning course](/teaching/2014-spring-teaching-1) (model evaluation, regression, gradient descent)
- Python and NumPy
- Linear algebra, basic calculus and probability

## Lectures
### Course notes and corrected exams

Both documents are in French and displayed in a read-only online viewer.

| Document | Description | Link |
|:---|:---|:---|
| Course notes (polycopié) | 10 chapters with exercises and solutions | [PDF](/viewer/?d=ZGx8U3VwcG9ydF9EZWVwTGVhcm5pbmd8cGRmfERlZXAgbGVhcm5pbmcg4oCUIGNvdXJzZSBub3Rlcw) |
| Corrected exams | Past exam papers with fully worked solutions | [PDF](/viewer/?d=ZGx8RXhhbWVuc19jb3JyaWdlc19ETHxwZGZ8RGVlcCBsZWFybmluZyDigJQgY29ycmVjdGVkIGV4YW1z) |

### Slides

Slides and tutorials (in French) are displayed in a read-only online viewer. Lecture 7 comes with a video and a TensorFlow tutorial on transfer learning. Each lecture has a recommended reading from the free book *Dive into Deep Learning*.

|    | Course | Slides | Tutorial | Video | Reading |
|:---|:-------|:-------|:---------|:------|:--------|
| 1  | Introduction to deep learning | [PDF](/viewer/?d=ZGwtY291cnNlfEwxX0ludHJvZHVjdGlvbnxwZGZ8TGVjdHVyZSAxIOKAlCBJbnRyb2R1Y3Rpb24gdG8gZGVlcCBsZWFybmluZw) | [Tutorial 1](/viewer/?d=ZGwtdHV0b3JpYWx8TDFfVHV0b3JpYWxfSW50cm9kdWN0aW9ufG5ifFR1dG9yaWFsIDEg4oCUIEludHJvZHVjdGlvbiB0byBkZWVwIGxlYXJuaW5n) |  | [D2L ch. 1](https://d2l.ai/chapter_introduction/index.html) |
| 2  | Perceptron and multilayer perceptron | [PDF](/viewer/?d=ZGwtY291cnNlfEwyX1BlcmNlcHRyb25fTUxQfHBkZnxMZWN0dXJlIDIg4oCUIFBlcmNlcHRyb24gYW5kIG11bHRpbGF5ZXIgcGVyY2VwdHJvbg) | [Tutorial 2](/viewer/?d=ZGwtdHV0b3JpYWx8TDJfVHV0b3JpYWxfUGVyY2VwdHJvbl9NTFB8bmJ8VHV0b3JpYWwgMiDigJQgUGVyY2VwdHJvbiBhbmQgbXVsdGlsYXllciBwZXJjZXB0cm9u) |  | [D2L ch. 5](https://d2l.ai/chapter_multilayer-perceptrons/index.html) |
| 3  | Backpropagation and automatic differentiation | [PDF](/viewer/?d=ZGwtY291cnNlfEwzX1JldHJvcHJvcGFnYXRpb258cGRmfExlY3R1cmUgMyDigJQgQmFja3Byb3BhZ2F0aW9uIGFuZCBhdXRvbWF0aWMgZGlmZmVyZW50aWF0aW9u) | [Tutorial 3](/viewer/?d=ZGwtdHV0b3JpYWx8TDNfVHV0b3JpYWxfUmV0cm9wcm9wYWdhdGlvbnxuYnxUdXRvcmlhbCAzIOKAlCBCYWNrcHJvcGFnYXRpb24gYW5kIGF1dG9tYXRpYyBkaWZmZXJlbnRpYXRpb24) |  | [D2L 5.3](https://d2l.ai/chapter_multilayer-perceptrons/backprop.html) |
| 4  | Optimization (SGD, momentum, Adam, learning rate schedules) | [PDF](/viewer/?d=ZGwtY291cnNlfEw0X09wdGltaXNhdGlvbnxwZGZ8TGVjdHVyZSA0IOKAlCBPcHRpbWl6YXRpb24gKFNHRCwgbW9tZW50dW0sIEFkYW0sIGxlYXJuaW5nIHJhdGUgc2NoZWR1bGVzKQ) | [Tutorial 4](/viewer/?d=ZGwtdHV0b3JpYWx8TDRfVHV0b3JpYWxfT3B0aW1pc2F0aW9ufG5ifFR1dG9yaWFsIDQg4oCUIE9wdGltaXphdGlvbiAoU0dELCBtb21lbnR1bSwgQWRhbSwgbGVhcm5pbmcgcmF0ZSBzY2hlZHVsZXMp) |  | [D2L ch. 12](https://d2l.ai/chapter_optimization/index.html) |
| 5  | Regularization (weight decay, dropout, batch normalization, augmentation) | [PDF](/viewer/?d=ZGwtY291cnNlfEw1X1JlZ3VsYXJpc2F0aW9ufHBkZnxMZWN0dXJlIDUg4oCUIFJlZ3VsYXJpemF0aW9uICh3ZWlnaHQgZGVjYXksIGRyb3BvdXQsIGJhdGNoIG5vcm1hbGl6YXRpb24sIGF1Z21lbnRhdGlvbik) | [Tutorial 5](/viewer/?d=ZGwtdHV0b3JpYWx8TDVfVHV0b3JpYWxfUmVndWxhcmlzYXRpb258bmJ8VHV0b3JpYWwgNSDigJQgUmVndWxhcml6YXRpb24gKHdlaWdodCBkZWNheSwgZHJvcG91dCwgYmF0Y2ggbm9ybWFsaXphdGlvbiwgYXVnbWVudGF0aW9uKQ) |  | [D2L 3.7](https://d2l.ai/chapter_linear-regression/weight-decay.html), [D2L 5.6](https://d2l.ai/chapter_multilayer-perceptrons/dropout.html) |
| 6  | Convolutional neural networks (CNN) | [PDF](/viewer/?d=ZGwtY291cnNlfEw2X0NOTnxwZGZ8TGVjdHVyZSA2IOKAlCBDb252b2x1dGlvbmFsIG5ldXJhbCBuZXR3b3JrcyAoQ05OKQ) | [Tutorial 6](/viewer/?d=ZGwtdHV0b3JpYWx8TDZfVHV0b3JpYWxfQ05OfG5ifFR1dG9yaWFsIDYg4oCUIENvbnZvbHV0aW9uYWwgbmV1cmFsIG5ldHdvcmtzIChDTk4p) |  | [D2L ch. 7](https://d2l.ai/chapter_convolutional-neural-networks/index.html) |
| 7  | Modern CNN architectures and transfer learning | [PDF](/viewer/?d=ZGwtY291cnNlfEw3X0FyY2hpdGVjdHVyZXNfVHJhbnNmZXJMZWFybmluZ3xwZGZ8TGVjdHVyZSA3IOKAlCBNb2Rlcm4gQ05OIGFyY2hpdGVjdHVyZXMgYW5kIHRyYW5zZmVyIGxlYXJuaW5n) | [Tutorial 7](/viewer/?d=ZGwtdHV0b3JpYWx8TDdfVHV0b3JpYWxfQXJjaGl0ZWN0dXJlc19UcmFuc2ZlcnxuYnxUdXRvcmlhbCA3IOKAlCBNb2Rlcm4gQ05OIGFyY2hpdGVjdHVyZXMgYW5kIHRyYW5zZmVyIGxlYXJuaW5n) | [▶ Transfer learning](/viewer/?d=ZGx8ZGwtdHJhbnNmZXItbGVhcm5pbmd8dmlkZW98TGVjdHVyZSA3IOKAlCBUcmFuc2ZlciBsZWFybmluZyAodmlkZW8p), [TensorFlow tutorial](https://www.tensorflow.org/tutorials/images/transfer_learning) | [D2L ch. 8](https://d2l.ai/chapter_convolutional-modern/index.html) |
| 8  | Recurrent neural networks (RNN, LSTM, GRU) | [PDF](/viewer/?d=ZGwtY291cnNlfEw4X1JOTl9MU1RNX0dSVXxwZGZ8TGVjdHVyZSA4IOKAlCBSZWN1cnJlbnQgbmV1cmFsIG5ldHdvcmtzIChSTk4sIExTVE0sIEdSVSk) | [Tutorial 8](/viewer/?d=ZGwtdHV0b3JpYWx8TDhfVHV0b3JpYWxfUk5OX0xTVE1fR1JVfG5ifFR1dG9yaWFsIDgg4oCUIFJlY3VycmVudCBuZXVyYWwgbmV0d29ya3MgKFJOTiwgTFNUTSwgR1JVKQ) |  | [D2L ch. 9](https://d2l.ai/chapter_recurrent-neural-networks/index.html), [ch. 10](https://d2l.ai/chapter_recurrent-modern/index.html) |

### Lecture contents
1. **Introduction to deep learning** — deep learning versus classical machine learning: from the hand-crafted feature pipeline to learned representations; applications (vision, speech, text, health, industry); putting it into practice: data, tensors and tools (TensorFlow/Keras, Colab).
2. **Perceptron and multilayer perceptron** — a short history of artificial neurons; the simple perceptron: structure and activations, classification (logic gates, Iris) and regression; the multilayer perceptron and the XOR problem; activation functions (sigmoid, tanh, ReLU, softmax); training an MLP; lab: classifying MNIST.
3. **Backpropagation and automatic differentiation** — the training cycle (forward pass, loss, backward pass, update); the chain rule; backpropagation in a multilayer perceptron; a complete step-by-step example; computational graphs; automatic differentiation and `tf.GradientTape`.
4. **Optimization** — the optimization problem; batch, stochastic and mini-batch gradient descent; choosing the learning rate; momentum and Nesterov; adaptive methods (AdaGrad, RMSProp, Adam); learning rate schedules; implementation with Keras.
5. **Regularization** — why regularize; explicit regularization (L2 / weight decay, L1); empirical regularization (dropout, batch normalization, data augmentation, early stopping); implementation with Keras.
6. **Convolutional neural networks** — why convolutional networks; the convolution operation; parameters: padding, stride, channels; the convolution layer; pooling; architecture of a CNN; demonstration on MNIST; assignment: classifying brain MRI scans (figshare).
7. **Modern CNN architectures and transfer learning** — from LeNet to DenseNet (AlexNet, VGG, Inception, ResNet, DenseNet, MobileNet); introduction to transfer learning; the transfer strategies (feature extraction, partial and full fine-tuning) and how to choose one; an implementation example with Keras.
8. **Recurrent neural networks** — sequential data (signals, time series, text); the simple RNN; backpropagation through time; the LSTM cell; the GRU cell; recurrent architectures (stacked, bidirectional, sequence-to-sequence); application: classifying ECG heartbeats.


## Labs
Labs use TensorFlow 2 and its Keras API. Run the notebooks locally or launch them in Google Colab (a free GPU is available under *Runtime > Change runtime type*). Work through the tutorial of the corresponding lecture *before* the lab session. Lab statements and solutions (in French) are displayed in a read-only online viewer.

|    | Lab | Statement | Solution |
|:---|:----|:----------|:---------|
| 1  | MNIST: preparing the data, single-layer and multilayer perceptrons with the functional API; HOG features + SVM versus an MLP | [Lab 1](/viewer/?d=ZGwtdHB8TDFfVFBfSW50cm9kdWN0aW9uX2Vub25jZXxuYnxMYWIgMSDigJQgSW50cm9kdWN0aW9uIHRvIGRlZXAgbGVhcm5pbmc) | [Solution 1](/viewer/?d=ZGwtdHB8TDFfVFBfSW50cm9kdWN0aW9uX2NvcnJpZ2V8bmJ8TGFiIDEg4oCUIHNvbHV0aW9u) |
| 2  | Logic gates with a NumPy perceptron (AND, OR, NAND, XOR), Iris, then an MLP on MNIST | [Lab 2](/viewer/?d=ZGwtdHB8TDJfVFBfUGVyY2VwdHJvbl9NTFBfZW5vbmNlfG5ifExhYiAyIOKAlCBQZXJjZXB0cm9uIGFuZCBtdWx0aWxheWVyIHBlcmNlcHRyb24) | [Solution 2](/viewer/?d=ZGwtdHB8TDJfVFBfUGVyY2VwdHJvbl9NTFBfY29ycmlnZXxuYnxMYWIgMiDigJQgc29sdXRpb24) |
| 3  | A 784-64-10 MLP written entirely in NumPy on MNIST, numerical gradient check, `GradientTape` | [Lab 3](/viewer/?d=ZGwtdHB8TDNfVFBfUmV0cm9wcm9wYWdhdGlvbl9lbm9uY2V8bmJ8TGFiIDMg4oCUIEJhY2twcm9wYWdhdGlvbiBhbmQgYXV0b21hdGljIGRpZmZlcmVudGlhdGlvbg) | [Solution 3](/viewer/?d=ZGwtdHB8TDNfVFBfUmV0cm9wcm9wYWdhdGlvbl9jb3JyaWdlfG5ifExhYiAzIOKAlCBzb2x1dGlvbg) |
| 4  | Momentum and Adam in NumPy, learning rate range test, comparing optimizers and schedules on MNIST | [Lab 4](/viewer/?d=ZGwtdHB8TDRfVFBfT3B0aW1pc2F0aW9uX2Vub25jZXxuYnxMYWIgNCDigJQgT3B0aW1pemF0aW9uIChTR0QsIG1vbWVudHVtLCBBZGFtLCBsZWFybmluZyByYXRlIHNjaGVkdWxlcyk) | [Solution 4](/viewer/?d=ZGwtdHB8TDRfVFBfT3B0aW1pc2F0aW9uX2NvcnJpZ2V8bmJ8TGFiIDQg4oCUIHNvbHV0aW9u) |
| 5  | Plant Seedlings (12 species): diagnosing overfitting, L2, dropout, batch normalization and augmentation | [Lab 5](/viewer/?d=ZGwtdHB8TDVfVFBfUmVndWxhcmlzYXRpb25fZW5vbmNlfG5ifExhYiA1IOKAlCBSZWd1bGFyaXphdGlvbiAod2VpZ2h0IGRlY2F5LCBkcm9wb3V0LCBiYXRjaCBub3JtYWxpemF0aW9uLCBhdWdtZW50YXRpb24p) | [Solution 5](/viewer/?d=ZGwtdHB8TDVfVFBfUmVndWxhcmlzYXRpb25fY29ycmlnZXxuYnxMYWIgNSDigJQgc29sdXRpb24) |
| 6  | Brain tumour MRI (figshare): meningioma, glioma or pituitary tumour with a CNN | [Lab 6](/viewer/?d=ZGwtdHB8TDZfVFBfQ05OX2Vub25jZXxuYnxMYWIgNiDigJQgQ29udm9sdXRpb25hbCBuZXVyYWwgbmV0d29ya3MgKENOTik) | [Solution 6](/viewer/?d=ZGwtdHB8TDZfVFBfQ05OX2NvcnJpZ2V8bmJ8TGFiIDYg4oCUIHNvbHV0aW9u) |
| 7  | Freiburg Groceries: the three transfer learning strategies with MobileNetV2 | [Lab 7](/viewer/?d=ZGwtdHB8TDdfVFBfQXJjaGl0ZWN0dXJlc19UcmFuc2Zlcl9lbm9uY2V8bmJ8TGFiIDcg4oCUIE1vZGVybiBDTk4gYXJjaGl0ZWN0dXJlcyBhbmQgdHJhbnNmZXIgbGVhcm5pbmc) | [Solution 7](/viewer/?d=ZGwtdHB8TDdfVFBfQXJjaGl0ZWN0dXJlc19UcmFuc2Zlcl9jb3JyaWdlfG5ifExhYiA3IOKAlCBzb2x1dGlvbg) |
| 8  | ECG arrhythmias: classifying heartbeats (5 AAMI classes), trained on MIT-BIH and tested inter-patient and on INCART | [Lab 8](/viewer/?d=ZGwtdHB8TDhfVFBfUk5OX0xTVE1fR1JVX2Vub25jZXxuYnxMYWIgOCDigJQgUmVjdXJyZW50IG5ldXJhbCBuZXR3b3JrcyAoUk5OLCBMU1RNLCBHUlUp) | [Solution 8](/viewer/?d=ZGwtdHB8TDhfVFBfUk5OX0xTVE1fR1JVX2NvcnJpZ2V8bmJ8TGFiIDgg4oCUIHNvbHV0aW9u) |


## Mini-project
In groups of 2–3, students apply deep learning to a dataset of their choice (images, text, time series or audio). Deliverables: a notebook with the full pipeline (data, model, training, evaluation) and a short presentation.


## Background materials
### Recommended books (free online)
1. [Dive into Deep Learning (A. Zhang et al.)](https://d2l.ai/)
2. [Deep Learning (I. Goodfellow, Y. Bengio, A. Courville)](https://www.deeplearningbook.org/)
3. [Understanding Deep Learning (S. Prince)](https://udlbook.github.io/udlbook/)
4. [Mathematics for Machine Learning (M.P. Deisenroth et al.)](https://mml-book.github.io/book/mml-book.pdf)

### Recommended resources
1. [The official TensorFlow Tutorials](https://www.tensorflow.org/tutorials)
2. [Keras code examples](https://keras.io/examples/)
3. [Stanford CS231n: CNNs for Visual Recognition (course notes)](https://cs231n.github.io/)
4. [Google Machine Learning crash course](https://developers.google.com/machine-learning/crash-course)
