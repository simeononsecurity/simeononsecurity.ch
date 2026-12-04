---
title: "Laboratoire de confidentialité Orbic RC400L avec Rayhunter, DagShell et RayScout"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Configurez un laboratoire de confidentialité sur Orbic RC400L et testez les tableaux de bord locaux de Rayhunter, DagShell et RayScout."
genre: ["Sécurité sans fil", "Confidentialité", "Diagnostic réseau"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "laboratoire de confidentialité"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "Illustration éditoriale d'un hotspot compact au centre de trois panneaux de tableau de bord distincts."
coverCaption: ""
---

Un Orbic RC400L réunit trois fonctions dans un hotspot LTE de poche. **EFF Rayhunter** signale une signalisation cellulaire inhabituelle. **DagShell** affiche les interfaces, les routes et l'état de connexion du hotspot. **RayScout** ajoute des observations Wi-Fi et de la cellule desservante, puis résume les alertes Rayhunter. Sur un banc privé de test d'intrusion, ces trois vues vous aident à documenter votre propre matériel et à comprendre quelle couche a produit un résultat.

Commencez avec un appareil préparé ou un accès autorisé déjà en place. Vérifiez un service à la fois et notez ce qui fonctionne après un redémarrage. Le responsable de RayScout documente le fonctionnement simultané avec Rayhunter et, en option, DagShell. La configuration à trois outils décrite ici a été vérifiée à partir de la documentation et du code source des projets. Les performances et la stabilité sur un seul appareil nécessitent encore un essai matériel. [Documentation RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## Trois outils et trois tableaux de bord locaux

Connectez-vous au réseau Wi-Fi privé de l'Orbic et saisissez l'adresse complète, avec le schéma et le port. Les adresses ci-dessous supposent la passerelle par défaut du hotspot et le port d'écoute par défaut de chaque service.

| Outil | Tableau de bord | Utilisation |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | Démarrez ou consultez un enregistrement cellulaire, examinez les heuristiques et téléchargez une capture. |
| DagShell | `https://192.168.1.1:8443/` | Vérifiez la disponibilité, les interfaces du hotspot, les routes et les connexions actives. |
| RayScout | `http://192.168.1.1:8090` | Consultez les observations Wi-Fi et de cellule, l'état de Rayhunter et exportez une session locale. |

Rayhunter et RayScout servent leurs tableaux de bord en HTTP. DagShell utilise HTTPS avec un certificat local. Un avertissement du navigateur signifie que celui-ci n'a pas établi la confiance dans le certificat. Vérifiez le certificat ou l'autorité de certification signataire dans votre dossier de provisionnement avant de faire confiance au tableau de bord. Gardez les interfaces d'administration sur une liaison de gestion privée. [Documentation EFF de l'interface web](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Accès au tableau de bord DagShell](https://github.com/dagnazty/DagShell#accessing) · [Accès au tableau de bord RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Démarrez un seul service à la fois

1. **Commencez par Rayhunter.** Vérifiez que l'étiquette matérielle indique RC400L. Insérez une carte SIM compatible pour la surveillance cellulaire. Selon EFF, Rayhunter ne nécessite pas d'abonnement payant. L'utilisation Internet ordinaire du hotspot relève d'exigences distinctes de l'opérateur. Ouvrez Rayhunter et vérifiez la présence d'un enregistrement avec un horodatage plausible. Enregistrez une petite capture de référence. [FAQ EFF sur Rayhunter](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [Assistance Verizon Orbic](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **Vérifiez DagShell sur un appareil préparé ou déjà administré.** Ouvrez le tableau de bord HTTPS, contrôlez la disponibilité et comparez les vues IP et routage avec la configuration connue de votre banc. Consultez les notes de provisionnement pour connaître la version installée et le certificat. Limitez l'exercice au diagnostic en lecture seule. [Documentation du projet DagShell](https://dagnazty.github.io/DagShell/) · [Guide DagShell et Rayhunter](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#capacités-complémentaires)
3. **Ajoutez RayScout via un accès d'administration USB autorisé déjà disponible.** Suivez le [guide d'installation de RayScout](/articles/install-rayscout-orbic-rc400l/) pour le concentrateur ARMv7 et un tableau de bord accessible uniquement par USB. Cette configuration s'ouvre à `http://127.0.0.1:8090` sur l'ordinateur connecté. Un service RayScout standard associé au Wi-Fi utilise l'adresse du tableau. Consultez [la présentation de RayScout](/articles/rayscout-orbic-rc400l-rf-monitoring/) avant d'ajouter un capteur Bluetooth ou une source GPS.
4. **Redémarrez et répétez les contrôles.** Vérifiez la page d'administration d'origine, l'enregistrement Rayhunter et l'état DagShell. Redémarrez RayScout manuellement si vous avez suivi le guide USB uniquement. Un tableau de bord accessible prouve que le service web répond. Un horodatage d'enregistrement plus récent, un état réseau actualisé et des observations récentes vérifient les trois circuits de données.

**Définissez clairement le périmètre d'installation.** Les procédures documentées des projets utilisent des chemins d'accès privilégiés à Orbic. Un appareil préconfiguré avec Rayhunter et DagShell fournit une référence pour les deux premiers tableaux de bord. La procédure USB RayScout suppose que l'accès administratif USB existe déjà. Si votre appareil ne possède pas cet accès, commencez par la démo simulée.

## Vérifiez les services avec une faible charge

Utilisez votre propre point d'accès et une topologie réseau connue. Dans RayScout, cherchez une observation récente de ce point d'accès. Dans DagShell, contrôlez la route et l'état du hotspot. Dans Rayhunter, notez l'heure de l'enregistrement actif et les éventuelles alertes heuristiques nommées. Comparez les résultats à votre configuration connue sans modifier les paramètres pendant le test.

**Des ports différents n'isolent pas les radios.** RayScout interroge les interfaces AT du modem et lit Rayhunter via son interface HTTP locale. Certaines interfaces du modem chevauchent celles de DagShell. Si les résultats se bloquent ou deviennent incohérents, arrêtez l'interrogation supplémentaire du modem et vérifiez à nouveau Rayhunter seul. Comparez après chaque changement et consignez les versions et les symptômes. [Collecteur cellulaire RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [Configuration de l'appareil DagShell](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

Si les trois tableaux de bord échouent, rouvrez la page d'administration Orbic d'origine à `http://192.168.1.1` et vérifiez le Wi-Fi et la passerelle. Si un seul échoue, vérifiez le schéma et le port, puis assurez-vous que le service fonctionne. [Instructions d'administration standard de Verizon](https://www.verizon.com/support/knowledge-base-232789/)

Consultez la [FAQ de compatibilité des appareils Rayhunter](/articles/how-to-flash-rayhunter-devices-complete-guide/#questions-sur-les-appareils-et-la-compatibilité) pour identifier un hotspot, le [guide de dépannage Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) en cas d'échec d'enregistrement et le [guide d'analyse de sécurité Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) pour interpréter les résultats. Une alerte est une piste à examiner. Une session silencieuse n'exclut pas la surveillance. [Constats de l'EFF lors des premiers déploiements](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## Commandez une configuration de référence préparée si nécessaire

STS Collective propose trois options pertinentes pour commander un Orbic. Choisissez RayScout lorsqu'une option DagShell est disponible et vérifiez le firmware, l'étiquette matérielle et les accessoires inclus avant de commander. Utilisez **SIMEONONSECURITY** pour obtenir jusqu'à 20 % de réduction sur les articles admissibles.

- [Orbic RC400L préparé avec Rayhunter et DagShell](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [Orbic avec choix de l'état et du firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [Orbic RC400L en emballage ouvert avec options de micrologiciel](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

Construisez une configuration de référence autour de la première question à laquelle vous voulez répondre. Utilisez Rayhunter pour la signalisation cellulaire, DagShell pour la configuration du hotspot et RayScout pour observer les réseaux sans fil proches. Gardez les enregistrements et les données de localisation en local jusqu'à l'examen de leur contenu.
