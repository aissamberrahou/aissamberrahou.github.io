---
title: "Advanced computer vision"
collection: teaching
order: 7
type: "Graduate course"
permalink: /teaching/2026-fall-advanced-computer-vision
translation: /fr/teaching/2026-fall-advanced-computer-vision
venue: "Ensias, Mohammed V University"
date: 2026-09-15
location: "Rabat, Morocco"
---
This course follows on from the deep learning course and covers the three core tasks of modern computer vision: image classification, object detection and segmentation, up to vision transformers and self-supervised learning. Labs use TensorFlow 2 / Keras and Ultralytics YOLO.

## Prerequisites
- The [Deep learning course](/teaching/2026-fall-deep-learning) (CNNs, training, transfer learning)
- Python, NumPy, linear algebra

## Lectures
### Course notes

The course notes (in French) are displayed in a read-only online viewer.

| Document | Description | Link |
|:---|:---|:---|
| Course notes (polycopié) | 5 chapters (81 pages) with worked examples, Keras code, exercises with solutions and a bibliography | [PDF](/viewer/?d=Y3YtY291cnNlfFBvbHljb3BpZV9WaXNpb25fQXZhbmNlZXxwZGZ8QWR2YW5jZWQgY29tcHV0ZXIgdmlzaW9uIOKAlCBjb3Vyc2Ugbm90ZXM) |

### Slides

Slides and tutorials (in French) are displayed in a read-only online viewer.

|    | Course | Slides | Tutorial | Reading |
|:---|:-------|:-------|:---------|:--------|
| 1  | Introduction to computer vision with deep learning | [PDF](/viewer/?d=Y3YtY291cnNlfENWMV9JbnRyb2R1Y3Rpb258cGRmfExlY3R1cmUgMSDigJQgSW50cm9kdWN0aW9uIHRvIGNvbXB1dGVyIHZpc2lvbiB3aXRoIGRlZXAgbGVhcm5pbmc) | [Tutorial 1](/viewer/?d=Y3YtdHV0b3JpYWx8Q1YxX1R1dG9yaWFsX0ludHJvZHVjdGlvbnxuYnxUdXRvcmlhbCAxIOKAlCBJbnRyb2R1Y3Rpb24gdG8gY29tcHV0ZXIgdmlzaW9uIHdpdGggZGVlcCBsZWFybmluZw) | [CS231n: CNNs](https://cs231n.github.io/convolutional-networks/), [D2L ch. 7](https://d2l.ai/chapter_convolutional-neural-networks/index.html) |
| 2  | Classification with CNN architectures for vision (ResNet, EfficientNet) | [PDF](/viewer/?d=Y3YtY291cnNlfENWMl9DbGFzc2lmaWNhdGlvbnxwZGZ8TGVjdHVyZSAyIOKAlCBDbGFzc2lmaWNhdGlvbiB3aXRoIENOTiBhcmNoaXRlY3R1cmVzIGZvciB2aXNpb24gKFJlc05ldCwgRWZmaWNpZW50TmV0KQ) | [Tutorial 2](/viewer/?d=Y3YtdHV0b3JpYWx8Q1YyX1R1dG9yaWFsX0FyY2hpdGVjdHVyZXN8bmJ8VHV0b3JpYWwgMiDigJQgQ2xhc3NpZmljYXRpb24gd2l0aCBDTk4gYXJjaGl0ZWN0dXJlcyBmb3IgdmlzaW9uIChSZXNOZXQsIEVmZmljaWVudE5ldCk) | [D2L ch. 8](https://d2l.ai/chapter_convolutional-modern/index.html) |
| 3  | Object detection (R-CNN family, YOLO, SSD) | [PDF](/viewer/?d=Y3YtY291cnNlfENWM19EZXRlY3Rpb258cGRmfExlY3R1cmUgMyDigJQgT2JqZWN0IGRldGVjdGlvbiAoUi1DTk4gZmFtaWx5LCBZT0xPLCBTU0Qp) | [Tutorial 3](/viewer/?d=Y3YtdHV0b3JpYWx8Q1YzX1R1dG9yaWFsX0RldGVjdGlvbnxuYnxUdXRvcmlhbCAzIOKAlCBPYmplY3QgZGV0ZWN0aW9uIChSLUNOTiBmYW1pbHksIFlPTE8sIFNTRCk) | [D2L 14.3–14.8](https://d2l.ai/chapter_computer-vision/bounding-box.html) |
| 4  | Semantic and instance segmentation (U-Net, Mask R-CNN) | [PDF](/viewer/?d=Y3YtY291cnNlfENWNF9TZWdtZW50YXRpb258cGRmfExlY3R1cmUgNCDigJQgU2VtYW50aWMgYW5kIGluc3RhbmNlIHNlZ21lbnRhdGlvbiAoVS1OZXQsIE1hc2sgUi1DTk4p) | [Tutorial 4](/viewer/?d=Y3YtdHV0b3JpYWx8Q1Y0X1R1dG9yaWFsX1NlZ21lbnRhdGlvbnxuYnxUdXRvcmlhbCA0IOKAlCBTZW1hbnRpYyBhbmQgaW5zdGFuY2Ugc2VnbWVudGF0aW9uIChVLU5ldCwgTWFzayBSLUNOTik) | [D2L 14.9–14.11](https://d2l.ai/chapter_computer-vision/semantic-segmentation-and-dataset.html) |
| 5  | Vision transformers and self-supervised learning | [PDF](/viewer/?d=Y3YtY291cnNlfENWNV9WaVRfQXV0b1N1cGVydmlzZXxwZGZ8TGVjdHVyZSA1IOKAlCBWaXNpb24gdHJhbnNmb3JtZXJzIGFuZCBzZWxmLXN1cGVydmlzZWQgbGVhcm5pbmc) | [Tutorial 5](/viewer/?d=Y3YtdHV0b3JpYWx8Q1Y1X1R1dG9yaWFsX1ZpVHxuYnxUdXRvcmlhbCA1IOKAlCBWaXNpb24gdHJhbnNmb3JtZXJzIGFuZCBzZWxmLXN1cGVydmlzZWQgbGVhcm5pbmc) | [D2L 11.8](https://d2l.ai/chapter_attention-mechanisms-and-transformers/vision-transformer.html) |

### Lecture contents
1. **Introduction to computer vision with deep learning** — vision tasks (classification, detection, segmentation); images as tensors; from hand-crafted filters to learned convolutions; the ImageNet challenge and the deep learning breakthrough; data pipelines and augmentation; interpreting a CNN (learned filters, Grad-CAM).
2. **CNN architectures for vision** — the degradation problem and residual learning (ResNet, bottleneck blocks); depthwise separable convolutions and MobileNet; squeeze-and-excitation; EfficientNet and compound scaling (MBConv); choosing a backbone: accuracy, size and latency; transfer learning, fine-tuning and test-time augmentation.
3. **Object detection** — boxes, formats and IoU; non-maximum suppression; two-stage detectors (R-CNN, Fast R-CNN, Faster R-CNN, anchors and RPN); one-stage detectors (YOLO, SSD, focal loss and RetinaNet); box regression; evaluation with precision-recall curves, AP and mAP.
4. **Semantic and instance segmentation** — semantic, instance and panoptic segmentation; fully convolutional networks; upsampling (transposed and dilated convolutions); U-Net and skip connections; losses and metrics (cross-entropy, Dice, IoU, mIoU); Mask R-CNN and RoIAlign; instance segmentation with YOLO.
5. **Vision transformers and self-supervised learning** — self-attention and multi-head attention; the Vision Transformer (patches, [CLS] token, position embeddings); inductive biases and data requirements; self-supervised learning: contrastive methods (SimCLR, NT-Xent), masked image modelling (MAE); linear evaluation and fine-tuning.

## Labs
Labs use TensorFlow 2 and its Keras API; lectures 3 and 4 also use [Ultralytics YOLO](https://docs.ultralytics.com/). Run the notebooks in Google Colab with a GPU (*Runtime > Change runtime type*). Work through the tutorial of the corresponding lecture *before* the lab session. Lab statements and solutions (in French) are displayed in a read-only online viewer.

|    | Lab | Statement | Solution |
|:---|:----|:----------|:---------|
| 1  | CIFAR-10: a CNN from scratch, data augmentation, confusion matrix and Grad-CAM | [Lab 1](/viewer/?d=Y3YtdHB8Q1YxX1RQX0ludHJvZHVjdGlvbl9lbm9uY2V8bmJ8TGFiIDEg4oCUIEludHJvZHVjdGlvbiB0byBjb21wdXRlciB2aXNpb24gd2l0aCBkZWVwIGxlYXJuaW5n) | [Solution 1](/viewer/?d=Y3YtdHB8Q1YxX1RQX0ludHJvZHVjdGlvbl9jb3JyaWdlfG5ifExhYiAxIOKAlCBzb2x1dGlvbg) |
| 2  | tf_flowers: transfer learning with ResNet50, MobileNetV2 and EfficientNetB0 (accuracy, size, latency), fine-tuning, label smoothing, test-time augmentation | [Lab 2](/viewer/?d=Y3YtdHB8Q1YyX1RQX0FyY2hpdGVjdHVyZXNfZW5vbmNlfG5ifExhYiAyIOKAlCBDbGFzc2lmaWNhdGlvbiB3aXRoIENOTiBhcmNoaXRlY3R1cmVzIGZvciB2aXNpb24gKFJlc05ldCwgRWZmaWNpZW50TmV0KQ) | [Solution 2](/viewer/?d=Y3YtdHB8Q1YyX1RQX0FyY2hpdGVjdHVyZXNfY29ycmlnZXxuYnxMYWIgMiDigJQgc29sdXRpb24) |
| 3  | Computing AP and mAP by hand; training YOLOv8n on African Wildlife; resolution and thresholds; false positive / false negative analysis | [Lab 3](/viewer/?d=Y3YtdHB8Q1YzX1RQX0RldGVjdGlvbl9lbm9uY2V8bmJ8TGFiIDMg4oCUIE9iamVjdCBkZXRlY3Rpb24gKFItQ05OIGZhbWlseSwgWU9MTywgU1NEKQ) | [Solution 3](/viewer/?d=Y3YtdHB8Q1YzX1RQX0RldGVjdGlvbl9jb3JyaWdlfG5ifExhYiAzIOKAlCBzb2x1dGlvbg) |
| 4  | Oxford-IIIT Pet: U-Net from scratch versus a MobileNetV2 encoder, cross-entropy + Dice loss, errors at boundaries; instance segmentation with YOLOv8-seg | [Lab 4](/viewer/?d=Y3YtdHB8Q1Y0X1RQX1NlZ21lbnRhdGlvbl9lbm9uY2V8bmJ8TGFiIDQg4oCUIFNlbWFudGljIGFuZCBpbnN0YW5jZSBzZWdtZW50YXRpb24gKFUtTmV0LCBNYXNrIFItQ05OKQ) | [Solution 4](/viewer/?d=Y3YtdHB8Q1Y0X1RQX1NlZ21lbnRhdGlvbl9jb3JyaWdlfG5ifExhYiA0IOKAlCBzb2x1dGlvbg) |
| 5  | ViT versus CNN as the amount of data grows; the NT-Xent loss; SimCLR pre-training and linear evaluation with few labels | [Lab 5](/viewer/?d=Y3YtdHB8Q1Y1X1RQX1ZpVF9BdXRvU3VwZXJ2aXNlX2Vub25jZXxuYnxMYWIgNSDigJQgVmlzaW9uIHRyYW5zZm9ybWVycyBhbmQgc2VsZi1zdXBlcnZpc2VkIGxlYXJuaW5n) | [Solution 5](/viewer/?d=Y3YtdHB8Q1Y1X1RQX1ZpVF9BdXRvU3VwZXJ2aXNlX2NvcnJpZ2V8bmJ8TGFiIDUg4oCUIHNvbHV0aW9u) |

## Mini-project
In groups, students build an end-to-end vision application (classification, detection or segmentation) on a real dataset and present their results.

## Background materials
1. [Computer Vision: Algorithms and Applications (R. Szeliski, free online)](https://szeliski.org/Book/)
2. [Dive into Deep Learning — Computer vision chapter](https://d2l.ai/chapter_computer-vision/index.html)
3. [Stanford CS231n course notes](https://cs231n.github.io/)
4. [Keras computer vision examples](https://keras.io/examples/vision/)
5. [Ultralytics YOLO documentation](https://docs.ultralytics.com/)
