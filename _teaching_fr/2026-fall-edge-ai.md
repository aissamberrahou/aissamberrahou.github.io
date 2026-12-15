---
title: "Edge AI : intelligence artificielle embarquée"
collection: teaching_fr
order: 4
type: "Cours de cycle ingénieur"
permalink: /fr/teaching/2026-fall-edge-ai
translation: /teaching/2026-fall-edge-ai
venue: "ENSIAS, Université Mohammed V de Rabat"
date: 2026-11-01
location: "Rabat, Maroc"
---

Ce cours, organisé autour d'un projet, apprend à exécuter l'intelligence artificielle directement sur des microcontrôleurs et des cartes embarquées, au plus près des capteurs, plutôt que dans le cloud. Pendant le semestre, chaque équipe construit un système complet : **EcoTri 4.0**, une station de tri intelligente des déchets qui reconnaît les matériaux, surveille le moteur de son convoyeur et alerte l'opérateur, sans connexion permanente au cloud.

## Description

Le cours suit une approche d'apprentissage par projet. Des équipes de 3 ou 4 étudiants construisent un seul système tout au long du semestre. Chaque séance est un **sous-projet** qui se termine par un **jalon** que l'équipe démontre. La théorie suit les besoins du projet : Edge computing → TinyML → optimisation → déploiement → industrialisation. Les TP et les tutoriels sont coécrits avec le Pr. Hassan Berbia.

**Format :** 8 séances de 4 heures (2 h de cours + 2 h de TP), chacune avec un cours, un tutoriel pas à pas sur la Portenta H7 avec OpenMV, et un TP. Déroulé type d'une séance :

* 15 min : un problème déclencheur (« la station doit faire X, comment ? »)
* 1 h 45 : cours, avec des apports théoriques ciblés sur le problème
* 1 h 45 : TP, réalisation du sous-projet
* 15 min : revue du jalon et auto-évaluation par grille

### La station EcoTri 4.0

Un centre de tri reçoit des déchets sur un tapis roulant. La station doit reconnaître le matériau (plastique, verre, carton, métal), vérifier l'état du tapis et du moteur, compter et tracer les flux, alerter l'opérateur et produire des statistiques, le tout sans connexion permanente au cloud.

| Nœud | Carte | Rôle dans la station |
|:-----|:------|:--------------------|
| Œil du tapis | XIAO ESP32-S3 Sense | Détecte l'arrivée des objets, capture les images et les envoie en BLE |
| Caméra de supervision | ESP32-CAM AI-Thinker | Vue d'ensemble en Wi-Fi, comptage, QR codes des lots |
| Unité de décision | Portenta H7 + Vision Shield (OpenMV) | Classification du matériau, audio du moteur, fusion des décisions, passerelle |
| Opérateur | Smartphone (nRF Connect / Flutter) | Alertes et statistiques |

### Prérequis

* Les cours de [Machine learning](/fr/teaching/2014-spring-teaching-1) et de [Deep learning](/fr/teaching/2026-fall-deep-learning) (CNN, entraînement, transfer learning)
* Programmation en C/C++ (Arduino) et en Python
* Bases des systèmes embarqués (voir le cours [Microcontrôleurs AVR](/fr/teaching/2026-fall-embedded-systems-avr))

### Outils

* [OpenMV IDE](https://openmv.io/pages/download) (MicroPython sur la Portenta H7)
* [Arduino IDE](https://www.arduino.cc/en/software) (XIAO ESP32-S3 et ESP32-CAM)
* [Edge Impulse](https://edgeimpulse.com/) (collecte de données, entraînement, optimisation et déploiement)
* [nRF Connect](https://www.nordicsemi.com/Products/Development-tools/nRF-Connect-for-mobile) sur smartphone

## Objectifs

À la fin du cours, les étudiants seront capables de :

1. Expliquer le continuum Cloud / Fog / Edge / TinyML et justifier où placer le calcul (latence, bande passante, énergie, confidentialité).
2. Identifier les ressources d'un microcontrôleur (Flash, SRAM, PSRAM, FPU, DSP) et comparer des cartes embarquées.
3. Appliquer le traitement d'image embarqué (seuillage, blobs, contours, QR codes) et en reconnaître les limites.
4. Concevoir un protocole de communication BLE (service GATT, fragmentation) et comparer les protocoles de l'IoT.
5. Construire un jeu de données de qualité et un modèle TinyML audio (FFT, MFE, MFCC, détection d'anomalies).
6. Entraîner un CNN embarqué et l'optimiser (quantification INT8, élagage, distillation, transfer learning) pour qu'il tienne dans la mémoire d'un microcontrôleur.
7. Déployer des modèles sur plusieurs cibles, mesurer les performances de bout en bout et fusionner les décisions vision et audio.
8. Évaluer une architecture Edge AI et proposer une feuille de route vers la production (MLOps embarqué, sécurité, Industrie 4.0).
9. Utiliser Edge Impulse comme plateforme MLOps pour reconstruire, optimiser et redéployer un modèle sur plusieurs cartes.

## Cours

### Polycopié et examens corrigés

Les deux documents s'affichent dans une liseuse en ligne, en lecture seule.

| Document | Description | Lire |
|:---|:---|:---|
| Polycopié | Le cours complet en un seul document, en suivant les séances d'EcoTri 4.0 | [Lire en ligne](/viewer/?d=ZWRnZXxQb2x5Y29waWVfRWRnZUFJfHBkZnxFZGdlIEFJIOKAlCBwb2x5Y29wacOp&l=fr) |
| Examens corrigés | Sujets d'examens des années précédentes, avec corrigés détaillés | [Lire en ligne](/viewer/?d=ZWRnZXxFeGFtZW5zX2NvcnJpZ2VzX0VkZ2VBSXxwZGZ8RWRnZSBBSSDigJQgZXhhbWVucyBjb3JyaWfDqXM&l=fr) |

### Séances de cours

Chaque séance associe un cours, un tutoriel et un TP autour d'un sous-projet (SP) de la station EcoTri 4.0. Les slides et les tutoriels s'affichent dans une liseuse en ligne, en lecture seule. Les tutoriels guident pas à pas sur la Portenta H7 avec OpenMV et préparent le TP.

|    | Séance | Théorie dominante | Jalon | Slides | Tutoriel |
|:---|:--------|:------------|:----------|:-------|:---------|
| 1  | SP1 « Comprendre la station » : Edge computing et TinyML | Edge computing | Cahier des charges | [PDF](/viewer/?d=ZWRnZS1jb3Vyc2V8TGVjdHVyZTFfSW50cm9fRWRnZUFJfHBkZnxDb3VycyAxIOKAlCBDb21wcmVuZHJlIGxhIHN0YXRpb24&l=fr) | [Tutoriel 1](/viewer/?d=ZWRnZS10dXRvcmlhbHxUdXRvcmlhbDFfTGVjdHVyZTFfUHJpc2VFbk1haW5fUG9ydGVudGFfT3Blbk1WfHBkZnxUdXRvcmllbCAxIOKAlCBDb21wcmVuZHJlIGxhIHN0YXRpb24&l=fr) |
| 2  | SP2 « Voir sans apprendre » : vision à règles | Vision embarquée | Référence à règles | [PDF](/viewer/?d=ZWRnZS1jb3Vyc2V8TGVjdHVyZTJfU2xpZGVzX1Zpc2lvblJlZ2xlc3xwZGZ8Q291cnMgMiDigJQgVm9pciBzYW5zIGFwcHJlbmRyZQ&l=fr) | [Tutoriel 2](/viewer/?d=ZWRnZS10dXRvcmlhbHxUdXRvcmlhbDJfTGVjdHVyZTJfVmlzaW9uUmVnbGVzX09wZW5NVnxwZGZ8VHV0b3JpZWwgMiDigJQgVm9pciBzYW5zIGFwcHJlbmRyZQ&l=fr) |
| 3  | SP3 « Faire parler la station » : BLE et protocoles de l'IoT | IoT / BLE | Protocole | [PDF](/viewer/?d=ZWRnZS1jb3Vyc2V8TGVjdHVyZTNfU2xpZGVzX0NvbW11bmljYXRpb25fQkxFfHBkZnxDb3VycyAzIOKAlCBGYWlyZSBwYXJsZXIgbGEgc3RhdGlvbg&l=fr) | [Tutoriel 3](/viewer/?d=ZWRnZS10dXRvcmlhbHxUdXRvcmlhbDNfTGVjdHVyZTNfQkxFX1BvcnRlbnRhX09wZW5NVnxwZGZ8VHV0b3JpZWwgMyDigJQgRmFpcmUgcGFybGVyIGxhIHN0YXRpb24&l=fr) |
| 4  | SP4 « Écouter la machine » : TinyML et audio | TinyML, DSP, données | Dataset + modèle audio | [PDF](/viewer/?d=ZWRnZS1jb3Vyc2V8TGVjdHVyZTRfU2xpZGVzX1RpbnlNTF9BdWRpb3xwZGZ8Q291cnMgNCDigJQgw4ljb3V0ZXIgbGEgbWFjaGluZQ&l=fr) | [Tutoriel 4](/viewer/?d=ZWRnZS10dXRvcmlhbHxUdXRvcmlhbDRfTGVjdHVyZTRfQXVkaW9fUG9ydGVudGFfT3Blbk1WfHBkZnxUdXRvcmllbCA0IOKAlCDDiWNvdXRlciBsYSBtYWNoaW5l&l=fr) |
| 5  | SP5 « Reconnaître le matériau » : CNN embarqués et optimisation | DL embarqué, optimisation | Rapport d'optimisation | [PDF](/viewer/?d=ZWRnZS1jb3Vyc2V8TGVjdHVyZTVfU2xpZGVzX09wdGltaXNhdGlvbl9UaW55TUx8cGRmfENvdXJzIDUg4oCUIFJlY29ubmHDrnRyZSBsZSBtYXTDqXJpYXU&l=fr) | [Tutoriel 5](/viewer/?d=ZWRnZS10dXRvcmlhbHxUdXRvcmlhbDVfTGVjdHVyZTVfVEZMaXRlX0lOVDhfUG9ydGVudGFfT3Blbk1WfHBkZnxUdXRvcmllbCA1IOKAlCBSZWNvbm5hw650cmUgbGUgbWF0w6lyaWF1&l=fr) |
| 6  | SP6 « Assembler la station » : déploiement et intégration | Déploiement, énergie, fusion | Démonstrateur | [PDF](/viewer/?d=ZWRnZS1jb3Vyc2V8TGVjdHVyZTZfU2xpZGVzX0RlcGxvaWVtZW50X0ludGVncmF0aW9ufHBkZnxDb3VycyA2IOKAlCBBc3NlbWJsZXIgbGEgc3RhdGlvbg&l=fr) | [Tutoriel 6](/viewer/?d=ZWRnZS10dXRvcmlhbHxUdXRvcmlhbDZfTGVjdHVyZTZfUGlwZWxpbmVfUG9ydGVudGFfT3Blbk1WfHBkZnxUdXRvcmllbCA2IOKAlCBBc3NlbWJsZXIgbGEgc3RhdGlvbg&l=fr) |
| 7  | SP7 « Industrialiser et défendre » : MLOps, sécurité, Industrie 4.0 | MLOps, sécurité, Industrie 4.0 | Soutenance + examen | [PDF](/viewer/?d=ZWRnZS1jb3Vyc2V8TGVjdHVyZTdfU2xpZGVzX0luZHVzdHJpYWxpc2VyfHBkZnxDb3VycyA3IOKAlCBJbmR1c3RyaWFsaXNlciBldCBkw6lmZW5kcmU&l=fr) | [Tutoriel 7](/viewer/?d=ZWRnZS10dXRvcmlhbHxUdXRvcmlhbDdfTGVjdHVyZTdfRXhwbG9pdGF0aW9uX1BvcnRlbnRhX09wZW5NVnxwZGZ8VHV0b3JpZWwgNyDigJQgSW5kdXN0cmlhbGlzZXIgZXQgZMOpZmVuZHJl&l=fr) |
| 8  | Edge Impulse, une plateforme MLOps pour le TinyML | Edge Impulse, FOMO, EON | Déploiement multi-cartes | [PDF](/viewer/?d=ZWRnZS1jb3Vyc2V8TGVjdHVyZThfU2xpZGVzX0VkZ2VJbXB1bHNlfHBkZnxDb3VycyA4IOKAlCBFZGdlIEltcHVsc2U&l=fr) | [Tutoriel 8](/viewer/?d=ZWRnZS10dXRvcmlhbHxUdXRvcmlhbDhfTGVjdHVyZThfRWRnZUltcHVsc2VfUG9ydGVudGFfT3Blbk1WfHBkZnxUdXRvcmllbCA4IOKAlCBFZGdlIEltcHVsc2U&l=fr) |

### Contenu des séances

1. **Comprendre la station** — *Pourquoi ne pas envoyer toutes les images au cloud ?* Le continuum Cloud / Fog / Edge / TinyML ; calcul d'un budget (latence, bande passante = images/s × taille, énergie, confidentialité) ; anatomie d'un microcontrôleur (Flash, SRAM, PSRAM, FPU, DSP) et comparaison des trois cartes ; méthodologie de projet (exigences, architecture, jalons).
2. **Voir sans apprendre** — *Peut-on distinguer une canette d'un carton avec de simples seuils ?* Formats d'image et coût mémoire ; seuillage LAB, blobs, contours, transformée de Hough, QR codes ; influence de l'éclairage et de la calibration ; pourquoi l'apprentissage devient nécessaire quand les objets réels varient.
3. **Faire parler la station** — *Comment la XIAO transmet-elle une image à la Portenta par un lien de 20 octets ?* BLE (GAP, GATT, notify, MTU) ; comparaison de BLE, Wi-Fi, MQTT et OPC-UA ; coût énergétique de la communication comparé au calcul : « envoyer la décision, pas l'image ».
4. **Écouter la machine** — *Le moteur du tapis va-t-il tomber en panne ?* Le TinyML et son écosystème (TFLite Micro, CMSIS-NN, Edge Impulse) ; traitement du signal (FFT, spectrogramme, MFE, MFCC) ; classification supervisée ou détection d'anomalies ; qualité des données (équilibre des classes, biais, fuites de données, découpage apprentissage/test).
5. **Reconnaître le matériau** — *Le modèle fait 3 Mo et la Portenta n'a que 1 Mo de RAM. Que faire ?* CNN légers (convolutions séparables, MobileNet, FOMO) ; métriques de coût (paramètres, MAC, pic de RAM, Flash) ; optimisation : quantification INT8 post-entraînement et QAT, élagage, distillation, transfer learning et largeur α, NAS (MCUNet), EON Compiler et CMSIS-NN ; lecture d'un front de Pareto (précision contre latence).
6. **Assembler la station** — *Du modèle dans le navigateur à un tri en temps réel sur le tapis.* Moteurs d'inférence et prétraitement sur la cible ; profilage (latence, mémoire, énergie), basse consommation, cascades de modèles ; fusion des décisions (vision et audio), seuils de confiance, gestion de l'incertitude.
7. **Industrialiser et défendre** — MLOps embarqué (mises à jour OTA, versionnage, dérive des données) ; sécurité (BLE chiffré, démarrage sécurisé, attaques adverses) ; intégration au MES et indicateurs (KPI, TRS) ; perspectives (NPU, apprentissage sur la cible, apprentissage fédéré). Soutenance d'équipe et examen pratique individuel.
8. **Edge Impulse, une plateforme MLOps pour le TinyML** — *Un nouveau client, de nouveaux déchets : peut-on reconstruire et redéployer le modèle en une journée ?* Ce qui coûte le plus cher dans un projet TinyML au-delà du modèle ; ingestion et étiquetage des données, une impulse reproductible ; transfer learning, détection d'objets FOMO et détection d'anomalies ; EON Tuner et EON Compiler sous un budget RAM / Flash / latence ; une impulse, plusieurs cibles, des versions et une API.

## Travaux pratiques

Les énoncés de TP s'affichent dans une liseuse en ligne, en lecture seule. Chaque TP se termine par le jalon de l'équipe (J1 à J6).

|    | TP | Énoncé |
|:---|:----|:--------|
| 1  | Comprendre la station : mise en service et caractérisation des trois nœuds d'EcoTri 4.0 (J1) | [TP 1](/viewer/?d=ZWRnZS10cHxUUDFfU2VhbmNlMV9DYXJhY3RlcmlzYXRpb25fTm9ldWRzfHBkZnxUUCAxIOKAlCBFY29UcmkgNC4w&l=fr) |
| 2  | Détection, suivi et classification à règles sur le tapis de la station (J2) | [TP 2](/viewer/?d=ZWRnZS10cHxUUDJfTGVjdHVyZTJfQ2xhc3NpZmlldXJfUmVnbGVzfHBkZnxUUCAyIOKAlCBFY29UcmkgNC4w&l=fr) |
| 3  | Un protocole BLE pour transférer une image de la XIAO à la Portenta (J3) | [TP 3](/viewer/?d=ZWRnZS10cHxUUDNfTGVjdHVyZTNfUHJvdG9jb2xlX0ltYWdlX0JMRXxwZGZ8VFAgMyDigJQgRWNvVHJpIDQuMA&l=fr) |
| 4  | Un dataset et un premier modèle audio pour surveiller le moteur du tapis (J4) | [TP 4](/viewer/?d=ZWRnZS10cHxUUDRfTGVjdHVyZTRfRGF0YXNldF9BdWRpb19FZGdlSW1wdWxzZXxwZGZ8VFAgNCDigJQgRWNvVHJpIDQuMA&l=fr) |
| 5  | Reconnaître le matériau : entraîner, optimiser et arbitrer trois modèles pour la Portenta H7 (J5) | [TP 5](/viewer/?d=ZWRnZS10cHxUUDVfTGVjdHVyZTVfT3B0aW1pc2F0aW9uX1BhcmV0b3xwZGZ8VFAgNSDigJQgRWNvVHJpIDQuMA&l=fr) |
| 6  | Assembler EcoTri 4.0 : déploiement multi-cibles et démonstrateur de bout en bout (J6) | [TP 6](/viewer/?d=ZWRnZS10cHxUUDZfTGVjdHVyZTZfU3RhdGlvbl9JbnRlZ3JhdGlvbl9KNnxwZGZ8VFAgNiDigJQgRWNvVHJpIDQuMA&l=fr) |
| 7  | Industrialiser et défendre la station : soutenance, épreuve pratique individuelle et réflexion écrite | [TP 7](/viewer/?d=ZWRnZS10cHxUUDdfTGVjdHVyZTdfRXZhbHVhdGlvbl9Tb3V0ZW5hbmNlfHBkZnxUUCA3IOKAlCBFY29UcmkgNC4w&l=fr) |
| 8  | Détecter, compter et déployer sur deux cartes avec Edge Impulse (FOMO, EON Tuner, EON Compiler) | [TP 8](/viewer/?d=ZWRnZS10cHxUUDhfTGVjdHVyZThfRk9NT19NdWx0aUNpYmxlc19FZGdlSW1wdWxzZXxwZGZ8VFAgOCDigJQgRWNvVHJpIDQuMA&l=fr) |

## Évaluation

* Jalons J1 à J6 (formatifs et notés) : 35 %
* Soutenance d'équipe avec démonstration en direct : 25 %
* Examen pratique individuel sur une variante du projet : 40 %

Une grille critériée accompagne chaque jalon : fonctionnement, mesures, justification des choix, qualité du code.

## Références

### Livres

1. P. Warden, D. Situnayake, *TinyML: Machine Learning with TensorFlow Lite on Arduino and Ultra-Low-Power Microcontrollers*, O'Reilly, 2019
2. D. Situnayake, J. Plunkett, *AI at the Edge: Solving Real-World Problems with Embedded Machine Learning*, O'Reilly, 2023
3. G. M. Iodice, *TinyML Cookbook*, 2e éd., Packt, 2023

### Ressources en ligne

1. [Documentation d'Edge Impulse](https://docs.edgeimpulse.com/)
2. [Documentation d'OpenMV](https://docs.openmv.io/)
3. [TensorFlow Lite for Microcontrollers](https://www.tensorflow.org/lite/microcontrollers)
4. [Harvard CS249r : Machine Learning Systems (livre gratuit en ligne)](https://mlsysbook.ai/)
5. [MIT 6.5940 : TinyML and Efficient Deep Learning Computing](https://efficientml.ai/)
6. [Documentation de l'Arduino Portenta H7](https://docs.arduino.cc/hardware/portenta-h7/)
