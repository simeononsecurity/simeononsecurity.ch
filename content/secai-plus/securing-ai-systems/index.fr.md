---
title: "CompTIA SecAI+ (CY0-001) : sécuriser les systèmes d'IA"
date: 2025-01-01
lastmod: 2026-12-08
toc: true
draft: false
description: "Maîtrisez la sécurisation des systèmes d'IA pour l'examen CompTIA SecAI+ CY0-001. Apprenez les cadres de modélisation des menaces liées à l'IA, les contrôles des modèles et des passerelles, les contrôles d'accès, la protection des données, la surveillance et l'audit, ainsi que les défenses contre les attaques adverses comme l'injection d'invites et l'empoisonnement de modèles."
genre: ["Cours CompTIA SecAI+", "Sécurisation des systèmes d'IA", "Apprentissage automatique adverse", "Sécurité des LLM", "Menaces liées à l'IA", "MITRE ATLAS", "OWASP", "Sécurité de l'IA", "CY0-001", "Cybersécurité"]
tags: ["CompTIA SecAI+", "CY0-001", "OWASP LLM Top 10", "OWASP ML Security Top 10", "MITRE ATLAS", "MIT AI Risk Repository", "injection d'invites", "évasion des protections", "empoisonnement de modèle", "empoisonnement des données", "attaque par porte dérobée", "attaque par cheval de Troie", "inversion de modèle", "vol de modèle", "inférence d'appartenance", "déformation du modèle", "attaque par apprentissage par transfert", "attaque sur l'intégrité des sorties", "gestion non sécurisée des sorties", "agence excessive", "dépendance excessive", "garde-fous du modèle", "pare-feu d'invites", "chaîne d'approvisionnement de l'IA", "moindre privilège"]
cover: "/img/cover/comptia-secai-plus-securing-ai-systems.webp"
coverAlt: "Une illustration d'un système d'IA sécurisé avec des couches de protection autour d'un modèle d'IA, comprenant des éléments visuels comme le chiffrement, le contrôle d'accès et les systèmes de surveillance, sur fond sombre."
coverCaption: "Défendez les systèmes d'IA contre les attaques adverses pour l'examen CY0-001"
---

[Cliquez ici pour revenir à la page du cours CompTIA SecAI+](/secai-plus-start/)

**Sécuriser les systèmes d'IA** représente **40 %** de l'examen **CompTIA SecAI+ (CY0-001)**, ce qui en fait de loin le domaine le plus pondéré. Ce domaine couvre la modélisation des menaces, le contrôle et la surveillance des systèmes d'IA, puis l'investigation des attaques et le choix des contrôles compensatoires. *Consacrez l'essentiel de votre temps d'étude ici. Maîtrisez les noms des menaces et le contrôle unique qui neutralise chacune d'elles.*

Les systèmes d'IA élargissent la surface d'attaque. Le modèle, les données d'entraînement, les invites, les sorties, les agents qui agissent sur ces sorties et la chaîne d'approvisionnement qui a livré le modèle sont tous des cibles. Vous défendez chaque couche avec des contrôles conçus pour l'IA, pas seulement avec les contrôles réseau que vous connaissez déjà. Ce domaine comporte six objectifs, et la plupart des questions d'examen sont des scénarios qui vous demandent de choisir le bon contrôle ou de nommer l'attaque que vous voyez.

## Ressources de modélisation des menaces liées à l'IA

Vous n'inventez pas le risque lié à l'IA à partir de zéro. Vous alignez vos défenses sur des cadres et des dépôts publiés afin de couvrir les menaces connues de façon systématique.

| Ressource | Ce qu'elle fournit |
|----------|------------------|
| **OWASP LLM Top 10** | Les risques de sécurité les plus critiques pour les applications LLM, comme l'injection d'invites et la gestion non sécurisée des sorties |
| **OWASP ML Security Top 10** | Les principaux risques pour les systèmes d'apprentissage automatique, comme l'empoisonnement des données et le vol de modèle |
| **MITRE ATLAS** | Tactiques et techniques réelles d'adversaires utilisées contre les systèmes d'IA |
| **MIT AI Risk Repository** | Un vaste catalogue consultable de risques et de préjudices documentés liés à l'IA |
| **Groupe de travail CVE AI** | Un effort pour normaliser la façon dont les vulnérabilités de l'IA sont cataloguées en CVE |
| **Cadres de modélisation des menaces** | Des méthodes structurées comme STRIDE appliquées aux flux de données et aux composants de l'IA |

*MITRE ATLAS reprend ATT&CK mais pour l'IA, donc l'état d'esprit tactiques et techniques que vous avez déjà se transpose directement. Pensez à ATLAS quand un scénario demande comment un véritable adversaire attaquerait un modèle.*

Quand vous modélisez les menaces d'un système d'IA, cartographiez les flux de données comme vous le feriez pour n'importe quelle application. Identifiez les frontières de confiance autour du modèle, des données d'entraînement, de l'interface d'invites, des consommateurs de sorties et des actions des agents, puis demandez ce qu'un attaquant pourrait faire à chaque frontière.

## Contrôles des modèles et des passerelles

Vous durcissez le modèle lui-même, puis vous placez devant lui une passerelle qui inspecte et limite chaque requête.

**Les contrôles de modèle** régissent le comportement propre du modèle :

- **L'évaluation du modèle** teste le modèle avec des références et des entrées adverses pour confirmer qu'il se comporte de façon sûre avant et après le déploiement.
- **Les garde-fous du modèle** maintiennent les entrées et les sorties dans des limites sûres en bloquant les sujets, formats ou actions non autorisés.
- **Les modèles d'invite** séparent les instructions et les données utilisateur pour plus de clarté. Ils n'empêchent pas un texte non fiable d'influencer un modèle. Appliquez les actions sensibles par des contrôles d'autorisation externes.

**Les contrôles de passerelle** se placent devant le modèle et filtrent le trafic :

| Contrôle | Ce qu'il limite |
|---------|----------------|
| **Pare-feu d'invites** | Inspecte et filtre les invites avant qu'elles atteignent le modèle |
| **Limite de débit** | Le nombre de requêtes qu'un client peut envoyer dans une fenêtre de temps |
| **Limite de jetons** | Le nombre de jetons autorisés par requête ou par réponse |
| **Quota d'entrée** | La taille et la quantité de données qu'un client peut soumettre |
| **Limite de modalité** | Les types d'entrées acceptés, comme le texte, l'image ou l'audio |
| **Contrôle d'accès au point de terminaison** | Les clients autorisés à atteindre le point de terminaison du service d'IA |

Après avoir déployé des garde-fous, vous devez prouver qu'ils fonctionnent. **Les tests et la validation des garde-fous** sondent délibérément le modèle avec des invites malveillantes et des cas limites pour confirmer que les garde-fous bloquent ce qu'ils doivent bloquer et laissent passer l'usage légitime.

*Un garde-fou que vous n'avez jamais testé est un garde-fou auquel vous ne pouvez pas faire confiance. Testez votre propre pare-feu d'invites en équipe rouge avant qu'un attaquant ne le fasse.*

## Contrôle d'accès pour l'IA

Vous limitez qui et quoi peut atteindre chaque partie du système. L'objectif liste quatre surfaces distinctes, et chacune exige sa propre politique.

- **L'accès au modèle** limite qui peut interroger, ajuster, exporter ou télécharger un modèle.
- **L'accès aux données** limite qui peut lire ou modifier les données d'entraînement et les données qu'un modèle récupère à l'exécution.
- **L'accès des agents** limite les actions qu'un agent autonome peut effectuer et les systèmes qu'il peut toucher.
- **L'accès réseau et API** authentifie et autorise chaque appel à l'interface de l'application d'IA et segmente le réseau autour d'elle.

*Appliquez le moindre privilège aux quatre surfaces. Un agent qui n'a besoin que de lire un calendrier ne devrait jamais détenir un accès en écriture aux systèmes de production.*

## Contrôles de sécurité des données

Vous protégez les données dans les trois états et vous réduisez la quantité de données sensibles que le modèle voit.

| État | Contrôle |
|-------|---------|
| **En transit** | Chiffrement pendant que les données traversent un réseau, comme TLS |
| **Au repos** | Chiffrement des données d'entraînement stockées, des plongements et des journaux |
| **En cours d'utilisation** | Chiffrement ou informatique confidentielle pendant que les données sont traitées en mémoire |

Vous réduisez aussi le risque des données elles-mêmes avant qu'elles atteignent le modèle :

- **L'anonymisation des données** vise à réduire les liens avec une personne. Supprimer les identifiants directs ne suffit pas à éliminer le risque de réidentification. Évaluez les identifiants indirects et le contexte de diffusion prévu. Voir [NIST IR 8053](https://csrc.nist.gov/Pubs/ir/8053/Final).
- **Les étiquettes de classification des données** marquent les données selon leur sensibilité pour que les contrôles s'appliquent automatiquement.
- **La rédaction des données** supprime définitivement le contenu sensible d'un enregistrement.
- **Le masquage des données** cache les valeurs sensibles par des caractères de remplacement tout en conservant le format.
- **La minimisation des données** collecte et conserve uniquement les données strictement nécessaires.

*La minimisation est le contrôle le moins coûteux. Les données sensibles que vous n'avez jamais collectées ne peuvent pas fuir, ne peuvent pas être déduites et ne peuvent pas être volées.*

## Surveillance et audit

Vous surveillez le système en continu, vous protégez les preuves qu'il produit et vous auditez sa qualité.

- **La surveillance des invites** inspecte à la fois la requête envoyée par un utilisateur et la réponse renvoyée par le modèle pour détecter les abus ou les violations de politique.
- **La surveillance des journaux** examine les journaux système et d'accès pour détecter les anomalies et les schémas d'attaque.
- **L'assainissement des journaux** retire les données sensibles comme les invites ou les secrets des journaux avant stockage.
- **La protection des journaux** sécurise les journaux contre l'altération et l'accès non autorisé pour qu'ils tiennent comme preuve.
- Un **niveau de confiance de la réponse** reflète la certitude du modèle sur une réponse, ce qui aide à repérer les sorties peu fiables qui peuvent être fausses.
- **La surveillance du débit** suit le volume de requêtes par client pour repérer les abus, l'extraction de données et les tentatives de déni de service.

La **surveillance des coûts de l'IA** suit les dépenses pour qu'une attaque ou un agent incontrôlé ne fasse pas discrètement grimper une facture énorme. Vous suivez quatre facteurs de coût :

| Facteur de coût | Ce que vous mesurez |
|-------------|------------------|
| **Invites** | Volume et taille des requêtes entrantes |
| **Stockage** | Coût de conservation des plongements, des vecteurs et des journaux |
| **Réponse** | Jetons générés vers les clients |
| **Traitement** | Puissance de calcul consommée pendant l'inférence |

Vous auditez aussi le modèle pour la qualité et la conformité :

- **Les hallucinations** sont des sorties assurées mais fausses que vous signalez et corrigez.
- **La précision** mesure la fréquence à laquelle les sorties sont correctes par rapport à la vérité terrain.
- **L'audit du biais et de l'équité** examine les sorties pour détecter un comportement injuste ou discriminatoire.
- **L'audit des accès** examine qui a interrogé le modèle et quelles données ces personnes ont atteintes.

*La surveillance des coûts est un contrôle de sécurité, pas seulement une affaire de finances. Un pic soudain de dépenses est souvent le premier signe visible d'une attaque par déni de service sur un modèle ou d'une clé API divulguée.*

## Attaques adverses

C'est le cœur du domaine. Vous devez reconnaître chaque attaque et la couche qu'elle cible. Regroupez-les selon ce que l'attaquant cherche à faire.

**Attaques contre le modèle et son entraînement :**

| Attaque | Ce que fait l'attaquant |
|--------|------------------------|
| **Empoisonnement des données** | Corrompt les données d'entraînement pour biaiser ou saboter le modèle |
| **Empoisonnement du modèle** | Altère les paramètres du modèle ou le processus d'entraînement pour corrompre le comportement |
| **Attaque par porte dérobée** | Cache un déclencheur qui pousse le modèle à produire un comportement choisi par l'attaquant |
| **Attaque par cheval de Troie** | Intègre un comportement malveillant dans un modèle d'apparence normale |
| **Attaque par apprentissage par transfert** | Altère ou exploite un modèle préentraîné pour que l'ajustement fin en aval hérite d'un comportement nuisible. Testez chaque modèle dérivé. |
| **Déformation du modèle** | Décale lentement le comportement d'un modèle dans le temps en lui fournissant des données de rétroaction biaisées |
| **Attaque par chaîne d'approvisionnement de l'IA** | Compromet des modèles, des jeux de données ou des bibliothèques tiers avant même que vous les utilisiez |

**Attaques par les invites et les entrées :**

| Attaque | Ce que fait l'attaquant |
|--------|------------------------|
| **Injection d'invites** | Conçoit une entrée qui écrase les instructions prévues du modèle |
| **Évasion des protections** | Contourne les garde-fous de sécurité pour obtenir une sortie interdite |
| **Manipulation des entrées** | Perturbe une entrée juste assez pour forcer une classification erronée |
| **Introduction de biais** | Oriente le modèle vers des sorties biaisées ou injustes |
| **Contournement des garde-fous de l'IA** | Trouve une formulation ou un encodage qui échappe aux filtres de sécurité |
| **Manipulation des intégrations applicatives** | Abuse des outils et plug-ins connectés au modèle pour agir sur d'autres systèmes |

**Attaques qui volent ou cassent le modèle :**

| Attaque | Ce que fait l'attaquant |
|--------|------------------------|
| **Inversion de modèle** | Reconstruit des données d'entraînement sensibles à partir des sorties du modèle |
| **Vol de modèle** | Extrait ou clone un modèle propriétaire par des requêtes répétées |
| **Inférence d'appartenance** | Détermine si un enregistrement précis figurait dans les données d'entraînement |
| **Attaque sur l'intégrité des sorties** | Altère la sortie du modèle en transit pour que les consommateurs agissent sur des résultats falsifiés |
| **Déni de service du modèle (DoS)** | Inonde le modèle de requêtes coûteuses pour épuiser la puissance de calcul et le budget |
| **Divulgation d'informations sensibles** | Amène le modèle à révéler des secrets, des données personnelles ou des invites système |

L'inversion de modèle cherche des informations sur les exemples d'entraînement ou leurs caractéristiques. L'inférence d'appartenance teste si un enregistrement figurait dans l'ensemble d'entraînement. Le chiffrement protège les données en transit et au repos, mais il n'empêche pas les inférences à partir de sorties autorisées du modèle. Limitez les requêtes, mesurez les fuites et envisagez des méthodes d'entraînement respectueuses de la vie privée comme la confidentialité différentielle.

## Risques au niveau applicatif

L'application et les agents autour du modèle ajoutent leurs propres risques, issus de l'OWASP LLM Top 10.

- **La gestion non sécurisée des sorties** fait confiance à la sortie du modèle sans validation, ce qui ouvre des attaques en aval comme le cross-site scripting ou l'injection de commandes.
- **Une conception de plug-in non sécurisée** expose les plug-ins d'un modèle avec une validation d'entrée faible ou des autorisations excessives.
- **Une agence excessive** accorde à un agent plus d'autonomie, d'autorisations ou d'accès aux outils que sa tâche ne l'exige.
- **La dépendance excessive** survient quand les gens font confiance à la sortie de l'IA sans vérification et agissent sur des hallucinations ou des erreurs.

*Traitez chaque sortie de modèle comme une entrée non fiable pour le système suivant. Cette seule habitude ferme une grande part des vulnérabilités des applications LLM, y compris la gestion non sécurisée des sorties et l'abus d'intégrations.*

## Contrôles compensatoires

Quand vous analysez les preuves d'une attaque, vous choisissez des contrôles compensatoires qui contrent directement ce que vous avez observé. Associez le contrôle à l'attaque.

| Contrôle | Attaques qu'il contre |
|---------|---------------------|
| **Pare-feu d'invites** | Injection d'invites, évasion des protections, contournement des garde-fous |
| **Garde-fous du modèle** | Évasion des protections, divulgation d'informations sensibles, sorties biaisées |
| **Modèles d'invite** | Améliorent la structure des entrées, mais n'appliquent pas de protection contre l'injection d'invites |
| **Contrôles d'accès** | Vol de modèle, accès non autorisé aux données, abus d'agent |
| **Moindre privilège** | Agence excessive, manipulation des intégrations applicatives |
| **Contrôles d'intégrité des données** | Empoisonnement des données, déformation du modèle, altération de la chaîne d'approvisionnement |
| **Chiffrement** | Écoute ou altération en transit et exposition des données stockées. Il n'empêche pas l'inférence à partir de sorties autorisées. |
| **Limitation de débit** | Déni de service du modèle, vol de modèle, inférence d'appartenance |

*Les scénarios d'examen vous donnent des symptômes et demandent la correction. Lisez les preuves, nommez l'attaque, puis choisissez dans ce tableau le contrôle qui la neutralise. La meilleure réponse unique est celle qui vise la technique précise décrite.*

## Étapes suivantes

Avec les systèmes d'IA défendus, poursuivez avec [Sécurité assistée par l'IA](/secai-plus/ai-assisted-security/) pour transformer l'IA en outil défensif, puis [Gouvernance, risque et conformité de l'IA](/secai-plus/ai-governance-risk-compliance/) pour la gérer de façon responsable. Révisez les fondements dans [Concepts de base de l'IA](/secai-plus/basic-ai-concepts/) et revenez au [cours CompTIA SecAI+](/secai-plus-start/).
