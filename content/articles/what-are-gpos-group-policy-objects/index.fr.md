---
title: "Group Policy Objects (GPOs) : un guide du contrôle de Windows"
date: 2023-06-11
toc: true
draft: false
description: "Comment les GPO Windows ciblent les utilisateurs et les ordinateurs, avec un exemple à vérifier avec GPResult."
genre:
- Gestion de réseau
- Objets de stratégie de groupe
- GPO
- Administration Windows
- Infrastructure informatique
- Sécurité réseau
- Active Directory
- Gestion de configuration
- Gestion des stratégies de groupe
- Optimisation réseau
tags:
- GPO
- Objets de stratégie de groupe
- Gestion de réseau
- Administration Windows
- Active Directory
- Gestion de configuration
- Sécurité réseau
- Gestion des stratégies de groupe
- Optimisation réseau
- Infrastructure informatique
- Gestion efficace du réseau
- Optimisation des paramètres réseau
- Politiques de sécurité renforcées
- simplification des opérations
- Bonnes pratiques des stratégies de groupe
- Dépannage des GPO
- Hiérarchie et héritage des GPO
- Console de gestion des stratégies de groupe
- Outils de gestion réseau
- Conseils pour le dépannage des GPO
cover: /img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp
coverAlt: Une image symbolique de style artistique illustrant un réseau d'engrenages interconnectés, symbolisant une gestion et une optimisation efficaces du réseau.
coverCaption: 'Libérez la puissance des GPO : simplifiez la gestion de votre réseau dès aujourd''hui !'
lastmod: 2026-12-29
---
## GPO 101 : Tout ce que vous devez savoir sur les objets de stratégie de groupe

**Un objet de stratégie de groupe (GPO)** réunit des paramètres Windows administrés de manière centralisée dans les **services de domaine Active Directory (AD DS)**. Comment appliquer un réglage de bureau à un utilisateur et un réglage de pare-feu à un ordinateur ? Liez chaque GPO à l’emplacement du compte ciblé. L’exemple ci-dessous montre comment vérifier les deux résultats avec `gpresult`.

{{< youtube id="rEhTzP-ScBo" >}}

### Qu'est-ce que les GPO et comment fonctionnent-ils ?

Un GPO de domaine comporte deux sections. **Configuration ordinateur** gère les paramètres de l’appareil, comme les règles de pare-feu, et s’applique normalement au démarrage. **Configuration utilisateur** gère les paramètres de la session, comme le comportement du bureau, et s’applique normalement à l’ouverture de session. Windows actualise aussi les stratégies applicables en arrière-plan. Par défaut, la portée du compte d’ordinateur et celle du compte utilisateur dépendent de leur emplacement respectif dans Active Directory.

#### Exemple pratique : cibler un utilisateur et un ordinateur

Dans un domaine de test, placez le compte utilisateur `ana` dans `OU=PilotUsers` et le compte de l’ordinateur joint au domaine `PC-01` dans `OU=PilotComputers`. Laissez le traitement en boucle désactivé et vérifiez que les deux liaisons sont actives et que les comptes ciblés satisfont aux filtres.

1. Dans la **console de gestion des stratégies de groupe (GPMC)**, liez `Pilot-User` à `OU=PilotUsers`. Dans **Configuration utilisateur**, activez le paramètre qui retire la commande Exécuter du menu Démarrer.
2. Liez `Pilot-Computer` à `OU=PilotComputers`. Dans **Configuration ordinateur**, activez le pare-feu Windows pour le profil de domaine.
3. Redémarrez `PC-01` et ouvrez une session en tant que `ana`. Exécutez `gpresult /scope user /r` dans sa session. Depuis une invite avec élévation de privilèges sur `PC-01`, exécutez `gpresult /scope computer /r`. Cherchez `Pilot-User` dans les résultats utilisateur et `Pilot-Computer` dans les résultats ordinateur.

Si une personne dont le compte est en dehors de `PilotUsers` ouvre une session sur `PC-01`, le GPO de l’ordinateur s’applique toujours. Si Ana ouvre une session sur un ordinateur du domaine admissible en dehors de `PilotComputers`, son GPO utilisateur s’applique toujours. Sur les appareils partagés, comme les bornes, le [traitement en boucle](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing#loopback-processing-mode) constitue une exception. Selon le mode choisi, Windows ajoute la liste des GPO de l’ordinateur à celle de l’utilisateur ou l’emploie à sa place.

Les GPO offrent une grande configurabilité, permettant aux administrateurs de définir des paramètres dans divers domaines, tels que :

1. **Stratégies de sécurité**. Configurez le pare-feu Windows, les attributions de droits utilisateur et les options de sécurité au moyen de GPO.

2. **Installation et configuration de logiciels** : Les GPO facilitent l'installation et la configuration automatisées de paquets logiciels sur les ordinateurs cibles. Les administrateurs peuvent définir des GPO spécifiant quelles applications doivent être déployées et installées automatiquement sur les ordinateurs du domaine. Cette capacité simplifie la gestion des logiciels et assure des configurations logicielles cohérentes sur le réseau.

3. **Paramètres du bureau** : Les GPO permettent aux administrateurs de définir et appliquer des paramètres du bureau sur les ordinateurs en réseau. Ces paramètres peuvent inclure le fond d'écran, la configuration de l'écran de veille, les préférences de la barre des tâches, et d'autres aspects visuels ou fonctionnels de l'environnement de bureau. En utilisant les GPO pour les paramètres du bureau, les organisations peuvent maintenir une expérience utilisateur standardisée sur leurs ordinateurs en réseau.

4. **Scripts de connexion** : Les GPO peuvent être utilisés pour exécuter des scripts de connexion, qui sont des ensembles d'instructions s'exécutant lors de la connexion d'un utilisateur à son ordinateur. Les scripts de connexion peuvent effectuer diverses actions, telles que le mappage de lecteurs réseau, la connexion à des ressources réseau, l'exécution de commandes, ou la configuration de paramètres utilisateur spécifiques. Cela permet aux administrateurs d'automatiser des tâches et configurations spécifiques à l'utilisateur lors du processus de connexion.

La polyvalence et la puissance des GPO en font un outil essentiel pour une gestion réseau efficace, une application cohérente des politiques et une administration simplifiée. Pour approfondir vos connaissances sur les GPO et apprendre à les exploiter efficacement, vous pouvez consulter la [documentation officielle Microsoft sur la stratégie de groupe](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview).

### Avantages de l'utilisation des GPO

**Les objets de stratégie de groupe (GPO)** offrent de nombreux avantages pour la gestion et la configuration des paramètres au sein de votre réseau. Voici quelques-uns des principaux bénéfices :

1. **Gestion et configuration centralisées** : Les GPO vous permettent de gérer et configurer centralement les paramètres pour des groupes d'ordinateurs ou d'utilisateurs dans votre réseau. Cette approche centralisée simplifie l'administration et fait gagner du temps et des efforts, surtout dans les réseaux de grande taille. Au lieu de configurer manuellement les paramètres sur chaque ordinateur ou compte utilisateur, vous pouvez définir les politiques une fois et les appliquer automatiquement aux cibles concernées.

2. **Application cohérente des politiques** : Avec les GPO, vous pouvez appliquer les politiques et paramètres de manière cohérente sur tout votre réseau. En définissant les politiques au niveau du domaine ou de l'unité organisationnelle (OU), vous vous assurez que tous les ordinateurs et utilisateurs respectent les configurations spécifiées. Cette cohérence renforce la sécurité et réduit les risques de vulnérabilités ou de mauvaises configurations pouvant entraîner des failles de sécurité ou des problèmes opérationnels.

3. **Automatisation des tâches de gestion réseau** : Les GPO permettent d'automatiser diverses tâches de gestion réseau, simplifiant les opérations et assurant la cohérence. Par exemple, vous pouvez utiliser les GPO pour automatiser **l'installation et la configuration des logiciels**, ce qui vous permet de déployer des packages logiciels sur les ordinateurs cibles sans intervention manuelle. De plus, vous pouvez appliquer des **paramètres de bureau** tels que le fond d'écran, l'écran de veille et les options de sécurité sur l'ensemble du réseau. Les GPO permettent également l'exécution de **scripts de connexion** qui effectuent des actions spécifiques lors de la connexion des utilisateurs, comme le mappage de lecteurs réseau ou l'exécution de commandes personnalisées.

En exploitant la puissance des GPO, vous pouvez atteindre une gestion efficace, une application cohérente des politiques et une automatisation simplifiée des tâches de gestion réseau. Cela conduit finalement à une productivité, une sécurité et une stabilité accrues au sein de votre environnement réseau.

Pour en savoir plus sur les GPO et leurs capacités, vous pouvez consulter la [documentation officielle Microsoft sur la stratégie de groupe](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview).


### Hiérarchie et héritage des GPO

Windows traite les stratégies de groupe dans cet ordre par défaut. **Stratégie locale → site → domaine → OU parente → OU enfant**. Une **unité d’organisation (OU)** est un conteneur Active Directory pour des objets tels que les comptes utilisateur et ordinateur. Le GPO est stocké au niveau du domaine. Ses liaisons déterminent où Windows envisage de l’appliquer.

Par exemple, si vous liez un GPO à l’OU `Marketing`, les comptes admissibles de son OU enfant `Design` en héritent normalement. Si un GPO lié à `Design` configure le même paramètre, celui de l’OU enfant l’emporte normalement. Une **liaison forcée** ou un **blocage de l’héritage** modifie ces règles. Les filtres de sécurité et WMI restreignent les destinataires.

Consultez la [documentation Microsoft sur le traitement des stratégies de groupe](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing) pour connaître les règles de priorité et leurs exceptions.


### Console de gestion des stratégies de groupe (GPMC)
La **Console de gestion des stratégies de groupe (GPMC)** est un outil puissant qui facilite la gestion des **objets de stratégie de groupe (GPO)** dans votre réseau. Elle offre une interface graphique conviviale pour créer, modifier et gérer efficacement les GPO.

Avec la GPMC, vous pouvez effectuer diverses tâches liées à la gestion des GPO, notamment :

1. **Visualiser et gérer la hiérarchie des GPO** : La GPMC vous permet de visualiser et de naviguer dans la hiérarchie des GPO de votre réseau. Vous pouvez facilement comprendre les relations entre les différents GPO et leur liaison aux **unités organisationnelles (OU)**.
2. **Créer et modifier des GPO** : La GPMC offre des options intuitives pour créer de nouveaux GPO. Par exemple, vous pouvez cliquer avec le bouton droit sur une OU et sélectionner « Créer un GPO dans ce domaine, et le lier ici ». Cela vous permet d’associer facilement des GPO à des OU spécifiques. Une fois créés, vous pouvez modifier les GPO en les sélectionnant dans la GPMC et en cliquant sur le bouton « Modifier ».
3. **Lier des GPO aux OU** : La GPMC vous permet de lier des GPO à des OU spécifiques, garantissant que les politiques et paramètres définis dans les GPO sont appliqués aux ordinateurs et utilisateurs correspondants dans ces OU. Ce mécanisme de liaison aide à mettre en œuvre des configurations ciblées pour différents groupes de votre réseau.
4. **Afficher le statut et les paramètres des GPO** : La GPMC fournit des informations complètes sur le statut et les paramètres de vos GPO. Vous pouvez facilement vérifier les politiques appliquées, les configurations et les détails d’héritage pour chaque GPO. Cette visibilité vous permet de valider et de dépanner efficacement les déploiements de GPO.
5. **Déléguer les tâches de gestion des GPO** : La GPMC prend en charge la délégation des tâches de gestion des GPO à d’autres administrateurs. Cette fonctionnalité vous permet de répartir les responsabilités et de simplifier les processus de gestion des GPO au sein de votre organisation.

Installez la GPMC en tant que fonctionnalité de Windows Server ou via les **outils d’administration de serveur distant (RSAT)** sur un client Windows pris en charge. Consultez le [guide Microsoft d’installation et de gestion de la GPMC](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console).


### Création et modification des GPO
Créer et modifier des **objets de stratégie de groupe (GPO)** est un processus relativement simple avec la **Console de gestion des stratégies de groupe (GPMC)**. Pour créer un nouveau GPO, il suffit de cliquer avec le bouton droit sur l’OU où vous souhaitez lier le GPO, puis de sélectionner « Créer un GPO dans ce domaine, et le lier ici ». Vous pouvez ensuite donner un nom au GPO et configurer ses paramètres.
Par exemple, liez un GPO de pare-feu à une OU de test contenant des comptes d’ordinateur. Réglez les options sous **Configuration ordinateur** et vérifiez le résultat sur un ordinateur pilote avant d’élargir la portée.

Pour modifier un GPO, il vous suffit de sélectionner le GPO dans la GPMC et de cliquer sur le bouton « Modifier ». Cela ouvrira l’**Éditeur de stratégie de groupe**, qui vous permet de configurer les paramètres du GPO. Dans l’Éditeur de stratégie de groupe, vous pouvez naviguer à travers différentes catégories de stratégies et modifier leurs paramètres selon vos besoins.
Par exemple, supposons que vous ayez un GPO existant qui définit les paramètres du bureau pour un groupe d’utilisateurs. Vous pouvez sélectionner ce GPO dans la GPMC, cliquer sur le bouton « Modifier », puis naviguer vers la section « Configuration utilisateur » dans l’Éditeur de stratégie de groupe. À partir de là, vous pouvez modifier divers paramètres liés à l’environnement du bureau, tels que le fond d’écran, l’économiseur d’écran ou la redirection de dossiers.

Lors de la création et de la modification des GPO, il est important de suivre les **bonnes pratiques** pour garantir que vos GPO soient efficaces et performants. Cela inclut **tester les GPO** dans un environnement non productif avant de les déployer sur votre réseau, ainsi que **documenter vos configurations de GPO** pour référence future. Suivre ces pratiques aide à minimiser les risques de conséquences inattendues et garantit que vos GPO correspondent aux exigences de votre réseau.

Pour des informations plus détaillées sur la création et la modification des GPO, vous pouvez consulter la [documentation officielle de Microsoft](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console).

### Paramètres et configurations courants des GPO

En ce qui concerne les **objets de stratégie de groupe (GPO)**, il existe de nombreux paramètres et configurations qui peuvent être utilisés pour gérer et contrôler votre réseau. Voici quelques-uns des paramètres et configurations les plus courants :

- **Stratégies de sécurité**. Configurez le pare-feu Windows, les attributions de droits utilisateur et les options de sécurité au moyen de GPO.

- **Installation et configuration de logiciels** : les GPO offrent un mécanisme puissant pour **déployer des applications** et **configurer les paramètres des applications** sur les ordinateurs du réseau. Vous pouvez utiliser les GPO pour installer automatiquement des packages logiciels, personnaliser les paramètres des applications et assurer une configuration logicielle cohérente sur votre réseau. Par exemple, vous pouvez déployer des outils de productivité comme Microsoft Office ou des applications métier spécifiques à votre organisation.

- **Paramètres du bureau** : avec les GPO, vous pouvez définir et appliquer des **paramètres du bureau** sur les ordinateurs du réseau. Cela inclut la configuration du fond d’écran, de l’économiseur d’écran, des préférences de la barre des tâches, et plus encore. En imposant des paramètres de bureau standardisés, vous assurez une expérience utilisateur cohérente et maintenez une cohésion visuelle dans toute votre organisation.

- **Scripts de connexion** : les GPO permettent l’exécution de **scripts de connexion** lorsque les utilisateurs se connectent à leurs ordinateurs. Ces scripts peuvent effectuer diverses actions, telles que le mappage de lecteurs réseau, la connexion à des ressources, l’exécution de commandes ou la configuration de paramètres spécifiques à l’utilisateur. Les scripts de connexion automatisent les tâches répétitives et vous permettent de personnaliser l’environnement utilisateur lors de la connexion.

- **Paramètres Microsoft Edge**. Utilisez les modèles d’administration d’Edge pour gérer des options telles que la page d’accueil et le proxy. Consultez le [guide Microsoft de configuration d’Edge par stratégie de groupe](https://learn.microsoft.com/en-us/deployedge/configure-microsoft-edge).

- **Paramètres de Windows Update** : les GPO vous permettent de configurer les **paramètres de Windows Update** sur les ordinateurs du réseau. Vous pouvez spécifier des politiques de mise à jour automatique, planifier les installations de mises à jour et contrôler le comportement des mises à jour. Cela garantit que les ordinateurs de votre réseau restent à jour avec les derniers correctifs de sécurité et mises à jour fonctionnelles.

Microsoft explique comment la [portée et le filtrage des stratégies de groupe](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope) déterminent les destinataires de ces paramètres.

En utilisant la puissance des GPO et en personnalisant ces paramètres pour répondre aux objectifs de votre organisation, vous pouvez établir un environnement réseau bien géré et contrôlé, adapté à vos besoins spécifiques.

### Résolution des problèmes liés aux GPO

Commencez par l’ordinateur et le compte utilisateur concernés. Les résultats indiquent les stratégies appliquées par Windows à la session et à l’appareil.

- **Un GPO manque**. Dans la session de l’utilisateur concerné, exécutez `gpresult /scope user /r`. Pour les stratégies ordinateur, exécutez `gpresult /scope computer /r` depuis une invite avec élévation de privilèges sur l’appareil concerné. Si le GPO est absent, vérifiez l’OU du compte, l’état de la liaison, la section du GPO et les éventuels filtres de sécurité ou WMI.
- **Un autre paramètre l’emporte**. Consultez un rapport HTML de GPResult pour identifier le paramètre effectif et le GPO prioritaire. Dans GPMC, **Résultats de stratégie de groupe** montre ce qui s’est appliqué et **Modélisation de stratégie de groupe** simule des changements.
- **Les résultats varient selon le contrôleur de domaine**. Vérifiez la réplication Active Directory du conteneur du GPO et la réplication de ses fichiers dans SYSVOL.

Suivez le [guide de dépannage avec GPResult](/articles/gpresult-troubleshoot-group-policy/) pour générer un rapport HTML et interpréter les stratégies absentes ou refusées. Pour comparer les rapports avant et après chaque changement, suivez le [laboratoire GPResult dans une seule unité d’organisation de test](/articles/group-policy-not-applying-gpresult/).

Suivez le [guide Microsoft de dépannage des stratégies de groupe](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) pour recueillir un rapport GPResult et consulter le journal des événements. La [référence de la commande `gpresult`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) répertorie les options de rapport.

### Meilleures pratiques pour la gestion des GPO

Pour maximiser l'efficacité et la performance de vos **objets de stratégie de groupe (GPO)**, vous devez suivre les **meilleures pratiques pour la gestion des GPO**. En respectant ces pratiques, vous assurez le bon déroulement de vos **tâches de gestion réseau**. Voici quelques meilleures pratiques recommandées :

- **Tester les GPO dans un environnement non productif** : Avant de déployer les GPO sur votre réseau de production, vous devez **les tester dans un environnement non productif**. Cela vous permet d'identifier et de corriger d'éventuels problèmes ou conflits avant qu'ils n'affectent votre réseau en production.

- **Documenter les configurations des GPO** : **Documenter vos configurations de GPO** est essentiel pour référence future et dépannage. Cette documentation doit inclure des détails tels que le **but du GPO**, ses **paramètres**, ainsi que toute **dépendance ou exigence**.

- **Utiliser des noms descriptifs** : Attribuez des **noms descriptifs et significatifs** à vos GPO. Des noms clairs et intuitifs facilitent l'identification de la fonction ou de l'objectif de chaque GPO, surtout lorsque vous gérez de nombreux GPO dans votre réseau.

- **Filtrer pour réduire la portée**. Une liaison définit la portée initiale du GPO. Le filtrage de sécurité restreint les comptes admissibles selon leurs autorisations. Le filtre WMI évalue des conditions sur l’ordinateur cible.

- **Éviter la surcomplication des GPO** : Bien que les GPO offrent une grande flexibilité, il est important de **ne pas les surcharger**. Inclure trop de paramètres ou configurations dans un seul GPO peut rendre sa gestion et son dépannage difficiles. Envisagez plutôt de créer des GPO distincts pour différents objectifs ou configurations, en gardant chaque GPO concentré sur un ensemble spécifique de paramètres.

En appliquant ces meilleures pratiques, vous pouvez optimiser la gestion de vos GPO, simplifier les tâches de configuration réseau et garantir un fonctionnement cohérent et efficace de votre réseau.

Pour des conseils supplémentaires sur les meilleures pratiques de gestion des GPO, vous pouvez consulter **la documentation officielle de Microsoft sur la gestion des stratégies de groupe**. Cette ressource fournit des informations détaillées et des recommandations pour vous aider à gérer efficacement les GPO dans votre réseau.

## Conclusion

{{< figure src="gpo-hierarchy-inheritance-active-directory.webp" alt="Diagramme montrant la hiérarchie et l'héritage des GPO au sein d'un domaine Active Directory, des GPO au niveau du domaine jusqu'aux GPO des unités organisationnelles" >}}

En résumé, les **objets de stratégie de groupe (GPO)** offrent des avantages significatifs pour gérer et configurer les paramètres au sein d'un réseau Windows. En utilisant la hiérarchie et l'héritage des GPO, la console de gestion des stratégies de groupe (GPMC), et en respectant les meilleures pratiques, vous pouvez gérer efficacement les GPO et maintenir la cohérence sur votre réseau.

Les GPO fournissent un contrôle centralisé sur des aspects critiques tels que les **politiques de sécurité**, les **installations de logiciels** et les **paramètres du bureau**. Ce niveau de contrôle aide à appliquer des configurations standardisées, renforcer la sécurité et simplifier les tâches de gestion réseau.

Choisissez la liaison selon l’emplacement du compte ciblé. Avec le traitement par défaut, utilisez l’OU du compte d’ordinateur pour les paramètres de l’appareil et celle du compte utilisateur pour les paramètres de session. Vérifiez les deux résultats sur un ordinateur pilote avant d’élargir la portée.

La **console de gestion des stratégies de groupe (GPMC)** est un outil puissant qui facilite la gestion et l'administration des GPO. Elle offre une interface complète pour créer, modifier et lier les GPO aux conteneurs appropriés dans votre réseau. De plus, la GPMC permet d'effectuer des tâches avancées telles que la sauvegarde et la restauration, la génération de rapports et la délégation des permissions administratives.

Lors du dépannage des problèmes liés aux GPO, des outils comme **GPResult** et **Group Policy Modeling** peuvent aider à diagnostiquer et résoudre les problèmes. GPResult vous permet de voir les paramètres GPO appliqués à un ordinateur ou utilisateur spécifique, tandis que Group Policy Modeling vous permet de simuler l'application des GPO pour identifier d'éventuels conflits ou divergences.

En suivant les **meilleures pratiques pour la gestion des GPO**, notamment tester les GPO dans un environnement non productif, documenter les configurations, utiliser des noms descriptifs, mettre en œuvre un filtrage de sécurité et éviter la surcomplication, vous pouvez optimiser l'efficacité et la performance de vos GPO.

Globalement, les GPO aident les administrateurs informatiques à simplifier les tâches de gestion réseau, appliquer des configurations cohérentes et renforcer la sécurité dans leurs réseaux Windows. Adopter les GPO ainsi que leurs outils et meilleures pratiques associées peut considérablement améliorer votre administration informatique et contribuer à un environnement réseau bien géré.

Pour plus d'informations et des conseils détaillés sur la gestion des GPO, vous pouvez consulter **la documentation officielle de Microsoft sur les stratégies de groupe**. Cette ressource fournit des informations complètes, des exemples et des meilleures pratiques pour vous aider à utiliser efficacement les GPO dans votre réseau.

## Références

- [Présentation des stratégies de groupe - Documentation Microsoft](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview)
- [Console de gestion des stratégies de groupe (GPMC) sur Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console)
- [Dépannage des stratégies de groupe - Documentation Microsoft](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance)
- [Portée et filtrage des stratégies de groupe sur Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope)
