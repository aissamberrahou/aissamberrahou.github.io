---
title: "Systèmes embarqués : microcontrôleurs AVR"
collection: teaching_fr
order: 5
type: "Cours de cycle ingénieur"
permalink: /fr/teaching/2026-fall-embedded-systems-avr
translation: /teaching/2026-fall-embedded-systems-avr
venue: "ENSIAS, Université Mohammed V de Rabat"
date: 2026-09-10
location: "Rabat, Maroc"
---
Ce cours introduit les systèmes embarqués à travers la programmation des microcontrôleurs AVR 8 bits (ATmega328P, la puce de l'Arduino Uno). Les étudiants écrivent du C « bare-metal », en travaillant directement sur les registres, pour piloter les périphériques, gérer les interruptions et construire une application embarquée complète.

## Prérequis
- Programmation en C
- Bases d'électronique numérique (logique, binaire/hexadécimal, circuits simples)

## Outils
- [Microchip Studio](https://www.microchip.com/en-us/tools-resources/develop/microchip-studio) ou avr-gcc avec un éditeur de texte
- Une carte Arduino Uno (ou un simulateur), une plaque d'essai et des composants de base

## Cours

|    | Cours                                            | Slides | Vidéo     |
|:---|:-------------------------------------------------|--------|-----------|
| 1  | Introduction aux systèmes embarqués et aux microcontrôleurs | [PDF] | [Youtube] |
| 2  | Architecture AVR : CPU, mémoire, registres, horloge | [PDF]  | [Youtube] |
| 3  | C bare-metal pour AVR et chaîne de compilation   | [PDF]  | [Youtube] |
| 4  | Ports d'entrées/sorties numériques (DDRx, PORTx, PINx) | [PDF]  | [Youtube] |
| 5  | Interruptions (externes et sur changement d'état) | [PDF]  | [Youtube] |
| 6  | Timers/compteurs et PWM                          | [PDF]  | [Youtube] |
| 7  | Convertisseur analogique-numérique (CAN)         | [PDF]  | [Youtube] |
| 8  | Communication série : UART, SPI, I2C             | [PDF]  | [Youtube] |
| 9  | Modes basse consommation et chien de garde (watchdog) | [PDF]  | [Youtube] |
| 10 | Concevoir une application embarquée              | [PDF]  | [Youtube] |

## Travaux pratiques

|    | TP                                          | TP    | Corrigés |
|:---|:--------------------------------------------|-------|-----------|
| 1  | Mise en place de la chaîne de compilation, LED clignotante par les registres | [TP] | [Sol] |
| 2  | Boutons-poussoirs, anti-rebond et afficheur 7 segments | [TP] | [Sol] |
| 3  | Interruptions externes                      | [TP] | [Sol] |
| 4  | Timers : temporisations précises et commande PWM d'un moteur ou d'une LED | [TP] | [Sol] |
| 5  | Lecture de capteurs avec le CAN             | [TP] | [Sol] |
| 6  | Communication UART avec un PC               | [TP] | [Sol] |
| 7  | Capteur I2C et afficheur LCD                | [TP] | [Sol] |

## Projet
En binômes, les étudiants conçoivent et réalisent un petit système embarqué (par exemple un moniteur de température, un compteur de parking intelligent ou un robot suiveur de ligne), de la spécification jusqu'au prototype fonctionnel.

## Ressources
1. [Manuel de l'utilisateur d'AVR Libc](https://www.nongnu.org/avr-libc/user-manual/)
2. Fiche technique de l'ATmega328P (Microchip) : la référence pour chaque registre utilisé dans le cours
3. [Documentation Arduino](https://docs.arduino.cc/)
