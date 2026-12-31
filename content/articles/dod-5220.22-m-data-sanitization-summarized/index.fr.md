---
title: "Écrasement DoD 5220.22-M et assainissement actuel des supports"
date: 2023-02-12
lastmod: 2026-12-31
toc: true
draft: false
description: "Que signifiait l’écrasement DoD 5220.22-M ? Comment choisir et vérifier une méthode d’assainissement des supports ?"
tags: ["DoD 5220.22-M", "Assainissement des supports", "NISPOM", "NIST SP 800-88", "Écrasement des données", "Sécurité des données"]
cover: "/img/cover/An_image_of_a_hard_drive_being_securely_erased_using_data.webp"
coverAlt: "Un disque dur accompagné d’un symbole d’effacement sécurisé des données"
coverCaption: ""
---

Votre logiciel d’effacement propose un profil **DoD 5220.22-M**. Convient-il avant de céder un disque mis hors service ? Ce libellé désigne un ancien profil d’écrasement. Choisissez une technique selon l’appareil, la sensibilité des données, la destination du support et les règles qui s’y appliquent. [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) fournit le cadre actuel d’assainissement des supports.

{{< section-alias "quest-ce-que-la-spécification-dod-522022-m-" "pourquoi-la-spécification-dod-522022-m-est-elle-importante-" >}}

## Ce que désignait l’ancien libellé

DoD 5220.22-M était le **manuel d’application du programme national américain de sécurité industrielle (NISPOM)**. Une ancienne grille d’effacement et d’assainissement prévoyait une séquence d’écrasement pour les disques magnétiques concernés. Elle consistait à écrire un caractère, son complément et un caractère aléatoire, puis à vérifier le résultat. La grille excluait cette méthode pour les supports contenant des informations classées Très secret. Voir [l’ancienne grille du NISPOM, méthode d](https://allegrosupport.com/products/d522022m.pdf).

Le département américain de la Défense a retiré les spécifications d’écrasement du manuel en 2006. L’actuelle [règle NISPOM, 32 CFR partie 117](https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-D/part-117) régit la protection des informations classifiées dans le programme national de sécurité industrielle. Pour les supports classifiés visés, respectez le contrat applicable et les consignes de l’autorité de sécurité compétente. Voir les §§ 117.15(g) et 117.18 ainsi que [NIST Rev. 2, section 3.1.1, note 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "mise-en-œuvre-de-la-spécification-dod-522022-m" "comment-la-spécification-dod-522022-m-est-elle-utilisée-" "exemples-de-logiciels-de-désinfection-des-données-conformes-à-la-spécification-dod-522022-m" >}}

## Choisir une méthode et un outil actuels

- **Disque dur magnétique (HDD).** Un écrasement approuvé de tout l’espace adressable par l’utilisateur convient au niveau Clear (effacement) si la politique accepte ce niveau. Si elle impose Purge (purge), choisissez une technique approuvée qui couvre les zones requises de l’appareil.
- **SSD, clé USB ou carte mémoire.** Les passes d’écrasement ordinaires laissent de côté les zones que l’hôte ne peut pas adresser. Si Purge est exigé, utilisez une technique approuvée et prise en charge par l’appareil. Faute de technique Purge approuvée, disponible et vérifiable, recourez à une destruction approuvée.
- **Éléments de preuve produits par l’outil.** Vérifiez le modèle exact et l’interface, les zones couvertes, les erreurs signalées et les enregistrements produits. Un profil du fabricant ou un nombre de passes ne suffit pas à démontrer la conformité ni l’efficacité de l’assainissement.

Le [guide d’assainissement des supports du NIST Rev. 2](/articles/nist-800-88-ways-of-sanitizing-removable-media/) explique comment choisir entre Clear (effacement), Purge (purge) et Destroy (destruction). Il présente les conditions de l’effacement cryptographique et les normes relatives aux appareils auxquelles renvoie la révision 2.

{{< section-alias "conformité-à-la-spécification-dod-522022-m" "conclusion" >}}

## Vérifier le résultat avant la sortie du support

Contrôlez l’état d’achèvement et les erreurs ou, après destruction, examinez les restes. Validez le résultat au regard de votre politique et des données visées. Consignez l’appareil, la méthode, la technique et l’outil, l’opérateur, la date, les preuves de vérification, la décision de validation et le devenir du support. Gardez sous contrôle les appareils dont l’assainissement a échoué pendant que vous choisissez une autre technique approuvée ou soumettez le cas au niveau supérieur. Voir [NIST Rev. 2, sections 4.5–4.6 et annexe C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Par exemple, si votre politique impose Purge avant la sortie d’une clé USB de votre organisation, un rapport confirmant trois passes d’écriture ordinaires depuis l’hôte ne satisfait pas cette exigence. Sans technique Purge approuvée pour l’appareil, consignez le rejet et appliquez une destruction approuvée avant de faire sortir le support de votre contrôle.
