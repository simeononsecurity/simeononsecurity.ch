---
title: "CompTIA Network+ N10-009 : Diagnostic réseau et périmètre du changement"
date: 2023-07-27
lastmod: 2027-01-01
toc: true
draft: false
description: "Testez une hypothèse, limitez la correction et vérifiez le service pour les utilisateurs concernés et non concernés."
genre: ["Enseignement des technologies de l'information", "Dépannage du réseau", "Certification de réseau", "Formation informatique", "Réseaux informatiques", "Compétences informatiques", "Connaissances techniques", "Professionnels de l'informatique", "Concepts de mise en réseau", "Soutien au réseau"]
tags: ["méthodologie de dépannage des réseaux", "problèmes de réseau", "Professionnels de l'informatique", "Modèle OSI", "outils de réseau", "étapes de dépannage", "performance du réseau", "Compétences informatiques", "résolution de problèmes", "diagnostic du réseau", "documenter le dépannage", "configuration du réseau", "collaboration des utilisateurs", "les réglementations gouvernementales", "normes industrielles", "PCI DSS", "HIPAA", "GDPR", "documentation du réseau", "l'amélioration continue", "base de connaissances du réseau", "fonctionnalité du système", "mesures préventives", "optimisation des performances du réseau", "outils de dépannage du réseau", "connectivité du réseau", "Cours de formation en informatique", "processus de dépannage du réseau", "techniques de dépannage des réseaux", "meilleures pratiques en matière de soutien au réseau", "guide de dépannage du réseau"]
cover: "/img/cover/An_illustration_depicting_a_network_engineer_u.webp"
coverAlt: "Illustration représentant un ingénieur réseau utilisant une loupe pour analyser les connexions réseau et résoudre les problèmes."
coverCaption: "Libérez vos compétences en matière de dépannage de réseaux"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Revenir au cours Network+](/network-plus-start)

## Repérer et résoudre une panne réseau {#introduction}

Le dépannage des réseaux est une compétence essentielle pour les professionnels de l'informatique afin d'identifier et de résoudre les problèmes des réseaux informatiques. Qu'il s'agisse d'une connexion Internet lente, de pannes de réseau ou de problèmes de connectivité, le **dépannage réseau** vous permet de **diagnostiquer** et de **réparer** ces problèmes de manière efficace. Dans cet article, nous allons explorer la **méthodologie** du dépannage réseau, y compris les étapes à suivre et les outils utilisés.

______

## Identifier le problème

La première étape du dépannage d'un réseau consiste à **identifier le problème**. Cela implique de **réunir des informations**, **interroger les utilisateurs** et **déterminer les symptômes**. Pour recueillir des informations, vous pouvez commencer par interroger les utilisateurs concernés sur le problème qu'ils rencontrent. Il est essentiel de comprendre les symptômes et l'étendue du problème pour réduire les causes possibles.

Au cours de cette étape, il est essentiel de documenter les informations recueillies, y compris les appareils concernés, la configuration du réseau et les éventuels messages d'erreur. **Une documentation correcte** aide à maintenir une approche organisée et permet une **collaboration efficace** avec les autres membres de l'équipe ou une assistance externe si nécessaire.

______

## Établir une théorie de la cause probable

Une fois que vous avez rassemblé les informations nécessaires, l'étape suivante consiste à **établir une théorie de la cause probable**. Cela implique d'envisager plusieurs approches et d'utiliser le modèle **OSI** comme cadre de dépannage.

Le modèle **OSI (interconnexion de systèmes ouverts)** est un modèle conceptuel qui décrit comment les différents protocoles de réseau interagissent et permettent la communication entre les appareils. Il se compose de sept couches : **Physique, Liaison de données, Réseau, Transport, Session, Présentation et Application**. En analysant les symptômes et en identifiant la couche affectée, vous pouvez réduire les causes potentielles.

Par exemple, si le problème est lié à la connectivité internet, il peut être causé par un problème au niveau de la couche **Réseau**, tel qu'un adressage IP incorrect ou des problèmes de routage. En utilisant le modèle OSI, vous pouvez élaborer une théorie sur la cause probable et concentrer vos efforts de dépannage en conséquence.

______

## Tester la théorie pour déterminer la cause

Une fois que vous avez établi une théorie de la cause probable, il est temps de **tester la théorie** pour déterminer la cause réelle du problème. Cette étape implique une approche systématique pour **confirmer ou rétablir** les théories élaborées au cours de l'étape précédente.

Selon la nature du problème, vous pouvez utiliser divers **outils de dépannage réseau** pour recueillir davantage d'informations et valider vos théories. Ces outils peuvent inclure **ping**, **traceroute**, **analyseurs de réseau** et **analyseurs de ports**. En utilisant ces outils, vous pouvez effectuer des tests pour vérifier la connectivité, analyser le trafic réseau et identifier toute anomalie.

Au cours de cette étape, il est important de **documenter vos résultats** et de mettre à jour votre théorie des causes probables si nécessaire. Cette documentation aide à maintenir une **base de connaissances** des étapes de dépannage et permet une **résolution plus rapide** de problèmes similaires à l'avenir.

______

## Établir un plan d'action

La théorie de la cause étant confirmée, l'étape suivante consiste à **établir un plan d'action** pour résoudre le problème. Ce plan doit inclure les étapes, les procédures et les ressources nécessaires pour résoudre le problème. Il est important de prendre en compte les **effets potentiels** de la solution proposée sur le réseau et ses utilisateurs.

Dans certains cas, la résolution peut impliquer des changements de configuration, le remplacement de matériel défectueux ou la mise à jour de micrologiciels ou de logiciels. Il est essentiel de suivre les **meilleures pratiques** et d'adhérer à toutes les **réglementations gouvernementales** ou **normes industrielles** pertinentes au cours du processus de dépannage. Appliquez **PCI DSS** aux systèmes de paiement concernés et les obligations **HIPAA** ou **RGPD** applicables aux données. Consignez les contrôles requis et vérifiez-les après la modification. [Exigences de PCI DSS](https://www.pcisecuritystandards.org/standards/pci-dss/) · [Règle de sécurité HIPAA](https://www.hhs.gov/hipaa/for-professionals/security/index.html) · [Article 32 du RGPD](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32016R0679)

### Planifier une correction limitée et son retour arrière {#plan-a-scoped-repair}

Le relevé approuvé du laboratoire indique qu’une étendue DHCP distribue un mauvais résolveur DNS. Une étendue voisine sur le même serveur distribue toujours le résolveur approuvé. Le support est autorisé à corriger l’étendue touchée. Quels utilisateurs risquent d’être affectés par une modification du serveur entier ? Quel résultat déclencherait le retour arrière ?

Consignez l’ancienne valeur de l’option et l’étendue touchée. Modifiez uniquement cette étendue. Vérifiez un nouveau bail, la résolution des noms et la tâche initiale de l’utilisateur. Répétez le test de service depuis l’étendue non touchée. Si le service s’y dégrade, arrêtez-vous et appliquez le retour arrière approuvé. Notez les deux résultats avant de fermer le ticket.

______

## Mettre en œuvre la solution ou passer à l'échelon supérieur

Après avoir établi un plan d'action, vous pouvez passer à la **mise en œuvre de la solution** en fonction du plan d'action choisi. Cette étape consiste à exécuter les mesures nécessaires pour résoudre le problème et rétablir le fonctionnement normal du réseau.

Pendant la mise en œuvre, il est important de **surveiller les progrès** et de vérifier que les changements prévus prennent effet comme prévu. Si la solution initiale ne fonctionne pas ou si vous rencontrez des difficultés inattendues, il peut s'avérer nécessaire de **faire remonter le problème** à un niveau de support plus élevé, comme les ingénieurs réseau ou le support du fournisseur.

______

## Vérifier le fonctionnement complet du système

Une fois la solution mise en œuvre, il est essentiel de **vérifier le fonctionnement complet du système**. Cette étape permet de s'assurer que le problème est résolu et que le réseau fonctionne comme prévu. Vous pouvez effectuer des tests pour valider la connectivité, vérifier s'il reste des erreurs et évaluer les performances globales du réseau.

En outre, il est essentiel de **mettre en œuvre des mesures préventives** pour éviter des problèmes similaires à l'avenir. Il peut s'agir de **mettre à jour la documentation**, **configurer les outils de surveillance** ou **former les utilisateurs** aux meilleures pratiques en matière d'utilisation et de dépannage du réseau.

______

## Documenter les constatations, les actions, les résultats et les leçons tirées de l'expérience

Enfin, il est important de **documenter** toutes les constatations, les actions entreprises, les résultats et les enseignements tirés tout au long du processus de dépannage. Cette documentation sert de **référence** pour les scénarios de dépannage futurs et contribue à **l'amélioration continue** des opérations du réseau.

En conservant une **base de connaissances** des problèmes antérieurs et de leur résolution, vous pouvez rationaliser le processus de dépannage et éviter de répéter les mêmes étapes. La documentation permet également un **partage des connaissances** efficace au sein de l'équipe et garantit la préservation de l'expertise collective.

______

## Récapitulatif de la méthode de dépannage {#conclusion}

Le dépannage des réseaux est un processus systématique qui consiste à identifier et à résoudre les problèmes des réseaux informatiques. En suivant une méthodologie bien définie, les professionnels de l'informatique peuvent diagnostiquer et résoudre efficacement les problèmes de réseau, minimisant ainsi les temps d'arrêt et garantissant une performance optimale du réseau.

N'oubliez pas de recueillir des informations, d'établir des théories basées sur le modèle OSI, de tester ces théories, de créer un plan d'action, de mettre en œuvre des solutions, de vérifier la fonctionnalité du système et de documenter l'ensemble du processus. En suivant ces étapes et en utilisant les bons outils, vous pouvez devenir un dépanneur de réseau compétent.

## Choisir le point de départ des tests (objectif 5.1)

PC-A n’ouvre pas un site sur SRV1. Demandez ce qui a changé, confirmez le symptôme et vérifiez les causes simples comme un câble débranché ou un nom mal saisi. Consignez séparément les pannes indépendantes pour éviter qu’une réparation en masque une autre.

| Approche | Premier contrôle | Comment choisir la suite ? |
|---|---|---|
| **Ascendante** | Examinez l’état de la liaison et le câblage. | Si la liaison fonctionne, vérifiez le VLAN d’accès et les paramètres IP. |
| **Descendante** | Lisez l’erreur applicative et comparez le nom demandé au nom attendu. | Une erreur de résolution oriente vers les paramètres du résolveur et l’accessibilité du DNS. |
| **Diviser pour régner** | Testez un service connu pour accepter les requêtes par adresse IP. | En cas de succès, examinez la résolution de noms et les paramètres applicatifs. Sinon, contrôlez la passerelle, la route et les règles de filtrage. |

Un échec de ping admet plusieurs causes. Vérifiez si la destination répond habituellement à ICMP avant de conclure à une rupture de chemin.

### Décider quand transmettre le dossier (objectif 5.1)

Deux utilisateurs appellent après un déplacement de bureaux. Le premier ne voit aucun voyant de liaison. Le second atteint l’application par adresse mais reçoit une erreur de résolution de noms. Ouvrez deux dossiers et reproduisez si possible chaque symptôme dans le laboratoire autorisé.

Pour le premier, un cordon de brassage vérifié rétablit la liaison et l’utilisateur effectue une transaction. Consignez le remplacement, étiquetez le cordon défectueux et actualisez le plan de câblage. Pour le second, le résolveur configuré donne une réponse inattendue. Transmettez au responsable DNS si modifier la zone dépasse vos droits. Joignez la requête, l’enregistrement attendu, la réponse obtenue, l’horodatage et les conséquences métier. Gardez le dossier ouvert jusqu’à la réussite de la tâche initiale par nom.

## Étapes suivantes

Poursuivez avec [Diagnostic des problèmes de connexion par câble (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) ou revenez au [cours Network+](/network-plus-start/).

## Atelier progressif, étape 27 : méthode de diagnostic

Étendez la [topologie commune du cours](/network-plus-start/#laboratoire-progressif-n10-009) dans une copie isolée du simulateur. Enregistrez l’état initial sous le nom `27-before`.

**Configurez et vérifiez :** Produisez un schéma, une configuration, une capture, un journal, un ticket ou un compte rendu de test. Couvrez le périmètre, la sécurité, l’état initial, les hypothèses, les tests, l’approbation, le retour arrière, la vérification, la confirmation de l’utilisateur, l’escalade et la documentation. Associez chaque choix à R1, R2, SW1, SW2, AP1, SRV1 ou à un terminal. Notez le résultat attendu et le résultat observé.

### Introduire une panne et rétablir le service

Utilisez une panne choisie par un camarade. Testez d’abord une hypothèse erronée, corrigez la cause étayée par les preuves, puis rétablissez l’état initial.

### Document à remettre et critère de réussite

Remettez **`27-network-troubleshooting-methodology.md`** avec l’objectif, les nœuds touchés, le risque, le retour arrière et les preuves de l’état initial, de la panne, du rétablissement et du nettoyage.

**Réussite :** Le compte rendu couvre chaque thème, étaye le diagnostic et apporte la preuve de la remise en service et du nettoyage.

[Étape précédente](/network-plus/network-plus-course-network-software-tools-commands/) | [Étape suivante (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/)

### Procédure reproductible et exemple de ticket

Configurez `10.10.10.254` comme passerelle de PC-A pour créer la panne de laboratoire. Comparez cette valeur à l’état initial. Si le test direct par adresse échoue, examinez le chemin réseau avant le DNS. Exemple de début de ticket : `scope PC-A beyond local subnet, safety no production access, baseline gateway 10.10.10.1, direct-IP test failed, observed gateway 10.10.10.254, gateway mismatch supported by ipconfig`. Corrigez la passerelle, vérifiez l’accès à SRV1 et à l’interface de bouclage de R2, notez la confirmation de l’utilisateur et restaurez le fichier initial.

### Décider de la clôture du ticket (objectif 5.1)

Utilisez les résultats fournis d’une agence simulée. SRV1 héberge `portal.lab.example` et répond normalement à ICMP. Après avoir restauré la passerelle de PC-A à `10.10.10.1`, PC-A atteint SRV1 à `10.10.30.10` et l’interface de bouclage de R2 à `198.51.100.1`. L’utilisateur constate toujours une erreur de résolution du nom. Consignez le rétablissement de la connectivité IP et laissez le ticket ouvert. Comparez le serveur DNS configuré et l’enregistrement attendu avec la réponse réelle. Transmettez le ticket au responsable du DNS si la correction dépasse votre autorisation.

Le responsable du DNS corrige l’enregistrement de test. PC-A résout le nom vers SRV1 et l’utilisateur termine sa tâche initiale. Notez le résultat et l’heure du test par adresse, la réponse DNS corrigée, le résultat de l’application et la confirmation de l’utilisateur. Mettez à jour les notes de référence ou l’alerte d’écart de passerelle. Clôturez le ticket après avoir sauvegardé les preuves du rétablissement et du nettoyage.

### Référence principale

- [Objectifs de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectifs actuels du N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
