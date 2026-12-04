---
title: "RayScout sur Orbic RC400L : suivi du Wi-Fi et du réseau mobile"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Découvrez comment RayScout associe les observations Wi-Fi et mobiles de l’Orbic RC400L aux alertes d’EFF Rayhunter."
genre: ["Sécurité sans fil", "Confidentialité", "Diagnostic réseau"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "surveillance Wi-Fi", "sécurité mobile"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "Illustration éditoriale d’un hotspot compact accompagné de motifs distincts de signaux Wi-Fi et mobiles."
coverCaption: ""
---
RayScout transforme l’Orbic RC400L en tableau de bord local pour observer le Wi-Fi et le réseau mobile. Le projet indépendant en Go d’AnubisDarkwatch fonctionne à côté d’EFF Rayhunter et récupère certaines alertes de Rayhunter. Son principal intérêt est le contexte. Vous voyez l’environnement sans fil proche et les résultats de Rayhunter au même endroit, puis vous ouvrez Rayhunter pour examiner l’enregistrement cellulaire d’origine. [Projet RayScout](https://github.com/anubisdarkwatch/RayScout)

Pour étudier uniquement la surveillance cellulaire, commencez par Rayhunter. Ajoutez RayScout lorsque les observations Wi-Fi, les exports géolocalisés ou des capteurs Bluetooth facultatifs répondent à une question précise. Cet aperçu porte sur RayScout 1.0.1, publiée le 2 décembre 2026. Les fonctions décrites proviennent du code source étiqueté et de la documentation du projet. [RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Ce que RayScout observe

| Entrée | RC400L standard | À quoi s’attendre |
| --- | --- | --- |
| Wi-Fi | Oui | Observations des points d’accès 2,4 et 5 GHz, avec des indications de fabricant tirées des préfixes d’adresses MAC. |
| Réseau mobile | Oui | Informations de cellule provenant du modem et résumé distinct des alertes Rayhunter. |
| Bluetooth Low Energy | Ajouter un capteur | Le module XIAO ESP32-S3 documenté transmet les observations Bluetooth au hub. |
| GPS | Ajouter une source de position | Un téléphone ou un module compatible fournit la position pour les journaux géographiques. |
| LoRa | Ajouter un matériel compatible | Le relais Wio-SX1262 facultatif envoie des alertes par radio. |

RayScout utilise les outils de balayage Wi-Fi du hotspot et interroge le modem à intervalles réguliers pour obtenir des informations de cellule. Le balayage Wi-Fi peut envoyer du trafic de sondage normal. Le relais LoRa émet lorsque vous l’utilisez pour les alertes. Le RC400L est un hotspot LTE. La prise en charge par RayScout de champs mobiles plus récents n’ajoute pas de radio 5G à l’Orbic. [Documentation RayScout de la version](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Manuel Orbic Speed 4G](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## Pourquoi garder Rayhunter installé

**Rayhunter analyse la signalisation cellulaire propre au hotspot** pour repérer les motifs associés aux simulateurs de stations de base. **RayScout résume certains résultats de Rayhunter** et les affiche à côté de ses propres observations. Ouvrez l’enregistrement d’origine dans Rayhunter pour obtenir le nom de l’heuristique, l’heure ou la capture. Un changement de cellule dans RayScout et une alerte Rayhunter sont des éléments différents. Aucun ne permet d’identifier la personne qui exploite un émetteur proche. [Présentation de Rayhunter par l’EFF](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [Résultats de l’EFF lors des premiers déploiements](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

Supposons que votre point d’accès apparaisse sous une deuxième adresse radio après l’ajout d’un nœud mesh. RayScout vous permet de comparer les observations. Vérifiez l’inventaire radio de votre routeur avant de juger cette nouvelle entrée inattendue. Si Rayhunter signale un événement mobile au même moment, examinez-le et consignez-le séparément. La seule proximité temporelle ne justifie pas de relier les deux événements.

## Lire le tableau de bord et gérer les exports

Sur le Wi-Fi privé de l’Orbic, ouvrez **`http://192.168.1.1:8090`** pour RayScout et **`http://192.168.1.1:8080`** pour Rayhunter. Les deux utilisent HTTP. Considérez le Wi-Fi du hotspot comme la limite d’accès et n’exposez pas ces interfaces sur des réseaux partagés ou publics. Le serveur RayScout propose aussi des réglages et des actions d’export, en plus des observations. [Documentation du tableau de bord RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Guide de l’interface Web Rayhunter](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScout propose des exports **WiGLE CSV, GeoJSON et KML**, avec des envois facultatifs vers des services tiers. Commencez par un export local. Vérifiez les coordonnées et les identifiants radio avant de partager les données. Une trace recueillie près de votre matériel peut tout de même contenir des réseaux voisins ou relier vos observations à votre domicile ou à un trajet.
[Documentation RayScout de la version](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

Pour un usage **uniquement local**, laissez les identifiants d’envoi vides et bloquez l’accès à Internet avant d’ouvrir **Live Map & Radar (carte en direct et radar)**. L’onglet affiche Street Map (carte des rues) par défaut et demande des tuiles cartographiques externes dès qu’une position est disponible. La vue radar RSSI fonctionne hors ligne. [Code source de la carte et du radar RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## Choisir la prochaine étape

Commencez par le [guide d’installation de RayScout](/articles/install-rayscout-orbic-rc400l/) pour lancer un tableau de bord simulé ou ajouter le hub à un RC400L déjà administré. Consultez le [laboratoire de confidentialité Orbic à trois tableaux de bord](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) pour comprendre le rôle de DagShell et l’ordre de vérification des services. La [comparaison des appareils Rayhunter](/articles/rayhunter-device-comparison-2026-complete-review/) couvre les choix matériels. Le [guide d’analyse de sécurité de Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) explique l’examen des enregistrements.

**Information sur la boutique.** Pour un Orbic préparé, consultez l’[offre STS Collective avec firmware au choix](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Recherchez RayScout dans les offres avec option DagShell et confirmez votre choix de firmware avant de commander. Utilisez **SIMEONONSECURITY** pour obtenir jusqu’à 20 % de réduction sur les articles admissibles.
