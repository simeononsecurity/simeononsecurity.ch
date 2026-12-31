---
title: "NIST SP 800-88 rév. 2 : guide d’assainissement des supports"
date: 2023-02-11
lastmod: 2026-12-31
toc: true
draft: false
description: "Choisissez Clear, Purge ou Destroy pour les HDD, SSD et supports flash amovibles. Vérifiez et consignez le résultat."
tags: ["Assainissement des supports", "NIST SP 800-88", "Disques durs", "SSD", "Clés USB", "Disques optiques", "Sécurité des données"]
cover: "/img/cover/An_image_of_a_person_holding_a_USB_flash_drive_with_a_shreder.webp"
coverAlt: "Une personne tient une clé USB près d’un broyeur"
coverCaption: ""
---

Une suppression ordinaire ou un formatage rapide laisse parfois des fichiers sensibles récupérables sur les disques durs, les SSD et les clés USB mis hors service. Comment assainir votre support avant de le réutiliser ou de le mettre au rebut ? Choisissez **Clear, Purge ou Destroy** selon la technologie, la sensibilité des données, la destination du support et les règles de votre organisation. La publication [NIST SP 800-88 rév. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) a remplacé la révision 1 en septembre 2025.

{{< section-alias "pourquoi-assainir-les-supports-amovibles-" "méthodes-de-destruction-de-nist-800-88-revision-1" "destruction-physique" "clear-effacement" "purge" >}}

## Effacement logique, purge et destruction

- **Effacement logique (Clear).** Appliquez une technique logique à tous les emplacements de stockage adressables par l’utilisateur. Le but est de contrer les techniques simples et non invasives de récupération par l’interface utilisateur.
- **Purge.** La récupération devient irréalisable avec les techniques de laboratoire les plus avancées et le support reste potentiellement réutilisable. Privilégiez la purge si possible. Selon le matériel, une technique approuvée peut employer une commande dédiée d’écrasement, un effacement par blocs ou un effacement cryptographique. Répéter l’écrasement depuis l’hôte ne transforme pas un effacement logique en purge.
- **Destruction (Destroy).** La récupération devient irréalisable avec les techniques de laboratoire les plus avancées et le support devient impropre au stockage. Employez des équipements approuvés et un procédé adapté au support.

La rév. 2 définit le cadre de décision et d’assurance. Pour les techniques propres au matériel, consultez la norme [IEEE 2883](https://standards.ieee.org/ieee/2883/10277/) ou une autre norme acceptée par votre organisation. Vérifiez le modèle exact et son interface au regard de la procédure approuvée.

## Choisir une technique selon le support

- **Disque dur magnétique (HDD).** Si la politique autorise Clear, utilisez un écrasement approuvé de tous les emplacements adressables par l’utilisateur. Pour une purge, employez une technique approuvée interne au dispositif dont la couverture des zones inaccessibles aux écritures ordinaires, comme les secteurs réaffectés, est documentée. Une démagnétisation approuvée convient aux disques magnétiques compatibles si leur réutilisation est inutile.
- **SSD.** La répartition de l’usure, l’espace de réserve et les blocs réaffectés limitent la portée des écritures de l’hôte. Pour une purge, utilisez une technique approuvée prise en charge par le dispositif, comme l’effacement par blocs ou un effacement cryptographique conforme aux conditions requises. La démagnétisation est inefficace sur les SSD.
- **Clé USB ou carte mémoire.** Si la politique autorise Clear, utilisez une technique approuvée couvrant tout l’espace adressable par l’utilisateur. Vérifiez si le matériel et la connexion donnent accès à une technique approuvée de purge. Si la purge est obligatoire et qu’aucune technique approuvée n’est à la fois disponible et vérifiable, utilisez un procédé approuvé de destruction.
- **Disque optique.** Si aucune technique logique approuvée n’atteint le niveau de protection exigé, par exemple pour un CD, un DVD ou un disque Blu-ray enregistrable une seule fois, choisissez un procédé approuvé de destruction des disques optiques.

Recourez à l’**effacement cryptographique** uniquement si un chiffrement adéquat a protégé toutes les données visées dès le départ ou depuis le dernier assainissement efficace, et si le procédé assainit toutes les copies de clés pertinentes, y compris les sauvegardes récupérables et les copies sous séquestre. Vérifiez les garanties de l’implémentation et la couverture des clés. Voir [rév. 2, section 3.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "conclusion" >}}

## Vérifier, valider et consigner

1. **Vérifiez l’exécution.** Contrôlez l’état d’achèvement, les erreurs, les anomalies et l’état du dispositif. En cas de destruction, inspectez les fragments et confirmez les équipements employés.
2. **Validez le résultat.** Déterminez si la technique et les preuves satisfont au niveau de protection requis. Si la validation échoue, gardez le support sous garde contrôlée et employez une autre technique approuvée ou une méthode plus rigoureuse.
3. **Consignez le sort du support.** Notez son identifiant, son type, la méthode, la technique, l’opérateur, la date, les preuves de vérification, la décision de validation et la destination. Voir [rév. 2, sections 4.5–4.6 et annexe C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Prenons un SSD contenant des données sensibles qui doit quitter votre organisation. Si la politique exige une purge et que le modèle prend en charge un effacement par blocs approuvé, consignez le résultat de la commande et validez sa couverture avant la remise du support. Si le SSD signale une erreur et qu’aucune autre technique de purge approuvée ne convient, gardez le disque jusqu’à sa destruction approuvée et consignez sa destination finale.

Si un outil propose un ancien profil d’écrasement, vérifiez sa couverture réelle et son approbation avant de choisir une méthode. Voir l’[historique des profils d’écrasement DoD 5220.22-M](/articles/dod-5220.22-m-data-sanitization-summarized/).
