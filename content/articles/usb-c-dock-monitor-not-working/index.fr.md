---
title: "La station d’accueil USB-C recharge le portable, mais l’écran reste noir"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Vérifiez séparément la charge, les données USB et la vidéo si la station USB-C recharge le portable sans afficher d’image."
genre: ["Matériel informatique"]
tags: ["USB-C", "Stations d’accueil", "Écrans externes", "DisplayPort Alt Mode"]
cover: "/img/cover/usb-c-dock-monitor-not-working.webp"
coverAlt: "Illustration d’un ordinateur portable relié à une station USB-C et à un écran externe noir"
coverCaption: ""
---

Maya relie son portable Windows à sa station USB-C alimentée avec un câble de remplacement. L’icône de batterie indique une charge. Le clavier fonctionne. Le moniteur HDMI affiche **Aucun signal**. Le câble entre dans le port et remplit déjà deux fonctions. La station est-elle en panne ? Essayez d’abord son câble d’origine. Si l’image revient avec celui-ci, disparaît avec le remplacement et revient avec l’original, la panne suit le câble de remplacement dans cette configuration.

Le bureau de Maya est fictif. Le tableau rempli provient d’un modèle logiciel hors ligne. Suivez la même démarche pour distinguer un problème de câble d’un problème d’écran, de port ou de mode d’affichage.

## Vérifier le trajet du signal avant de changer de câble

Maya garde un seul écran. Elle repère le port USB-C du portable, le port hôte de la station, la sortie HDMI de la station et l’entrée HDMI 1 du moniteur. La documentation du portable indique que ce port prend en charge le **mode alternatif DisplayPort**. Celle de la station précise que sa sortie HDMI utilise le signal DisplayPort natif reçu par USB-C. Le bloc d’alimentation de la station reste branché.

Le trajet est **port vidéo USB-C du portable → câble hôte → sortie HDMI de la station → câble HDMI → entrée HDMI 1 du moniteur**. Seul le câble hôte change. Un autre port USB-C de la station peut être destiné aux accessoires ou à son alimentation. Un autre port du portable peut avoir des fonctions différentes. Repérez les bons ports dans les manuels. Microsoft cite le mode alternatif du port et les capacités du câble parmi les causes d’une connexion d’affichage limitée. [Guide Microsoft de dépannage USB-C](https://support.microsoft.com/en-us/windows/fix-usb-c-problems-in-windows-f4e0e529-74f5-cdae-3194-43743f30eed2)

Avant d’incriminer le câble hôte, Maya sélectionne HDMI 1. Elle branche temporairement une source HDMI qui fonctionne avec le même câble HDMI et la même entrée, puis vérifie la stabilité de l’image. Si l’écran reste noir, elle essaie un autre câble HDMI ou une autre entrée avant de revenir à la station. Une image de la source indépendante valide cette partie du trajet pour le mode testé. La conversion dans la station et la liaison en amont restent à vérifier. [Dépannage Microsoft pour un seul écran](https://support.microsoft.com/en-us/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows)

## Vérifier trois fonctions sur la même liaison

Maya sépare les vérifications, car le même connecteur réunit trois mécanismes. **USB Power Delivery (USB PD)** régit la puissance proposée par la station et demandée par le portable. L’icône de batterie indique seulement si le portable se déclare en charge à ce moment. Maya débranche son chargeur séparé et commence sous la limite de charge configurée. Le clavier vérifie la communication USB de base. La saisie reçue ne prouve pas une liaison SuperSpeed.

L’image exige ici le mode alternatif DisplayPort. Celui-ci transmet la vidéo native sur des lignes à haut débit absentes d’un câble réservé aux données USB 2.0 et à la charge. L’indication de puissance seule ne garantit pas la présence de ces lignes. [Présentation de Power Delivery par USB-IF](https://www.usb.org/usb-charger-pd) · [FAQ de VESA sur DisplayPort via USB-C](https://www.displayport.org/faq/) · [Spécification USB-IF des câbles et connecteurs Type-C, version 2.5](https://www.usb.org/document-library/usb-type-cr-cable-and-connector-specification-release-24)

Maya vérifie la prise en charge d’une liaison hôte USB 2.0 dans le manuel de la station. Elle repère ensuite ses câbles :

- **A :** Le câble complet d’origine qui donne une image lors de l’essai de référence.
- **B :** Le remplacement prévu uniquement pour les données USB 2.0 et la charge, sans vidéo.

1. **Commencer avec A.** Laissez un écran branché. Appuyez sur **Windows + P** et choisissez **Étendre**. Si l’écran est disponible, choisissez une résolution et une fréquence compatibles avec la station et l’écran, par exemple 1920 × 1080 à 60 Hz. Vérifiez l’image avant de continuer. Si A ne donne aucune image, passez aux cas d’échec ci-dessous.
2. **Noter trois résultats.** Vérifiez l’indicateur de charge. Saisissez une ligne dans un éditeur de texte avec le clavier filaire branché à la station. Déplacez une fenêtre sur l’écran externe et vérifiez l’image.
3. **Changer uniquement le câble hôte.** Remplacez A par B, sans toucher à l’entrée du moniteur ni au câble HDMI, et répétez les trois contrôles. Rebranchez A et recommencez. Si Windows change le mode de projection à la reconnexion, sélectionnez de nouveau **Étendre** et notez le changement.

## Lire le résultat A/B/A

**Simulation logicielle.** La station offre 65 W dans le modèle, et le portable indique une charge à partir de 45 W. A a une limite de 100 W, les données USB et les lignes DisplayPort. B a une limite de 60 W et les données USB 2.0, sans lignes DisplayPort. La puissance disponible est la plus faible de l’offre de la station et de la capacité du câble. Les trois essais donnent 65 W, 60 W et 65 W. Ces valeurs sont des limites du modèle. La simulation a tourné uniquement sur logiciel, sans portable, station ni moniteur branchés.

| Câble hôte | Charge | Données USB | Vidéo |
| --- | --- | --- | --- |
| A, d’origine | Oui | Saisie reçue | Image |
| B, USB 2.0 | Oui | Saisie reçue | Aucun signal |
| A, rebranché | Oui | Saisie reçue | Image |

**Essai de contrôle.** Avec B limité à 15 W dans le modèle, le portable indique qu’il ne charge pas. Le clavier fonctionne toujours et l’écran ne reçoit toujours aucun signal. Seule la puissance disponible change. Sur votre bureau, consignez séparément le comportement de la charge à faible puissance. La négociation, l’état de la batterie et la charge de travail influencent l’indicateur.

Le dernier essai avec A compte. Le premier donne un point de référence. L’absence d’image avec B, alors que le clavier fonctionne, pointe vers le trajet vidéo. Le dernier A rétablit l’image sans changer d’autre matériel. Le câble de remplacement ne convient donc pas à cette liaison. Sa spécification USB 2.0 explique le résultat. Si un câble inconnu produit le même effet, vérifiez ses caractéristiques et son état pour différencier une absence de prise en charge vidéo d’une panne.

Si le dernier A échoue, rétablissez une référence stable avant d’incriminer B. Rebranchez A, confirmez l’entrée et le mode de projection, puis répétez l’essai de référence. Si B coupe aussi le clavier, vérifiez que la station accepte une liaison hôte en USB 2.0 et que le même clavier fonctionne encore avec A. Si les deux pannes suivent B, le changement désigne la liaison en cause. Les spécifications du câble et de la station permettent d’attribuer l’absence de vidéo au manque de lignes DisplayPort.

## Suivre la piste indiquée par les résultats

### A ne donne jamais d’image

Revenez à l’essai avec une source HDMI indépendante. Si ce trajet fonctionne, reconnectez la station avec A et vérifiez les ports hôtes. Ouvrez **Paramètres → Système → Affichage → Plusieurs affichages → Détecter**. Si Windows affiche le moniteur dans la liste, choisissez **Étendre** et un mode de référence compatible. Sinon, essayez directement une sortie vidéo du portable qui fonctionne, ou testez la station avec un deuxième ordinateur dont la documentation confirme le mode vidéo requis. Changez une seule chose par essai. Si le montage fonctionnait auparavant, suivez ensuite les indications du fabricant sur les pilotes graphiques et la station. [Étapes Microsoft pour détecter un écran](https://support.microsoft.com/en-us/windows/how-to-use-multiple-monitors-in-windows-329c6962-5a4d-b481-7baa-bec9671f728a)

Avant de modifier le logiciel, vérifiez ce qu’exige la station. Celle de Maya utilise le **mode alternatif DisplayPort natif**. Une sortie **DisplayLink** transporte les données graphiques sur USB et dépend d’un logiciel hôte compatible. Vérifiez le pilote et les systèmes pris en charge pour votre modèle. Certaines stations emploient des chemins différents selon le port. Une station **Thunderbolt ou USB4** peut acheminer des flux d’affichage par tunnel. Vérifiez la compatibilité du port, du câble hôte et de la station, y compris tout mode de repli USB-C documenté. Les observations A/B/A prennent leur sens une fois la sortie identifiée. [Graphiques DisplayLink de Synaptics](https://www.synaptics.com/products/displaylink-graphics) · [Présentation d’USB4 par USB-IF](https://www.usb.org/usb4) · [Présentation de Thunderbolt 4 par Intel](https://www.intel.com/content/www/us/en/architecture-and-technology/thunderbolt/thunderbolt-4-vs-usb-c.html)

### L’image fonctionne en mode de référence puis décroche

Gardez le câble hôte fonctionnel et un seul écran. Modifiez la résolution puis la fréquence, un réglage à la fois. Dans Windows, sélectionnez le bon écran sous **Paramètres → Système → Affichage → Affichage avancé** avant de régler sa fréquence. Si le signal disparaît ou qu’un mode manque, revenez au dernier réglage stable. Vérifiez les limites de la station pour le mode vidéo du portable et la sortie HDMI utilisée, puis celles de l’entrée du moniteur et du câble.

La certification Premium High Speed HDMI couvre par exemple des fonctions telles que la 4K à 60 Hz. Pour la 4K à 120 Hz, vérifiez que chaque maillon prend en charge ce mode, y compris le besoin d’un câble Ultra High Speed HDMI pour le segment HDMI. Si le trajet fonctionne en 1080p et échoue au-delà, cherchez du côté de la capacité et de la stabilité de la liaison. [Étapes Microsoft pour régler la fréquence](https://support.microsoft.com/en-us/windows/change-the-refresh-rate-on-your-monitor-in-windows-c8ea729e-0678-015c-c415-f806f04aae5a) · [Certification des câbles HDMI](https://www.hdmi.org/spec/premiumcable) · [Câble Ultra High Speed HDMI](https://www.hdmi.org/spec21sub/ultrahighspeedcable)

## Confirmer la solution avant d’ajouter des accessoires

Dans l’exemple, Maya conserve A. Si elle doit acheter un câble hôte de rechange, elle vérifie la prise en charge explicite de la vidéo et la puissance exigée par le portable et la station. Elle vérifie que Windows liste l’écran externe et y déplace une fenêtre à la résolution et à la fréquence souhaitées. Elle répète l’essai après avoir débranché puis rebranché la station. Elle ajoute ensuite les accessoires un par un. Le résultat A/B/A indique le câble à écarter pour l’affichage et fournit une référence en cas de nouvelle panne.

[Comprendre les différences entre normes et ports USB](/articles/usb-standards-and-ports_-a-users-guide/).
