---
title: "Tailscale ou Headscale ?"
date: 2026-05-24
lastmod: 2026-12-31
toc: true
draft: false
description: "Comparez Tailscale et Headscale selon leur mode d’hébergement, leur gestion des identités, leurs fonctionnalités, leurs coûts, leur exploitation et leur assistance pour choisir un VPN maillé WireGuard adapté à vos besoins."
genre: ["VPN", "Sécurité réseau", "Auto-hébergement", "WireGuard", "Confiance zéro", "Réseaux maillés", "Logiciel libre", "Infrastructure cloud", "Accès à distance", "Gestion réseau"]
tags: ["Tailscale ou Headscale", "Headscale ou Tailscale", "VPN auto-hébergé", "VPN WireGuard", "VPN maillé", "réseau à confiance zéro", "alternative à Tailscale", "configuration de Headscale", "comparatif de VPN", "VPN à code source ouvert", "tarifs de Tailscale", "fonctionnalités de Headscale", "maillage WireGuard", "réseau privé", "performances des VPN", "fonctionnalités de Tailscale", "installation de Headscale", "réseaux maillés", "accès à distance sécurisé", "sécurité des VPN", "coordination réseau", "tailnet", "déploiement de VPN", "VPN d’entreprise", "VPN pour laboratoire domestique", "réseaux auto-hébergés", "coût de Tailscale", "Headscale avec Docker", "gestion de VPN", "serveur de coordination WireGuard"]
cover: "/img/cover/tailscale-vs-headscale-comparison-guide.webp"
coverAlt: "Illustration d’un réseau maillé où des lignes lumineuses relient des appareils sur un fond sombre. Les appareils sont représentés par des icônes stylisées aux couleurs vives, qui symbolisent des connexions sécurisées."
coverCaption: ""
---

## Introduction

**Tailscale** gère le service de coordination de votre VPN maillé [WireGuard](https://www.wireguard.com/). **Headscale** vous permet d’héberger un serveur de coordination compatible tout en utilisant les clients Tailscale sur vos appareils. Choisissez entre un service géré et la prise en charge du serveur, de ses données et de sa restauration.

Les deux solutions prennent en charge les connexions directes entre appareils. Si les appareils ont besoin d’un relais, le trajet dépend de la configuration des relais et des serveurs accessibles aux deux appareils.

______

## Comprendre les VPN maillés et WireGuard

Pour comparer les deux solutions, il faut d’abord comprendre la technologie sur laquelle elles reposent.

### Qu’est-ce que WireGuard ?

**WireGuard** est un protocole VPN moderne et performant qui offre les avantages suivants.
- **Performances exceptionnelles** avec une vitesse jusqu’à 10 fois supérieure à celle d’OpenVPN
- **Surface d’attaque réduite** avec seulement ~4 000 lignes de code (contre plus de 100 000 pour OpenVPN)
- **Cryptographie moderne** avec Curve25519, ChaCha20 et Poly1305
- **Intégration au noyau Linux** depuis Linux 5.6 (2020)

### Qu’est-ce qu’un VPN maillé ?

Un **VPN maillé** établit des connexions pair à pair entre les appareils sans faire transiter tout le trafic par un serveur central.
- **Connexions directes** entre appareils lorsque c’est possible
- **Traversée du NAT** et des pare-feu de façon automatique
- **Latence réduite** grâce à l’absence de sauts inutiles par des serveurs centraux
- **Meilleures performances** grâce à l’utilisation de toute la bande passante entre pairs

### Le rôle des serveurs de coordination

WireGuard est un protocole. Pour créer un VPN maillé, vous avez besoin d’un **serveur de coordination** (ou plan de contrôle) qui assure les fonctions suivantes.
- Gère l’authentification et l’autorisation des appareils
- Distribue les clés publiques des pairs
- Facilite la traversée du NAT et la découverte des pairs
- Gère les politiques de contrôle d’accès
- Assure la résolution DNS au sein du réseau

**Tailscale** et **Headscale** sont deux serveurs de coordination qui remplissent ces fonctions.

______

## Vue d’ensemble de Tailscale et Headscale

| Critère | Tailscale | Headscale |
| --- | --- | --- |
| **Plan de contrôle** | Tailscale héberge et maintient le service | Vous hébergez et maintenez le serveur |
| **Licence** | Service hébergé avec des composants clients open source | Serveur sous licence BSD à trois clauses |
| **Logiciel client** | Clients Tailscale | Clients Tailscale compatibles |
| **Périmètre du réseau** | Tailnet géré dans la console d’administration | Un tailnet par serveur Headscale |
| **Coûts** | Abonnement et frais d’utilisation selon la formule | Hébergement, bande passante et temps de travail |

______

{{< section-alias "feuille-de-route-et-développements-à-venir" "feuille-de-route-de-tailscale-2026" "état-de-headscale-2026" >}}

## Comparaison détaillée des fonctionnalités

Ce tableau compare le service hébergé de Tailscale à **Headscale v0.29.9**. Vérifiez les limites de votre formule Tailscale et de votre plateforme cliente. Pour un déploiement Headscale, consultez la documentation de votre version du serveur et testez les clients et les règles que vous comptez utiliser. [Fonctionnalités de Tailscale](https://tailscale.com/docs/features) · [Fonctionnalités de Headscale v0.29.9](https://github.com/juanfont/headscale/blob/v0.29.9/docs/about/features.md)

### Fonctionnalités réseau essentielles

| Fonctionnalité | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Réseau maillé WireGuard et traversée du NAT** | Pris en charge | Pris en charge par les clients Tailscale |
| **Routeurs de sous-réseau et nœuds de sortie** | Pris en charge | Pris en charge |
| **Basculement des routes** | Routeurs redondants annonçant le même préfixe | Basculement entre routes de même préfixe. Prévoyez séparément la restauration du serveur de coordination |
| **MagicDNS et DNS scindé** | Pris en charge | Pris en charge, avec des enregistrements DNS supplémentaires en option |
| **IPv4 et IPv6** | Pris en charge | Pris en charge |

Consultez la [documentation Headscale sur le basculement des routes](https://headscale.net/stable/ref/routes/#high-availability).

### Contrôle d’accès et sécurité

| Fonctionnalité | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **ACL, Grants et étiquettes** | Pris en charge | Pris en charge avec des limites dans la syntaxe des règles |
| **Fournisseur d’identité** | Authentification gérée avec les fournisseurs compatibles | Inscription via OIDC. Les informations de groupe OIDC ne renseignent pas les groupes d’ACL |
| **Règles de conformité des appareils** | Les attributs disponibles varient selon la formule | Non pris en charge |
| **Tailnet Lock** | Pris en charge | Non pris en charge |

Consultez les [limites des règles Headscale](https://headscale.net/stable/ref/policy/), la [configuration OIDC de Headscale](https://headscale.net/stable/ref/oidc/) et la [documentation Tailscale sur Tailnet Lock](https://tailscale.com/docs/features/tailnet-lock).

### Gestion et administration

| Fonctionnalité | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Administration** | Console d’administration hébergée et API REST | Interface serveur en ligne de commande et API REST et gRPC. Les interfaces web communautaires sont des projets distincts |
| **Clients mobiles** | Tailscale pour Android et iOS | Mêmes applications configurées pour un serveur de coordination personnalisé |
| **Journaux des flux réseau** | Disponibles selon la formule | Non pris en charge. Utilisez les journaux du serveur et des clients pour le diagnostic |

Consultez la [documentation de l’API Headscale](https://headscale.net/stable/ref/api/) et celle des [journaux des flux réseau de Tailscale](https://tailscale.com/docs/features/logging/network-flow-logs).

### Fonctionnalités avancées

| Fonctionnalité | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Tailscale SSH** | Pris en charge sur les clients compatibles | Pris en charge. Vérifiez la plateforme cliente et la politique SSH |
| **Taildrop et Taildrive** | Pris en charge | Pris en charge |
| **Serve et Funnel** | Partage privé avec Serve et public avec Funnel | Aucun des deux dans cette version |
| **DERP** | Carte des relais de Tailscale, avec des relais personnalisés en option | Carte des relais de Tailscale par défaut, avec un relais intégré ou des relais personnalisés en option |
| **Peer Relay** | Nécessite un appareil relais configuré et joignable | Pris en charge avec des clients compatibles et une politique de relais |

______

## Comparaison des tarifs (2026)

### Tarifs de Tailscale

Consultez la formule actuelle pour vérifier le nombre d’utilisateurs, les limites de ressources, les fonctionnalités et la facturation. La formule **Personal** est gratuite pour un usage personnel. Elle inclut jusqu’à six utilisateurs, un nombre illimité d’appareils utilisateur et un quota distinct pour les ressources étiquetées. Dimensionnez un déploiement payant selon la formule applicable. [Tarifs de Tailscale](https://tailscale.com/pricing)

### Coûts de Headscale

Headscale ne facture pas de licence logicielle. Prévoyez un budget pour **l’hébergement, la bande passante des relais, la supervision, les sauvegardes et le temps de travail**. Comptez aussi la restauration et toute infrastructure distincte de relais ou d’identité dans le coût total.

______

## Comparaison des performances

{{< section-alias "mesures-de-performances-en-conditions-réelles-2026" "tests-de-débit-pair-à-pair" "tests-de-latence" >}}

### Latence et débit

Les **connexions directes** transportent le trafic WireGuard de pair à pair sur UDP. Avec les mêmes appareils, les mêmes versions clientes et les mêmes conditions réseau, le seul changement de serveur de coordination ne permet pas de prévoir un écart de performances. Le processeur des appareils, la capacité du trajet et les conditions du réseau influent sur le résultat. Les trajets directs offrent généralement une latence plus faible et un débit plus élevé, car ils évitent le passage par un relais. [Types de connexions Tailscale](https://tailscale.com/docs/reference/connection-types)

Les **connexions relayées** transportent le même trafic chiffré de bout en bout via un autre appareil. Les clients Tailscale passent généralement par **DERP** au départ, puis tentent une connexion directe sur UDP. Si elle échoue, ils utilisent un **Peer Relay** configuré et joignable, s’il en existe un. Sinon, ils continuent à utiliser DERP. La distance, la bande passante disponible et la charge du relais influent sur la latence et le débit. Headscale utilise par défaut la carte DERP de Tailscale. Vous pouvez ajouter un relais intégré ou des relais personnalisés. Si vous retirez tous les autres relais, un seul serveur DERP intégré constitue un point de défaillance unique. [Configuration DERP de Headscale](https://headscale.net/stable/ref/derp/)

Pour comparer vos trajets, lancez `tailscale ping <peer>` et consultez `tailscale status` pendant le transfert. Une réponse DERP suivie d’une réponse directe indique un changement de trajet. Répétez le même transfert avec les mêmes appareils, les mêmes versions clientes et dans le même sens. Notez le temps aller-retour et le débit séparément pour chaque trajet confirmé. Si le trafic reste relayé, lancez `tailscale netcheck` sur les deux appareils. [Référence de la ligne de commande Tailscale](https://tailscale.com/docs/reference/tailscale-cli)

{{< section-alias "utilisation-des-ressources" >}}

### Capacité de mise à l’échelle

Headscale recommande **SQLite**. La prise en charge de PostgreSQL est en mode maintenance. Dimensionnez le déploiement à l’aide d’un pilote représentatif du nombre de nœuds, des changements de routes, du renouvellement des appareils et du trafic relayé. [Questions fréquentes sur Headscale](https://headscale.net/stable/about/faq/)

______

## Comparaison de la sécurité

### Sécurité de l’infrastructure

| Critère | Tailscale | Headscale |
| --- | --- | --- |
| **Sécurité du serveur de coordination** | Tailscale maintient le service hébergé | Vous sécurisez l’hôte, TLS, la configuration et l’accès administratif |
| **Trafic entre pairs** | WireGuard chiffre les données de bout en bout | Même chiffrement WireGuard côté client |
| **Autorisation des nœuds** | Tailnet Lock ajoute les signatures de nœuds de confiance quand la fonction est activée | Tailnet Lock n’est pas pris en charge |

### Confidentialité

Headscale vous laisse choisir où stocker la **base de données de coordination**. Tenez compte des métadonnées traitées par votre fournisseur d’identité, votre hébergeur et tout relais tiers employé. Par exemple, la carte DERP par défaut oriente encore les clients vers les relais Tailscale lorsqu’ils ont besoin de DERP. Les pairs chiffrent les données de bout en bout sur les trajets directs et relayés. [Configuration DERP de Headscale](https://headscale.net/stable/ref/derp/) · [Types de connexions Tailscale](https://tailscale.com/docs/reference/connection-types)

______

## Comparaison de la configuration et du déploiement

### Configuration de Tailscale

**Temps nécessaire** estimé à 5 à 10 minutes

1. **Créez un compte** sur [tailscale.com](https://tailscale.com/)
2. **Installez le client** sur chaque appareil (une commande ou le téléchargement d’une application)
3. **Authentifiez-vous** avec OAuth (Google, Microsoft, GitHub, etc.)
4. **Configurez les ACL** (facultatif, possible ultérieurement)
5. **C’est terminé !** Le réseau est immédiatement opérationnel

**Exemple d’installation (Linux)**

> **Examinez le programme d’installation avant de l’exécuter.** Téléchargez-le dans un fichier temporaire, inspectez-le et confirmez la distribution de la machine hôte ainsi que la provenance du paquet. Après l’installation, exécutez `tailscale version` et `tailscale status` pour vérifier le résultat. Si l’installation échoue, supprimez le paquet avec le gestionnaire de paquets de votre distribution et restaurez l’état précédent des paquets à partir de votre sauvegarde système.

```bash
curl -fsSL https://tailscale.com/install.sh -o /tmp/tailscale-install.sh
less /tmp/tailscale-install.sh
sh /tmp/tailscale-install.sh
sudo tailscale up
```

### Configuration de Headscale

**Temps nécessaire** estimé à 30 à 90 minutes (première installation)

1. **Préparez un serveur** (VPS avec une adresse IP publique, au moins 1 Go de RAM recommandé)
2. **Configurez le DNS** (enregistrement A qui pointe vers le serveur)
3. **Installez Headscale** (avec le gestionnaire de paquets ou Docker)
4. **Configurez Headscale** (config.yaml avec l’URL du serveur, la base de données, etc.)
5. **Configurez les certificats TLS** (Let's Encrypt recommandé)
6. **Démarrez le service Headscale**
7. **Créez les utilisateurs** en ligne de commande avec `headscale users create alice`
8. **Installez le client Tailscale** sur chaque appareil
9. **Configurez les clients** pour utiliser le serveur de coordination personnalisé
10. **Enregistrez les nœuds** par authentification web ou avec des clés de préauthentification
11. **Configurez les ACL** (fichier policy.json)

**Exemple d’installation de Headscale (Ubuntu)**
```bash
# Installer Headscale
curl -fsSL https://github.com/juanfont/headscale/releases/download/v0.29.9/headscale_0.29.9_linux_amd64.deb -o headscale.deb
sudo apt install ./headscale.deb

# Configurer Headscale
sudo nano /etc/headscale/config.yaml
# Définir server_url sur https://headscale.example.com

# Démarrer le service
sudo systemctl enable --now headscale

# Créer un utilisateur
headscale users create myuser

# Sur la machine cliente
sudo tailscale up --login-server=https://headscale.example.com
```

Pour une inscription sans OIDC, ouvrez l’URL d’inscription affichée par le client et approuvez l’appareil sur le serveur. [Authentification web dans Headscale](https://headscale.net/stable/ref/registration/#web-authentication)

**Solution la plus simple à configurer.** La configuration initiale de **Tailscale** est nettement plus simple.

______

## Complexité de l’exploitation

### Gestion au quotidien

| Tâche | Tailscale | Headscale |
| --- | --- | --- |
| **Mises à jour** | Tailscale met à jour le plan de contrôle hébergé. Vous gérez les mises à jour des clients et des appareils | Vous mettez à jour Headscale, son hôte et vos clients |
| **Sauvegardes** | Tailscale gère les sauvegardes de sa plateforme. Vous conservez des copies de la politique du tailnet et des paramètres de déploiement | Vous sauvegardez la base de données, la configuration, les politiques et les clés du serveur |
| **Restauration** | Tailscale restaure son service. Vous rétablissez l’accès au fournisseur d’identité, restaurez vos appareils et vérifiez les routes et les politiques | Vous restaurez l’état de coordination et les relais auto-hébergés, puis vérifiez les clients, les routes et les politiques |

### Charge de maintenance

**Tailscale.** Conservez une copie de la politique du tailnet et un plan de restauration pour votre fournisseur d’identité, vos appareils, vos routeurs de sous-réseau et vos nœuds de sortie. En cas de panne du service de coordination, les appareils en marche dont l’état est en cache et dont les clés sont valides peuvent encore joindre les pairs connus. Les nouvelles inscriptions et les modifications de politique dépendent du service de coordination. [Documentation sur la politique du tailnet](https://tailscale.com/docs/features/tailnet-policy-file) · [Fonctionnement lors d’une panne de coordination Tailscale](https://tailscale.com/docs/reference/coordination-server-down) · [Sécurité de la plateforme Tailscale](https://tailscale.com/security)

**Headscale.** Avant une mise à jour, arrêtez le service et sauvegardez la base de données et la configuration hors de l’hôte. Incluez les fichiers de politique et les clés du serveur stockés séparément, ainsi que tout secret TLS ou OIDC hors des répertoires standard. Suivez les versions mineures stables dans l’ordre indiqué, appliquez le dernier correctif de chacune et vérifiez les changements de configuration dans leurs notes de version. Testez la restauration d’un état cohérent de la base et de la configuration avant de compter sur cette sauvegarde. Après la restauration, vérifiez l’inscription, les règles d’accès, les routes, le DNS et une connexion relayée. [Guide Headscale de mise à jour et de sauvegarde](https://headscale.net/stable/setup/upgrade/)

Si vous exploitez votre propre serveur Headscale, simulez une panne avec le [guide de sauvegarde et de restauration de Headscale](/articles/headscale-backup-restore-drill/).

**Supervision.** Désignez une personne pour vérifier l'accessibilité du plan de contrôle, l'expiration des certificats TLS et les échecs de sauvegarde. Envoyez les alertes par un canal indépendant du serveur Headscale. Limitez l'accès au [point de terminaison des métriques de Headscale](https://headscale.net/stable/ref/debug/) au réseau privé.

______

## Recommandations par cas d’usage

### Dans quels cas choisir Tailscale ?

Choisissez **Tailscale** pour confier le plan de contrôle au fournisseur, utiliser des fonctions telles que Tailnet Lock ou Funnel, ou bénéficier d’un contrat de support commercial. Vérifiez votre formule et désignez une personne responsable des mises à jour clientes et de la restauration des appareils.

### Dans quels cas choisir Headscale ?

Choisissez **Headscale** si vous souhaitez héberger la base de données de coordination et si une personne se charge d’appliquer les correctifs au serveur, de maintenir l’accès aux relais et de tester la restauration. Testez chaque fonctionnalité et chaque plateforme cliente dont vous avez besoin avant la migration.

### Approche hybride avec les deux solutions

Certaines organisations utilisent **les deux solutions**.

1. **Tailscale pour la production** - Infrastructure critique avec SLA et assistance
2. **Headscale pour le développement et les tests** - Environnements de développement économiques
3. **Tailscale pour les utilisateurs sans profil technique** - Prise en main facile pour le personnel
4. **Headscale pour les équipes techniques** - Ingénieurs à l’aise avec l’auto-hébergement

______

## Scénarios de migration

### Migrer de Tailscale vers Headscale

**Motivations** possibles pour la migration : réduction des coûts, souveraineté des données, maîtrise accrue

**Étapes**
1. Déployez le serveur Headscale et validez son fonctionnement
2. Testez Headscale avec un sous-ensemble d’appareils non critiques
3. Exportez les ACL de Tailscale et adaptez-les à Headscale
4. Migrez progressivement les appareils vers le serveur de coordination Headscale
5. Mettez à jour les configurations DNS et les routes de sous-réseaux
6. Résiliez l’abonnement Tailscale

**Difficultés**
- Aucun outil de migration automatisée
- Tous les appareils doivent s’authentifier à nouveau
- La syntaxe des ACL est compatible et doit être testée

**Temps à prévoir** entre 5 et 20 heures selon la complexité

### Migrer de Headscale vers Tailscale

**Motivations** possibles pour la migration : réduction de la charge d’exploitation, fonctionnalités d’entreprise, meilleure assistance

**Étapes**
1. Créez un compte Tailscale et configurez les ACL
2. Installez les clients Tailscale (ils peuvent remplacer les clients existants sur les mêmes appareils)
3. Connectez chaque appareil au tailnet hébergé prévu. Sur les plateformes dotées d’une ligne de commande compatible, utilisez `tailscale login --login-server=https://controlplane.tailscale.com`
4. Vérifiez la connectivité et les contrôles d’accès
5. Mettez le serveur Headscale hors service

**Difficultés**
- Tous les appareils doivent s’authentifier à nouveau
- Certains utilisateurs auront peut-être besoin d’un compte Tailscale (e-mail ou SSO)
- Il faut gérer le changement et communiquer avec les utilisateurs

**Temps à prévoir** entre 2 et 8 heures selon la taille du déploiement

______

## Communauté et écosystème

### Écosystème de Tailscale

| Ressource | Disponibilité |
|----------|--------------|
| **Documentation officielle** | ✅ Complète et bien tenue à jour |
| **Forum communautaire** | ✅ Forum actif avec la participation de l’équipe Tailscale |
| **Serveur Discord** | ✅ Très actif, avec une équipe réactive |
| **Tickets GitHub** | ❌ Code source fermé (retours via le forum) |
| **Stack Overflow** | ✅ Étiquette active avec plus de 2 000 questions |
| **Tutoriels YouTube** | ✅ Contenus officiels et communautaires |
| **Intégrations** | ✅ Docker, Kubernetes, Terraform, Synology, QNAP, etc. |

### Écosystème de Headscale

| Ressource | Disponibilité |
|----------|--------------|
| **Documentation officielle** | ✅ De bonne qualité, tenue à jour par la communauté |
| **Forum communautaire** | ⚠️ GitHub Discussions sert de forum |
| **Serveur Discord** | ✅ Serveur communautaire actif |
| **Tickets GitHub** | ✅ Open source, suivi des tickets actif (plus de 38 900 étoiles) |
| **Stack Overflow** | ⚠️ Communauté plus petite (~100 questions) |
| **Tutoriels YouTube** | ⚠️ Contenus créés par la communauté |
| **Interfaces web** | ⚠️ Plusieurs options communautaires (Headscale-UI, Headplane, ouroboros) |
| **Opérateur Kubernetes** | ⚠️ Opérateur maintenu par la communauté |

**Taille des communautés (2026)**
- **Tailscale** compte plus de 100 000 membres actifs et bénéficie du soutien d’une entreprise bien financée
- **Headscale** est un projet open source qui compte plus de 10 000 membres actifs

______

## Exemples de configuration avancée

### Headscale avec Docker Compose

```yaml
version: '3'
services:
  headscale:
    image: headscale/headscale:0.29.9
    container_name: headscale
    restart: unless-stopped
    ports:
      - "127.0.0.1:8080:8080"  # API/web
      - "443:443"              # HTTPS
      - "3478:3478/udp"        # STUN
    volumes:
      - ./config:/etc/headscale
      - ./data:/var/lib/headscale
    command: serve
    environment:
      - TZ=UTC
```

### Exemple d’ACL pour Headscale

```json
{
  "groups": {
    "group:admin": ["alice@", "bob@"],
    "group:developers": ["charlie@", "diana@"]
  },
  "hosts": {
    "production-db": "100.64.0.10/32",
    "staging-db": "100.64.0.20/32"
  },
  "acls": [
    {
      "action": "accept",
      "src": ["group:admin"],
      "dst": ["*:*"]
    },
    {
      "action": "accept",
      "src": ["group:developers"],
      "dst": ["staging-db:5432", "autogroup:self:*"]
    }
  ]
}
```

### Configuration du client Tailscale (avec Headscale)

```bash
# Linux
sudo tailscale up \
  --login-server=https://headscale.example.com \
  --accept-routes \
  --advertise-tags=tag:server

# Avec une clé de préauthentification
headscale preauthkeys create --user engineering --expiration 1h

sudo tailscale up \
  --login-server=https://headscale.example.com \
  --authkey=<YOUR_AUTH_KEY>
```

______

## Résolution des problèmes courants

### Problèmes avec Tailscale

| Problème | Solution |
|---------|----------|
| **Impossible de se connecter au serveur de coordination** | Vérifiez le pare-feu et la connexion Internet |
| **Échec de la connexion directe** | Vérifiez les deux appareils avec `tailscale netcheck`. Utilisez `tailscale status` pour identifier le trajet relayé utilisé |
| **Latence élevée** | Vérifiez que la connexion s’établit directement, sans passer par un relais |
| **Clé expirée** | Authentifiez-vous à nouveau ou désactivez l’expiration des clés dans la console d’administration |
| **Les ACL bloquent le trafic** | Examinez les règles ACL et testez la configuration |

### Problèmes avec Headscale

| Problème | Solution |
|---------|----------|
| **Les nœuds ne s’enregistrent pas** | Vérifiez que l’URL de Headscale est accessible et contrôlez le certificat TLS |
| **Échec de la résolution DNS** | Vérifiez la configuration de MagicDNS dans config.yaml |
| **Le relais DERP ne fonctionne pas** | Vérifiez que le port STUN (3478/udp) est ouvert et contrôlez la configuration DERP |
| **Nœuds hors ligne après le redémarrage** | Vérifiez que les clients se lancent au démarrage |
| **Les modifications des ACL ne s’appliquent pas** | Rechargez Headscale avec `systemctl reload headscale` |
| **Base de données corrompue** | Restaurez la base de données et la configuration correspondante à partir d’une sauvegarde vérifiée |

### Commandes de diagnostic

```bash
# Diagnostics de Tailscale
tailscale status
tailscale netcheck
tailscale ping <hostname>
tailscale debug derp

# Diagnostics de Headscale
headscale nodes list
headscale nodes list-routes
journalctl -u headscale -f  # Afficher les journaux
```

______

## Bonnes pratiques de sécurité

### Pour les deux solutions

1. **Activez l’expiration des clés** - Exigez une nouvelle authentification à intervalles réguliers
2. **Appliquez le principe du moindre privilège** - Accordez uniquement les accès nécessaires dans les ACL
3. **Étiquetez les nœuds d’infrastructure** - Distinguez les appareils des utilisateurs des serveurs
4. **Activez la MFA** - Exigez une authentification multifacteur à la connexion des utilisateurs
5. **Consultez les journaux** - Examinez les journaux d’audit et de diagnostic disponibles dans votre installation
6. **Maintenez les clients à jour** - Appliquez rapidement les correctifs de sécurité

### Sécurité propre à Headscale

1. **Durcissez le système d’exploitation du serveur** - Suivez les référentiels CIS et désactivez les services inutiles
2. **Utilisez Let's Encrypt** - Automatisez la gestion des certificats TLS
3. **Déployez fail2ban** - Bloquez les tentatives par force brute
4. **Effectuez des sauvegardes régulières** - Automatisez les sauvegardes de la base de données vers un emplacement distinct
5. **Installez rapidement les mises à jour** - Suivez les versions de Headscale pour repérer les correctifs de sécurité
6. **Segmentez le réseau** - Isolez le serveur Headscale sur un VLAN d’administration
7. **Activez le pare-feu** - Exposez uniquement les ports nécessaires (443, 3478/udp)

______

## Conclusion

Choisissez **Tailscale** pour une coordination gérée ou **Headscale** pour prendre en charge la coordination et sa restauration. Décidez selon les fonctionnalités requises et les trajets empruntés par vos appareils. Testez une connexion représentative depuis chaque réseau avant de changer de solution.

______

## Références et ressources

1. [Site officiel de Tailscale](https://tailscale.com/)
2. [Documentation de Tailscale](https://tailscale.com/kb/)
3. [Documentation officielle de Headscale](https://headscale.net/)
4. [Dépôt GitHub de Headscale](https://github.com/juanfont/headscale)
5. [Site officiel de WireGuard](https://www.wireguard.com/)
6. [Blog de Tailscale - Fonctionnement de Tailscale](https://tailscale.com/blog/how-tailscale-works/)
7. [Architecture à confiance zéro du NIST](https://csrc.nist.gov/publications/detail/sp/800-207/final)
8. [Livre blanc technique de WireGuard](https://www.wireguard.com/papers/wireguard.pdf)
