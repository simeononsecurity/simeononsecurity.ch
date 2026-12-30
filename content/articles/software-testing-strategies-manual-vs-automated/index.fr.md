---
title: "Tests de logiciels manuels ou automatisés : Choisir la bonne stratégie"
date: 2023-06-03
lastmod: 2026-12-29
toc: true
draft: false
description: "Découvrez les avantages et les inconvénients des tests de logiciels manuels et automatisés afin de prendre une décision éclairée pour votre organisation."
tags: ["tests logiciels", "tests manuels", "tests automatisés", "stratégies de test", "développement logiciel", "assurance qualité", "cas de test", "couverture des tests", "tests exploratoires", "expérience utilisateur", "efficacité", "réutilisabilité", "adaptabilité", "erreur humaine", "faux positifs", "faux négatifs", "automatisation des tests", "tests hybrides", "optimisation des ressources", "pratiques de test logiciel", "choisir une stratégie de test", "avantages des tests manuels", "inconvénients des tests automatisés", "combiner tests manuels et automatisés", "optimiser le processus de test"]
cover: "/img/cover/A_colorful_illustration_of_a_human_tester_and_a_robot_tester.webp"
coverAlt: "Illustration colorée d'un testeur humain et d'un testeur robot travaillant ensemble pour tester des applications logicielles."
coverCaption: ""
---

**Stratégies de test logiciel : manuel ou automatisé**

Les tests de logiciels sont un aspect crucial du cycle de vie du développement logiciel (SDLC). Les tests vérifient le comportement attendu du logiciel, aident à évaluer sa qualité au regard des exigences et révèlent des défauts. En matière de tests, il existe deux stratégies principales : **les tests manuels** et **les tests automatisés**. Chaque stratégie a ses avantages et ses inconvénients, et leur compréhension peut aider les organisations à prendre des décisions éclairées sur leur approche des tests.


### Choisir une stratégie

| Besoin | À privilégier | Compromis |
| --- | --- | --- |
| Explorer un nouveau comportement ou la facilité d’utilisation | **Tests manuels** | Moins faciles à répéter et davantage tributaires de la couverture assurée par la personne qui teste |
| Répéter des contrôles stables à chaque compilation | **Tests automatisés** | Demandent de la maintenance et couvrent moins bien l’ergonomie subjective |
| Réduire le risque de mise en production | **Les deux** | Exigent des responsabilités claires, des données de test et le tri des échecs |

Commencez par un petit ensemble répétable de tests de régression. Confiez les vérifications exploratoires et d’ergonomie à une personne. Examinez les échecs des tests automatisés avant de considérer une compilation comme prête.

{{< youtube id="SEzPFlnI7mY" >}}

## Test manuel

{{< youtube id="AjkYTJklAa8" >}}

**Les tests manuels** consistent à tester des applications logicielles sans outils ni scripts automatisés. Il s'agit d'un testeur humain qui exécute les cas de test et valide les résultats attendus par rapport aux résultats réels. Le test manuel est un processus qui demande beaucoup de travail et de temps, mais il offre certains avantages.

### Avantages des tests manuels

1. **Flexibilité et adaptabilité** : Les tests manuels permettent aux testeurs de s'adapter rapidement à l'évolution des exigences et de prendre des décisions immédiates basées sur leur expertise et leur intuition.

2. **Test exploratoire** : Les tests manuels permettent aux testeurs d'explorer l'application logicielle en temps réel, de découvrir des bogues inattendus et des problèmes d'utilisation qui pourraient échapper aux tests automatisés.

3. **Validation de l'expérience utilisateur** : Les tests manuels permettent aux testeurs d'évaluer le logiciel du point de vue de l'utilisateur, ce qui fournit des informations précieuses sur l'expérience de l'utilisateur et permet d'identifier les améliorations à apporter à la convivialité.

### Inconvénients des tests manuels

1. **Exigeant en temps et en ressources** : Les tests manuels peuvent prendre beaucoup de temps, en particulier lorsque les cas de test doivent être répétés pour chaque version ou construction de logiciel. Ils nécessitent un investissement important en ressources humaines et peuvent s'avérer coûteux à long terme.

2. **Erreur humaine** : Les tests manuels sont sujets à des erreurs humaines, telles que l'oubli de certains cas de test, une mauvaise interprétation des exigences ou des erreurs lors de l'exécution des tests. Ces erreurs peuvent conduire à des défauts manqués ou à des faux positifs/négatifs.

3. **Couverture limitée des tests** : En raison de contraintes de temps et de limites humaines, les tests manuels peuvent ne pas atteindre le même niveau de couverture de test que les tests automatisés. Il peut être difficile d'exécuter de manière cohérente des cas de test répétitifs ou complexes.

## Tests automatisés

{{< youtube id="Nd31XiSGJLw" >}}

**Les tests automatisés** impliquent l'utilisation d'outils et de scripts spécialisés pour exécuter les cas de test, valider les résultats et les comparer aux résultats escomptés. Il utilise des logiciels pour contrôler l'exécution des tests, enregistrer les données de test et générer des rapports de test. Les tests automatisés présentent plusieurs avantages par rapport aux tests manuels.

### Avantages des tests automatisés

1. **Efficacité et rapidité** : Les tests automatisés peuvent exécuter un grand nombre de cas de test rapidement et de manière cohérente, réduisant ainsi la durée totale des tests. Ils peuvent être exécutés pendant la nuit ou en dehors des heures de travail, ce qui permet d'accélérer les cycles de retour d'information.

2. **Réutilisabilité** : Les scripts de test automatisés peuvent être réutilisés dans différentes versions de logiciels, ce qui permet d'économiser du temps et des efforts. Une fois créés, ils peuvent être facilement exécutés chaque fois que nécessaire, garantissant ainsi des tests cohérents et fiables.

3. **Amélioration de la couverture des tests** : Les tests automatisés peuvent couvrir un plus grand nombre de scénarios de test, y compris des scénarios complexes et répétitifs, ce qui peut être difficile à réaliser manuellement. Ils permettent de réaliser des tests complets et réduisent le risque de manquer des défauts critiques.

### Inconvénients des tests automatisés

1. **Investissement initial élevé** : Les tests automatisés nécessitent un investissement initial dans les outils, l'infrastructure et les ressources qualifiées. La mise en place et la maintenance des cadres d'automatisation peuvent être longues et coûteuses.

2. **Une adaptabilité limitée** : Les tests automatisés sont généralement conçus pour valider des fonctionnalités et des scénarios spécifiques. Les adapter à des changements fréquents ou à de nouvelles fonctionnalités peut s'avérer difficile et nécessiter des modifications importantes.

3. **Faux positifs/négatifs** : Les tests automatisés sont sujets à des faux positifs (ils signalent des défauts qui ne sont pas des problèmes réels) ou à des faux négatifs (ils ne détectent pas de défauts réels). Les scripts de test doivent être régulièrement mis à jour et entretenus pour éviter de telles imprécisions.

## Vérifier la règle de livraison

**Scénario d’exercice.** Une caisse de démonstration facture 5 dollars de livraison sous un sous-total de 50 dollars. La livraison devient gratuite à partir de 50 dollars. Utilisez Python 3 et un nouveau dossier local. L’exemple compte en cents entiers et reste indépendant de toute boutique ou plateforme de paiement.

1. **Enregistrez l’exemple** sous **`test_shipping.py`**.

   ```python
   import unittest


   def shipping_cents(subtotal_cents):
       return 0 if subtotal_cents >= 5000 else 500


   class ShippingTest(unittest.TestCase):
       def test_free_shipping_boundary(self):
           for subtotal, expected in ((4999, 500), (5000, 0), (5001, 0)):
               with self.subTest(subtotal=subtotal):
                   self.assertEqual(shipping_cents(subtotal), expected)
   ```

2. **Lancez le test automatisé** depuis le dossier avec **`python3 -m unittest -v test_shipping`**. Un test portant sur trois sous-totaux doit réussir. Remplacez temporairement **`>=`** par **`>`** dans la fonction, puis relancez le test. Un échec est attendu à **`5000`** cents. Rétablissez **`>=`** et confirmez que le test réussit à nouveau. Si l’échec attendu ne se produit pas, vérifiez le module et le fichier modifié. La [documentation Python de `unittest`](https://docs.python.org/3/library/unittest.html) décrit le lancement et les assertions.

3. **Gardez une vérification manuelle de l’interface.** Si une boutique de test existe, ouvrez son aperçu avec un sous-total de 49,99 dollars, puis passez à 50,00. Les frais de livraison et le total affiché devraient se mettre à jour ensemble avant le paiement. Si le test unitaire réussit mais que l’aperçu conserve l’ancien tarif, consignez les étapes de reproduction et vérifiez comment l’interface actualise les montants. Le résultat de l’interface est donné à titre d’exemple.

______

## Bilan

Les **tests manuels** et les **tests automatisés** ont chacun leurs avantages et leurs limites. Le choix entre les deux dépend de divers facteurs tels que les exigences du projet, le budget, les délais et le type de logiciel testé.

Les tests manuels sont bien adaptés aux tests exploratoires, à la validation de l'expérience utilisateur et aux scénarios qui nécessitent de l'adaptabilité et de l'intuition humaine. Ils fournissent des informations précieuses sur l'application logicielle, mais peuvent prendre beaucoup de temps et nécessiter de nombreuses ressources.

En revanche, les tests automatisés se distinguent par leur efficacité, leur réutilisation et l'amélioration de la couverture des tests. Il est idéal pour les scénarios de test répétitifs et complexes, permettant des cycles de retour d'information plus rapides et réduisant le risque de manquer des défauts critiques. Cependant, ils nécessitent un investissement initial et peuvent manquer d'adaptabilité face à des changements fréquents.

Les entreprises devraient envisager une approche hybride qui combine les tests manuels et automatisés afin de tirer parti des avantages de chaque stratégie. Cela permet de mettre en place un processus de test complet qui répond aux normes de qualité tout en optimisant les ressources et l'efficacité.

En comprenant les forces et les faiblesses des deux stratégies, les organisations peuvent prendre des décisions éclairées et mettre en place des pratiques de test de logiciels efficaces qui correspondent à leurs besoins spécifiques.
