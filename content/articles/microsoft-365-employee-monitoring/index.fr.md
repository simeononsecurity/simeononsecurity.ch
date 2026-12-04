---
title: "Ce que votre employeur voit dans Microsoft 365 : Teams, fichiers et Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Découvrez qui voit les présences Teams, les fichiers professionnels, les conversations supprimées et les prompts Copilot dans Microsoft 365, et ce qui change sur un appareil géré."
genre: ["Confidentialité", "Cybersécurité"]
tags: ["Microsoft 365", "surveillance des salariés", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "Illustration éditoriale d'un ordinateur portable avec des panneaux distincts pour l'activité, les réunions et les documents"
coverCaption: ""
---

Votre employeur dispose de plusieurs moyens de consulter **l'activité et le contenu de votre compte professionnel Microsoft 365**. L'organisateur d'une réunion Teams peut voir quand vous l'avez rejointe. Une personne chargée des rapports peut consulter le nombre de vos messages. Un enquêteur conformité disposant des autorisations nécessaires peut récupérer des messages conservés selon une politique de rétention. Chaque vue répond à un objectif différent et dépend de **la personne qui y accède, des paramètres appliqués et des données encore disponibles**. [Rapports d'utilisation Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Politique de présence aux réunions Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## Qui voit quoi dans Microsoft 365 ?

Commencez par **le rôle de la personne et la question à laquelle elle cherche une réponse**. Un responsable qui a organisé une réunion y accède grâce à son rôle d'organisateur. Pour consulter des rapports d'utilisation nominatifs ou rechercher du contenu conservé, il lui faut des autorisations distinctes.

| Fonction Microsoft 365 | Personnes qui y accèdent généralement | Informations affichées |
|---|---|---|
| **Adoption Score** (score d’adoption) | Rôles d'administrateur et de lecteur admissibles | Adoption à l'échelle de l'organisation et agrégats facultatifs par groupe |
| **Rapports d'utilisation** | Rôles de rapport attribués et rôles d'administrateur admissibles | Nombre d'activités et dates de dernière activité, noms masqués par défaut |
| **Présence Teams** | Organisateur et coorganisateurs admissibles | Présences et horaires si la politique l'autorise |
| **Viva Insights** | Responsables et dirigeants ayant activé la fonction | Tendances agrégées de collaboration, selon les seuils de confidentialité |
| **Purview Audit** | Utilisateurs habilités à consulter l'audit | Enregistrements des événements pris en charge |
| **Purview eDiscovery** | Enquêteurs habilités | Contenu consultable dans le périmètre de l'enquête |

*Pour un incident précis, demandez quelle fonction a produit l'enregistrement avant de conclure à partir d'un nombre, d'un horodatage ou d'un résultat de recherche.*

## Comment lire l'activité et les présences dans Teams

### Adoption Score et rapports d'utilisation nominatifs

**Adoption Score** résume la façon dont une organisation utilise Microsoft 365. Microsoft propose aussi des rapports facultatifs par groupe, par exemple par service ou région. Le **rapport Teams User Activity** est un rapport distinct qui indique, par utilisateur, le nombre de messages privés, de publications et réponses dans les canaux, d'appels et de réunions. [Présentation d'Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Contrôles de confidentialité d'Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Rapport Teams User Activity](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

Par défaut, Microsoft masque **les identifiants des utilisateurs, groupes et sites** dans les rapports d'utilisation. Un administrateur général peut modifier ce paramètre. Le rôle **Usage Summary Reports Reader** reçoit toujours des synthèses sans données nominatives. Microsoft indique que les rapports sont généralement disponibles sous 24 à 72 heures. [Rôles et paramètres de confidentialité des rapports d'utilisation](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

Soyez attentif à la **durée audio** indiquée dans le rapport Teams. Microsoft définit ce champ comme le temps passé dans des appels ou réunions pendant lesquels l'utilisateur a envoyé ou reçu de l'audio. Une entrée de 45 minutes ne dit pas combien de temps une personne a parlé. [Définitions des métriques Teams](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### Présence aux réunions et qualité des appels

Les **rapports de présence** concernent des réunions individuelles. Un administrateur Teams décide si les rapports sont désactivés, toujours activés ou laissés au choix de l'organisateur. Lorsqu'un rapport est disponible, l'organisateur et les coorganisateurs admissibles y ont accès. [Politique de présence aux réunions](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Accès des organisateurs et coorganisateurs](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

Deux paramètres distincts définissent **l'inclusion des participants** et **les détails les concernant**. L'option **Identify me in attendance reports** permet aux participants de choisir s'ils apparaissent lorsque leur politique leur laisse ce choix. Le paramètre de détail détermine si le rapport indique les heures d'arrivée et de départ ainsi que la durée, ou uniquement les personnes présentes. [Options de la politique de présence](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

En cas d'appel saccadé, les équipes de support utilisent **Call Quality Dashboard** pour étudier les tendances générales de qualité et **Call Analytics** pour diagnostiquer des appels ou réunions précis. L'accès dépend du rôle Teams. Ces outils aident à examiner une mauvaise connexion. Le rapport de présence indique qui a rejoint la réunion. [Configuration et rôles de Call Quality Dashboard](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**Exemple :** lors d'une réunion de projet fictive, un rapport indique qu'un participant est arrivé à 10 h 04 et reparti à 10 h 26. La ligne enregistre **22 minutes de connexion** pour la session affichée. Pour savoir qui a accepté le travail de suivi, consultez les notes de réunion ou le suivi des tâches. Le rapport de présence répond à une autre question.

### Ce que Viva Insights montre à un responsable

**Viva Insights** présente aux responsables et dirigeants concernés des tendances agrégées de collaboration, comme le temps passé en réunion. Microsoft distingue la **taille minimale de l'équipe**, qui contribue à déterminer l'admissibilité du responsable, de la **taille minimale du groupe**, qui masque les résultats des groupes sous le seuil dans certaines vues. Microsoft indique cinq comme minimum pour ces paramètres et autorise des seuils supérieurs. La configuration influe aussi sur l'accès des responsables. [Paramètres des responsables dans Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Protections de confidentialité de Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**Exemple :** si l'organisation fixe la taille minimale à huit et que seuls six membres d'un groupe ont utilisé Outlook et Teams pendant la semaine, Viva masque l'analyse organisationnelle dans les vues qui appliquent ce seuil. Une synthèse portant sur un groupe actif plus important peut nourrir une discussion sur les réunions récurrentes. Évaluez les contributions individuelles à partir des **résultats du travail et des échanges avec les salariés**.

## Que deviennent les fichiers et les messages supprimés ?

### Journaux d'audit et contenu consultable

**Microsoft Purview Audit** consigne les actions prises en charge. Par exemple, un enquêteur autorisé peut rechercher un téléchargement SharePoint et vérifier l'opération enregistrée, l'utilisateur, l'horodatage et l'élément. **eDiscovery** recherche des messages ou documents dans les emplacements pris en charge. L'accès dépend des autorisations attribuées et du périmètre du dossier. [Activités d'audit](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [Propriétés des enregistrements d'audit](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [Autorisations eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-permissions)

La durée par défaut d'**Audit (Standard)** est de 180 jours. Avec **Audit (Premium)**, les enregistrements d'audit des utilisateurs admissibles dans Exchange Online, SharePoint, OneDrive et Microsoft Entra sont conservés par défaut pendant un an. Pour les autres activités, la valeur par défaut est généralement de 180 jours. Les politiques personnalisées de rétention des audits prévalent lorsqu'elles s'appliquent. [Politiques de rétention des audits Purview](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

Ces durées concernent les **enregistrements d'événements**. Le document ou la conversation d'origine suit ses propres règles.

{{< figure src="purview-audit-retention-comparison.webp" alt="Histogramme comparant les 180 jours par défaut d'Audit Standard à l'année par défaut de Premium pour les charges de travail admissibles" caption="La charge de travail, la licence utilisateur et les politiques personnalisées déterminent la durée de conservation des audits" >}}

### Versions SharePoint et OneDrive d'un ancien salarié

L'**historique des versions** conserve les anciennes versions d'un fichier dans les limites de SharePoint et OneDrive. Il répond à la question : « Que contenait le fichier avant cette modification ? » Le **journal d'audit** aide à répondre à : « Quel compte a effectué une action prise en charge sur ce fichier ? » L'accès au fichier lui-même dépend des autorisations de partage et des procédures administratives. [Limites de l'historique des versions SharePoint et OneDrive](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

Lorsqu'un salarié part, la **délégation OneDrive** peut donner accès au responsable après la suppression du compte. Microsoft indique qu'en cas de configuration, la délégation automatique au responsable désigné est le comportement par défaut, avec la possibilité de choisir un second propriétaire. La rétention OneDrive par défaut après suppression du compte est de 30 jours et peut être configurée. [Rétention et suppression OneDrive](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### Conversations Teams supprimées

Supprimer un message enlève sa copie visible de Teams. Une **politique de rétention ou une conservation eDiscovery** peut préserver une copie de conformité que des enquêteurs autorisés pourront encore trouver. La durée dépend de la politique ou de la conservation appliquée. Un fichier partagé dans Teams suit son propre cycle de vie dans SharePoint ou OneDrive. [Rétention pour Teams](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [Rechercher du contenu Teams dans eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="Schéma montrant un message Teams supprimé qui disparaît de la conversation tandis qu'une conservation garde une copie de conformité consultable" >}}

## Qui voit les prompts Microsoft 365 Copilot ?

**Microsoft 365 Copilot** respecte les droits d'accès du compte connecté au contenu de l'organisation. Par exemple, si un projet de politique SharePoint est déjà partagé avec toute l'organisation, Copilot peut le présenter à une personne qui y a accès. Pour enquêter sur un résultat inattendu, vérifiez **qui a le droit d'ouvrir le fichier**. [Confidentialité des données et autorisations d'accès de Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

Les **enregistrements des interactions Copilot** suivent des règles distinctes. Les enregistrements d'audit décrivent l'activité et les ressources consultées. Microsoft indique que le texte des prompts et des réponses est stocké dans un dossier masqué de la boîte aux lettres Exchange de l'utilisateur. Les enquêteurs autorisés recherchent les contenus admissibles avec eDiscovery. Les **politiques de rétention** régissent la conservation et la suppression des interactions couvertes. [Architecture d'audit de Copilot](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [Données Copilot dans eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Politiques de rétention Copilot](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## Un ordinateur personnel change-t-il ce que voit votre employeur ?

Un appareil personnel génère tout de même de **l'activité sur le compte professionnel** lorsque vous vous connectez et utilisez Teams, OneDrive ou d'autres services de travail. Les journaux de connexion Microsoft Entra couvrent l'authentification, notamment l'utilisateur, l'application et le statut de connexion. [Journaux de connexion Microsoft Entra](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

L'**inscription à Intune** révèle au personnel autorisé des identifiants d'appareil comme le modèle et le numéro de série. Microsoft indique que l'historique de navigation personnel ne fait pas partie des informations visibles par l'inscription. Cette précision ne concerne que la visibilité liée à l'inscription. Pour en savoir plus sur les règles de travail sur appareil personnel, consultez le [guide des politiques BYOD](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/). [Visibilité de l'inscription Intune](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

Sur un terminal couvert par **Microsoft Defender for Endpoint**, les analystes habilités peuvent voir des événements de connexion réseau. La table documentée `DeviceNetworkEvents` contient un champ d'URL ou de domaine distant. Une connexion enregistrée peut provenir d'une application ou d'un processus en arrière-plan. Vérifiez le processus à l'origine de la connexion avant de l'interpréter comme l'activité de navigation d'une personne. [Champs des événements réseau Defender](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Accès à Defender Advanced Hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teams vous surveille | Voici ce qu'ils voient" enable="true" >}}

## Que demander à l'informatique ou aux ressources humaines ?

1. **Trouvez l'avis de confidentialité de votre entreprise.** Demandez quels services Microsoft 365 et outils d'appareil collectent des données, pourquoi l'organisation les utilise et qui voit les enregistrements nominatifs.
2. **Demandez des précisions sur l'action.** Pour une réunion Teams, vérifiez la politique de présence et l'accès de l'organisateur. Pour une conversation supprimée ou une interaction Copilot, demandez quelles règles de rétention et conservations s'appliquent.
3. **Vérifiez séparément l'inscription de l'appareil.** S'il est inscrit à Intune, ouvrez **Company Portal → Device Details** pour voir comment l'organisation le classe. Demandez aussi à l'informatique quels outils de sécurité ou profils professionnels s'appliquent.
4. **En tant que responsable, partez de la décision à prendre.** Utilisez la vue la moins détaillée adaptée au problème. Par exemple, vérifiez si les réunions récurrentes prennent plus de temps d'équipe que prévu avant de demander des données nominatives de présence.

Dans les lieux de travail du Royaume-Uni, l'**Information Commissioner’s Office** aborde la base légale, la transparence, la nécessité et la proportionnalité dans ses recommandations sur la surveillance des salariés. Microsoft fournit aussi des **recommandations d'analyse d'impact relative à la protection des données** pour les organisations qui évaluent le déploiement et l'utilisation d'Office 365. Commencez par les règles et avis applicables à votre entreprise. [Recommandations de l'ICO sur la surveillance des salariés](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Conseils Microsoft pour les responsables de traitement Office 365](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

**Demandez le nom du rapport ou de la politique** lorsqu'une personne affirme que Microsoft 365 suit une activité. La réponse indique quels rôles y accèdent, ce que l'enregistrement mesure et si l'organisation conserve encore le contenu sous-jacent.

## Références

- [Rapports Microsoft 365 et paramètres de confidentialité des identifiants](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Politique de présence et de participation Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Protections de confidentialité de Microsoft Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) et [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Données, confidentialité et sécurité de Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [Protection des données et surveillance des salariés, Information Commissioner’s Office du Royaume-Uni](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teams vous surveille | Voici ce qu'ils voient, The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
