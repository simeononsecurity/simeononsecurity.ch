---
title: "Guide SSH : accès distant sécurisé, clés et transfert de fichiers"
date: 2023-06-14
lastmod: 2026-11-29
toc: true
draft: false
description: "Découvrez le rôle de SSH, la création de clés, la vérification des clés d’hôte, le transfert de fichiers et la gestion des paramètres client et serveur."
tags: ["SSH", "Secure Shell", "accès distant", "administration à distance", "chiffrement", "authentification", "intégrité des données", "portabilité", "transfert de fichiers", "SCP", "SFTP", "clés SSH", "Ed25519", "configuration SSH", "hôtes connus", "protocole réseau", "exécution de commandes à distance", "OpenSSH", "authentification à deux facteurs", "cryptographie à clé publique", "adresse IP", "nom de domaine", "terminal", "invite de commandes", "sécurité", "administrateurs système", "développeurs", "méthodes d’authentification", "tunnel"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_securely_connecting.webp"
coverAlt: "Une illustration représente une personne qui se connecte de manière sécurisée à un serveur avec SSH."
coverCaption: ""
---

**Qu’est-ce que SSH et comment l’utiliser ?**

**SSH** (Secure Shell) est un protocole réseau qui permet l’ouverture de session distante chiffrée, l’exécution de commandes, la redirection de ports et le transfert de fichiers. Un client SSH se connecte à un serveur SSH sur un réseau non fiable. Le serveur prouve son identité au moyen d’une clé d’hôte. L’utilisateur s’authentifie ensuite avec un mot de passe, une clé publique ou une autre méthode configurée.

Le [manuel OpenBSD `ssh(1)`](https://man.openbsd.org/ssh) décrit le client comme un outil de communication chiffrée sécurisée entre des hôtes non fiables. Ce guide porte sur **OpenSSH**, l’implémentation présente sur de nombreux systèmes Linux, macOS, BSD et Windows.

{{< youtube id="Atbl7D_yPug" enable="true" >}}

**Niveau :** Débutant. **Durée :** 15 minutes.

## À retenir

- SSH vérifie la clé d’hôte du serveur avant l’authentification de l’utilisateur.
- Une clé Ed25519 protégée par une phrase secrète est le point de départ recommandé pour les nouveaux utilisateurs.
- Utilisez `ssh` pour les commandes distantes, `scp` pour copier des fichiers et `sftp` pour les transferts interactifs.
- Testez une nouvelle clé dans une session distincte avant de désactiver l’authentification par mot de passe.

## Avant de commencer

- Installez un client OpenSSH sur votre ordinateur local.
- Rassemblez le nom d’hôte ou l’adresse IP du serveur, le nom du compte, le port SSH et une méthode d’authentification approuvée.
- Obtenez l’empreinte de la clé d’hôte auprès d’une console de confiance, d’un registre d’administration ou d’une autre source indépendante.
- Gardez ouverte une connexion existante par mot de passe ou une session de console locale lors de l’installation d’une clé publique ou de la modification des paramètres du serveur.

Les commandes shell de ce guide utilisent la syntaxe POSIX sous Linux, macOS, BSD ou dans un environnement compatible. Les utilisateurs d’OpenSSH sous Windows doivent adapter les chemins de fichiers et les commandes de permissions pour PowerShell ou WSL. Exécutez les commandes client sur votre ordinateur local. Exécutez les commandes serveur, dont `sshd -t`, sur le serveur SSH avec accès à sa configuration et à ses clés d’hôte.

## SSH en bref

| Tâche | Outil | Résultat |
|------|------|----------|
| **Connexion distante** | `ssh` | Ouvrir un shell ou exécuter une commande sur un hôte distant |
| **Création de clé** | `ssh-keygen` | Créer une clé privée et la clé publique correspondante |
| **Copie de fichiers** | `scp` | Copier des fichiers via une connexion SSH |
| **Transfert interactif** | `sftp` | Parcourir et transférer des fichiers avec SFTP |
| **Paramètres client** | `~/.ssh/config` | Enregistrer les options de connexion par hôte |
| **Paramètres serveur** | `/etc/ssh/sshd_config` | Configurer le démon OpenSSH |

*Le canal chiffré protège le transport. Vérifiez aussi la destination, limitez les clés et examinez chaque commande distante.*

## Avantages de SSH

SSH distingue **l’authentification de l’hôte** de **l’authentification de l’utilisateur**. Le client vérifie la clé d’hôte du serveur, son identité cryptographique. Le serveur vérifie ensuite le mot de passe, la clé publique ou une autre méthode autorisée de l’utilisateur.

1. **Sécurité** : SSH chiffre la session entre le client et le serveur. Le chiffrement protège les identifiants, les commandes et les données renvoyées pendant leur transit sur un réseau non fiable.

2. **Authentification** : SSH prend en charge les mots de passe, les clés publiques, les méthodes keyboard-interactive et d’autres méthodes approuvées par le serveur. L’authentification par clé publique conserve la clé privée sur le client, qui prouve que l’utilisateur la possède lors de la connexion.

3. **Intégrité des données** : Le transport SSH protège les messages contre les modifications non détectées. Une session chiffrée valide exige toujours une vérification correcte de la clé d’hôte.

4. **Portabilité** : Des clients et serveurs OpenSSH existent sous Linux, macOS, BSD et Windows. Le même flux de travail de base avec `ssh`, `scp` et `sftp` fonctionne sur ces plateformes.

5. **Flexibilité** : SSH prend en charge les commandes distantes, le transfert de fichiers, la redirection de ports et d’autres fonctions de connexion. N’utilisez chaque fonction que pour un objectif approuvé et une destination vérifiée.

| Méthode d’authentification | Atout | Compromis opérationnel |
|---------------------------|-------|------------------------|
| **Mot de passe** | Facile à comprendre et à déployer | Exposé aux tentatives de devinette et à la réutilisation des identifiants |
| **Clé publique** | La clé privée reste sur le client | Nécessite un plan de gestion et de récupération des clés |
| **Clé publique avec phrase secrète** | Protège davantage si le fichier de clé privée est copié | Nécessite la phrase secrète ou un agent SSH |
| **Keyboard-interactive ou authentification multifacteur (MFA)** | Ajoute un défi contrôlé par le serveur | Exige la prise en charge du serveur et du client |

***Une clé utilisateur protégée par une phrase secrète est le choix par défaut pour l’administration interactive.***

## Utiliser SSH

### Générer des clés SSH

Avant d’utiliser l’authentification par clé publique, créez une paire de clés SSH. Elle comprend une **clé publique** pour le compte distant et une **clé privée** pour le client local. Placez la clé publique dans le fichier `~/.ssh/authorized_keys` du compte distant. Gardez la clé privée sur le client et protégez-la avec une phrase secrète.

1. Installez **OpenSSH** sur votre ordinateur local s’il est absent. Consultez la documentation officielle du système d’exploitation.

2. Ouvrez un terminal ou une invite de commandes et exécutez l’exemple RSA d’origine :

```shell

ssh-keygen -t rsa -b 4096

```

Pour une nouvelle clé utilisateur, utilisez **Ed25519** sur les systèmes qui prennent en charge une version actuelle d’OpenSSH :

```shell
ssh-keygen -t ed25519 -C "reader@example.com"
```

Le manuel OpenBSD actuel indique qu’Ed25519 est le type par défaut lorsque `ssh-keygen` ne reçoit pas l’option `-t`. La commande RSA d’origine reste utile sur les anciens systèmes ou lorsqu’une exigence de compatibilité s’applique. L’option `-b` définit la taille de la clé RSA. Ed25519 utilise une taille fixe.

3. Lorsque l’invite apparaît, saisissez un nom de fichier et une phrase secrète robuste. Appuyez sur Entrée pour accepter le nom par défaut uniquement si cette clé servira au compte prévu. Une phrase secrète vide ne protège pas une clé privée copiée au repos.

4. La paire de clés est créée. La clé publique se termine par `.pub`. La clé privée n’a pas d’extension et doit rester secrète.

Installez la clé publique à l’aide d’une connexion existante par mot de passe ou d’une session de console locale. Sur un système doté de `ssh-copy-id`, exécutez :

```shell
ssh-copy-id -i ~/.ssh/id_ed25519.pub username@remote_server_ip
```

Utilisez `~/.ssh/id_ed25519.pub` avec la commande Ed25519. La commande RSA conservée crée `~/.ssh/id_rsa.pub` : utilisez ce chemin pour installer une clé RSA. Si `ssh-copy-id` est indisponible, exécutez ceci sur le client via une connexion existante par mot de passe :

```shell
cat ~/.ssh/id_ed25519.pub | ssh username@remote_server_ip 'umask 077 && mkdir -p ~/.ssh && cat >> ~/.ssh/authorized_keys'
```

La commande crée un répertoire distant `.ssh` protégé et ajoute une ligne de clé publique. Vérifiez que le fichier distant `~/.ssh/authorized_keys` contient la clé prévue. Ce fichier répertorie les clés publiques autorisées à se connecter. Si la console locale est le seul moyen d’accès, ajoutez-y la même ligne de clé, puis réglez le mode de `~/.ssh` sur `700` et celui de `authorized_keys` sur `600`.

Si vous avez choisi l’exemple RSA, remplacez chaque chemin `id_ed25519` qui suit par `id_rsa`.

Ouvrez un nouveau terminal et testez la clé avant de modifier les paramètres d’authentification du serveur :

```shell
ssh -o PreferredAuthentications=publickey -o PasswordAuthentication=no -i ~/.ssh/id_ed25519 username@remote_server_ip
```

Vérifiez que la nouvelle session ouvre le compte prévu. Gardez la session existante à disposition pour le rétablissement en cas d’échec.

Vérifiez l’empreinte d’une clé publique avant son installation ou son audit :

```shell
ssh-keygen -l -f ~/.ssh/id_ed25519.pub
```

*Ne collez jamais une clé privée dans un ticket, un chat, l’historique du shell ou une commande distante. Remplacez-la après une divulgation présumée et retirez sa clé publique de tous les comptes autorisés.*

### Se connecter à un serveur distant

Suivez ces étapes pour vous connecter à un serveur distant avec SSH :

1. Obtenez l’**adresse IP** ou le nom de domaine du serveur distant.

2. Ouvrez un terminal ou une invite de commandes et lancez la connexion SSH avec :

```shell
ssh username@remote_server_ip
```

Remplacez `username` par votre nom d’utilisateur sur le serveur et `remote_server_ip` par son adresse IP réelle ou son nom de domaine.

3. Lors d’une première connexion, SSH affiche un avertissement concernant la clé d’hôte. Avant de l’accepter, comparez l’empreinte avec une console de confiance, un registre d’administration ou une autre source indépendante. Le client enregistre les clés d’hôte acceptées dans `~/.ssh/known_hosts`.

4. À l’invite, saisissez le mot de passe du compte ou la phrase secrète de la clé privée choisie. Sélectionnez une clé précise avec l’option `-i` :

```shell
ssh -i ~/.ssh/id_ed25519 username@remote_server_ip
```

5. Si l’authentification réussit, SSH ouvre le shell distant. Une clé d’hôte modifiée doit être examinée avant une nouvelle tentative de connexion. Ne contournez pas sa vérification pour faire disparaître un avertissement.

Pour consulter les empreintes déjà enregistrées des hôtes connus, exécutez :

```shell
ssh-keygen -l -f ~/.ssh/known_hosts
```

### Transférer des fichiers avec SSH

SSH prend aussi en charge le transfert sécurisé de fichiers. **SCP** copie des fichiers via une connexion SSH. **SFTP** fournit une session de transfert interactive.

1. Ouvrez un terminal ou une invite de commandes sur votre ordinateur local.

2. Utilisez cette commande pour copier un fichier local vers le serveur distant :

```shell

scp /path/to/local/file username@remote_server_ip:/path/to/remote/location

```

Remplacez `/path/to/local/file` par le chemin et le nom réels du fichier local. Remplacez aussi `username@remote_server_ip:/path/to/remote/location` par le nom d’utilisateur, le serveur et le chemin distant appropriés.

Si la configuration client ne sélectionne pas la clé prévue, indiquez une clé privée précise avec `-i` :

```shell
scp -i ~/.ssh/id_ed25519 /path/to/local/file username@remote_server_ip:/path/to/remote/location
```

3. Une première connexion affiche souvent un avertissement sur l’authenticité de l’hôte. Vérifiez l’empreinte du serveur avant de continuer.

4. Si l’invite apparaît, saisissez le mot de passe du compte ou la phrase secrète de la clé privée choisie. Le fichier sera transféré par la connexion SSH.

Pour une session interactive SSH File Transfer Protocol (SFTP), utilisez :

```shell
sftp username@remote_server_ip
```

Depuis OpenSSH 9.0, `scp` utilise SFTP par défaut. L’option `-O` sélectionne l’ancien protocole SCP pour la compatibilité avec un serveur ou un motif de nom de fichier qui l’exige. Préférez le mode par défaut, sauf si un besoin de compatibilité documenté impose `-O`.

### Configurer SSH

Les fichiers de configuration SSH personnalisent le comportement du client et du serveur. Le principal fichier serveur est généralement `/etc/ssh/sshd_config`. Le fichier client propre à l’utilisateur est `~/.ssh/config`.

Créez un alias client pour réutiliser les mêmes paramètres vérifiés lors des connexions répétées :

```sshconfig
Host lab-server
    HostName remote_server_ip
    User username
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

Connectez-vous avec l’alias :

```shell
ssh lab-server
```

`IdentityFile` sélectionne la clé. `IdentitiesOnly yes` limite les identités proposées aux clés configurées. Protégez le répertoire et le fichier de configuration du client :

```shell
chmod 700 ~/.ssh
chmod 600 ~/.ssh/config
```

Par défaut, le démon OpenSSH lit les clés publiques dans `~/.ssh/authorized_keys`. Sur le serveur, avant d’appliquer une modification, vérifiez la syntaxe du démon et la disponibilité des clés d’hôte avec :

```shell
sshd -t
```

Exécutez cette vérification côté serveur avec les permissions nécessaires pour lire la configuration et les clés d’hôte. Elle ne teste pas la clé autorisée d’un utilisateur et ne prouve pas que la connexion par clé publique fonctionne. Gardez une session existante ouverte lors du test d’une nouvelle clé. Ne définissez `PasswordAuthentication no` qu’après la réussite d’une connexion distincte par clé publique et la mise en place d’un moyen de récupération.

| Zone de configuration | Fichier ou option | Question de vérification |
|------------------------|-------------------|---------------------------|
| **Alias client** | `~/.ssh/config` | L’alias pointe-t-il vers l’hôte et l’utilisateur prévus ? |
| **Identité client** | `IdentityFile` | La clé appartient-elle au compte prévu ? |
| **Sélection d’identité** | `IdentitiesOnly` | Le client proposera-t-il uniquement la clé vérifiée ? |
| **Autorisation serveur** | `~/.ssh/authorized_keys` | Chaque clé a-t-elle un responsable et un plan de retrait ? |
| **Solution de repli par mot de passe** | `PasswordAuthentication` | Un moyen de récupération testé existe-t-il avant la modification ? |

## Dépanner SSH

Commencez par la configuration client évaluée et la sortie détaillée. Ces vérifications repèrent les alias, utilisateurs, clés et chemins de fichiers de clés d’hôte incorrects sans modifier les paramètres serveur :

```shell
ssh -G lab-server
ssh -vvv lab-server
```

Si l’authentification par clé échoue, vérifiez les éléments suivants dans l’ordre :

- **Identité de l’hôte** : Comparez l’empreinte affichée à une référence de confiance.
- **Paire de clés** : Comparez l’empreinte de la clé publique locale à celle installée pour le compte distant.
- **Permissions des fichiers** : Protégez `~/.ssh`, `config`, les clés privées et `authorized_keys` contre les autres utilisateurs.
- **Sélection client** : Vérifiez `IdentityFile` et `IdentitiesOnly` dans la configuration évaluée.
- **Syntaxe serveur** : Exécutez `sshd -t` avant de recharger une configuration serveur modifiée.
- **Récupération** : Gardez une session d’administration distincte ouverte jusqu’à la réussite d’une nouvelle connexion.

En cas d’échec de connexion, séparez le contrôle réseau du contrôle d’authentification :

- **Résolution de noms** : Testez le nom d’hôte avec les outils DNS du système d’exploitation. N’essayez l’adresse IP du serveur qu’après l’avoir confirmée auprès d’une source de confiance.
- **Port et pare-feu** : Utilisez le port SSH configuré. Vérifiez que le pare-feu serveur autorise le réseau client.
- **Connexion refusée** : Vérifiez que le démon SSH est actif et écoute sur l’adresse et le port attendus.
- **Délai dépassé** : Contrôlez le routage, les groupes de sécurité, les pare-feu de l’hôte et l’accès VPN avant de modifier les clés.
- **Journaux serveur** : Examinez les journaux du démon SSH pour trouver le nom d’utilisateur, la clé ou la règle rejetée.
- **Permissions de la clé distante** : Vérifiez que le compte possède `~/.ssh`, que `authorized_keys` a des permissions strictes et que le répertoire personnel parent permet à SSH de lire le chemin.

## Conclusion

SSH est un protocole sécurisé pour accéder à distance aux serveurs et aux ordinateurs et les administrer. Le chiffrement, la vérification des clés d’hôte, les méthodes d’authentification et les outils de transfert de fichiers servent les administrateurs, les développeurs et les autres utilisateurs autorisés.

Commencez avec une clé protégée par une phrase secrète, vérifiez l’empreinte du serveur, utilisez un alias client par hôte et gardez une session de récupération ouverte pendant les modifications du serveur. Vous disposerez ainsi d’un processus SSH reproductible sans confondre chiffrement et contrôle d’accès.

Pour continuer, consultez le [manuel de sécurisation du système](/articles/dos-and-donts-for-hardening-linux/) sur les contrôles de l’hôte. Pour une administration répétable, lisez [Ansible pour les débutants](/articles/ansible-for-beginners/) et son flux de connexion SSH.

______

## Étapes suivantes

- Remplacez les noms d’hôte, noms d’utilisateur et chemins d’exemple par des valeurs vérifiées pour votre environnement.
- Consignez les empreintes des clés d’hôte et leurs responsables dans vos registres d’administration.
- Testez une deuxième connexion administrative avant de modifier les paramètres de mot de passe ou de pare-feu.
- Intégrez l’examen de la configuration SSH à vos procédures de sécurisation système et d’automatisation.

## Références

- [SSH sur Wikipédia](https://en.wikipedia.org/wiki/Secure_Shell)
- [Documentation de SCP](https://man.openbsd.org/scp)
- [Documentation du fichier de configuration SSH](https://man.openbsd.org/sshd_config)
- [Manuel OpenSSH `ssh-keygen(1)`](https://man.openbsd.org/ssh-keygen)
- [Manuel OpenSSH `ssh(1)`](https://man.openbsd.org/ssh)
- [Manuel OpenSSH `ssh_config(5)`](https://man.openbsd.org/ssh_config)
- [Manuel OpenSSH `sshd(8)`](https://man.openbsd.org/sshd)
- [Notes de version OpenSSH](https://www.openssh.org/releasenotes.html)
