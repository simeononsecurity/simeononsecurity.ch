---
title: "Comment miner du NEB sous Linux avec un GPU NVIDIA et Suprnova"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Configurez un portefeuille NEB, vérifiez Suprminer, connectez un GPU NVIDIA à Suprnova via TLS et suivez votre première part acceptée jusqu’au versement."
genre: ["Minage sur GPU", "Linux"]
tags: ["Minage de NEB", "Neural Engine Byte", "Suprminer", "Suprnova", "RTX 3070", "Versements des pools"]
cover: "/img/cover/neb-gpu-pool-payout.webp"
coverAlt: "Les trois étapes du minage de NEB en pool : de la part calculée par le GPU au crédit sur le pool, puis au versement dans le portefeuille."
coverCaption: ""
---

**Pour miner du Neural Engine Byte (NEB) sous Linux, configurez Suprminer avec votre adresse publique de réception NEB et connectez-vous au port TLS 7806 de Suprnova, dédié au minage en pool.** Le premier signe à vérifier est une part acceptée dans le logiciel de minage. Le deuxième est l’apparition d’un worker associé à la même adresse sur le pool. Les 3 GeForce RTX 3070 ont passé ces deux vérifications lors de notre essai de novembre 2026. [Guide de configuration de Suprnova](https://neb.suprnova.cc/StartMining.html)

## À retenir

- Communiquez au pool uniquement votre **adresse publique de réception**. Conservez le fichier chiffré du portefeuille et son mot de passe sur votre ordinateur de confiance.
- Vérifiez qu’**au moins une part a été acceptée pour chaque GPU sélectionné** et contrôlez le nom du worker sur Suprnova.
- Suivez les récompenses du **statut non confirmé au statut payable** avant de comptabiliser les fonds disponibles.

## Avant de commencer

- **Matériel et temps à prévoir.** Ce guide utilise Linux sur x86-64 et une NVIDIA RTX 3070. La version de Suprminer retenue prend en charge les séries GTX 16 et RTX 20 à 50. Elle recommande le pilote NVIDIA 610 ou une version ultérieure. Prévoyez environ 15 à 30 minutes pour la configuration si le pilote fonctionne déjà, puis un délai supplémentaire pour les parts et le versement. Vous devez avoir accès à un shell et à des répertoires dans lesquels votre compte a le droit d’écrire. Exécutez le logiciel de minage avec un compte utilisateur standard.
- **Portefeuille et logiciel.** Le projet NEB fournit le portefeuille. Suprnova distribue Suprminer séparément. Placez les deux téléchargements dans des répertoires différents pour séparer les fichiers de sommes de contrôle. [Version du portefeuille NEB](https://github.com/SilasEigen/neb/releases/tag/v1.0.11) · [Version de Suprminer testée](https://github.com/ocminer/suprminer/releases/tag/v1.9.63)
- **Sélection des cartes.** Exécutez `nvidia-smi -L` et relevez l’UUID de chaque GPU réservé à cet essai. Arrêtez d’abord les autres tâches en cours sur ces cartes. L’exemple de commandes ci-dessous utilise un seul GPU. Le pool accepte plusieurs GPU sous un même worker. [Guide NEB de Suprminer](https://github.com/ocminer/suprminer/blob/v1.9.63/docs/NEB_RELEASE_GUIDE.md)

## 1. Créer un portefeuille et enregistrer l’adresse de réception

Sur un ordinateur de confiance, téléchargez le **paquet du portefeuille NEB 1.0.11** correspondant à votre système d’exploitation. Pour Linux, la publication comprend une clé de signature, une liste signée de sommes de contrôle et une signature pour l’archive. Comparez l’empreinte de la clé à celle indiquée dans les instructions de publication du projet, vérifiez la signature et l’archive, puis extrayez le paquet. Le portefeuille et le logiciel de minage peuvent fonctionner sur des ordinateurs distincts. [Publication du portefeuille et instructions de vérification](https://github.com/SilasEigen/neb/blob/v1.0.11/README.md#releases)

Le portefeuille publié pour Linux x86-64 exige **glibc 2.34 ou une version ultérieure**. Vérifiez la version avec `getconf GNU_LIBC_VERSION` sur l’ordinateur qui héberge le portefeuille. Pour Linux x86-64, placez dans un même répertoire l’archive et les fichiers `.sig` et `release-key.asc` correspondants, issus de la [version NEB 1.0.11](https://github.com/SilasEigen/neb/releases/tag/v1.0.11). Commencez par afficher la clé.

```bash
gpg --show-keys --with-fingerprint release-key.asc
```

Comparez l’empreinte à **EBF3 A9A0 37BC D121 0464 2A30 D7FC 5241 9E25 BBC4**, indiquée dans les instructions de publication du projet. Poursuivez uniquement si les empreintes correspondent. Les commandes suivantes vérifient la signature détachée de l’archive avant de l’extraire.

```bash
wallet_archive=neb-1.0.11-linux-x86_64.tar.gz
gpg --import release-key.asc &&
  gpg --verify "$wallet_archive.sig" "$wallet_archive" &&
  tar -xzf "$wallet_archive"
```

Depuis le répertoire extrait qui contient `neb-wallet`, utilisez un nom de fichier encore inutilisé pour le portefeuille. Le projet documente les commandes suivantes. Sautez l’étape de création si vous possédez déjà un portefeuille sur le réseau principal de NEB.

```bash
umask 077
./neb-wallet --wallet wallet.txt new
./neb-wallet --wallet wallet.txt address
```

**Sauvegardez le fichier chiffré du portefeuille et son mot de passe.** Copiez uniquement l’adresse publique commençant par `neb1` sur la machine de minage. Suprnova utilise cette adresse comme identifiant de compte. Le mot de passe de minage `x` ci-dessous est une valeur de substitution utilisée par le pool. [Documentation du portefeuille NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/README.md) · [Configuration de Suprnova](https://neb.suprnova.cc/StartMining.html)

## 2. Vérifier Suprminer et le jeu de données

Sur la machine de minage, téléchargez `suprminer-1.9.63-linux-x86_64.tar.gz` depuis la [page de téléchargement de Suprminer v1.9.63](https://github.com/ocminer/suprminer/releases/tag/v1.9.63) dans un répertoire vide. La somme de contrôle ci-dessous correspond **uniquement à cette version binaire pour Linux et NVIDIA**. Si la vérification échoue, arrêtez-vous avant l’extraction. Pour une autre version, récupérez la somme de contrôle du fichier exact que vous avez téléchargé. [Métadonnées de la version v1.9.63 de Suprminer](https://api.github.com/repos/ocminer/suprminer/releases/tags/v1.9.63)

```bash
archive=suprminer-1.9.63-linux-x86_64.tar.gz
printf '%s  %s\n' \
  b22c8c879953ce95fd938d73321cb52952f259dcd018fc7a5ed37f8d280cd951 \
  "$archive" | sha256sum --check --strict - &&
  tar -xzf "$archive" &&
  cd suprminer-1.9.63
```

Renseignez l’UUID du GPU indiqué par `nvidia-smi -L`. Lors de la première utilisation, Suprminer v1.9.63 télécharge et vérifie `neb-datasets.bin`. Pour une installation hors ligne, copiez le **jeu de données de 16 087 037 octets du réseau principal** dans le répertoire qui contient le binaire, ou passez l’option `--neb-dataset /path/to/neb-datasets.bin`. L’autotest compare les résultats du GPU aux résultats de référence du CPU pour les deux types de calcul, puis se termine. [Publication du jeu de données](https://github.com/SilasEigen/neb/releases/tag/v1.0.1) · [Autotest du logiciel de minage et options hors ligne](https://github.com/ocminer/suprminer/blob/v1.9.63/docs/NEB_RELEASE_GUIDE.md)

```bash
export CUDA_VISIBLE_DEVICES='GPU-REPLACE-WITH-YOUR-UUID'
./suprminer-neptune -a neb -d 0 --neb-test
```

## 3. Se connecter au pool et vérifier le worker

Remplacez l’adresse ci-dessous par votre adresse de réception et conservez le suffixe `.rig01` pour identifier le worker. Lancez le logiciel au premier plan pour voir les erreurs de connexion. **Le port 7806 sert au minage en pool avec une connexion chiffrée. Le port 7807 sélectionne le minage en solo**, dont le rythme de versement diffère. [Ports et paramètres de Suprnova](https://neb.suprnova.cc/StartMining.html)

```bash
./suprminer-neptune -a neb -d 0 \
  -o stratum+ssl://neb.suprnova.cc:7806 \
  -u YOUR_NEB_ADDRESS.rig01 -p x
```

Ici, `-a` sélectionne NEB, `-d` sélectionne le GPU visible, `-o` définit le point de connexion au pool et `-u` fournit l’adresse et le nom du worker. Si l’essai avec une seule carte réussit, le logiciel indique que des parts soumises par le GPU 0 sont acceptées et le pool affiche un worker nommé `rig01` pour votre adresse.

Pour l’essai en conditions réelles avec 3 cartes, nous avons rendu visibles les 3 GPU sélectionnés en renseignant leurs UUID dans `CUDA_VISIBLE_DEVICES`, séparés par des virgules, puis nous avons utilisé `-d 0,1,2`. Ces numéros désignent les GPU dans leur ordre d’apparition dans la liste des GPU visibles. Les 3 cartes ont soumis des parts que le pool a acceptées. **Vérifiez le nombre de parts acceptées pour chaque carte**, puis collez l’adresse publique *sans* le suffixe du worker dans le [tableau de bord des workers de Suprnova](https://neb.suprnova.cc/YourStats.html).

## 4. Suivre la première part jusqu’au versement

| Ce que vous voyez | Ce qu’il faut vérifier |
|---|---|
| **Le nombre de parts acceptées augmente, mais le solde reste vide** | Une part comptabilise le travail effectué. Lorsque le pool trouve des blocs, Suprnova répartit les récompenses selon la méthode de paiement sur les N dernières parts (PPLNS). |
| **Le taux de hachage varie fortement d’un bloc à l’autre** | Les tâches Kepler et TESS ont des coûts de calcul différents. Comparez des tâches du même type ou suivez les crédits sur un grand nombre de blocs. |
| **L’autotest du GPU échoue ou le pool rejette toutes les parts** | Vérifiez le GPU sélectionné et le jeu de données. Lisez le premier écart signalé avant de poursuivre. |
| **Le solde affiche des NEB non confirmés** | Suprnova crédite d’abord la récompense du bloc après 1 confirmation et rend le crédit payable après 101 confirmations. |
| **Le solde payable atteint 0,01 NEB** | Avec les paramètres par défaut, surveillez le prochain lot de versements, traité chaque heure en UTC. Les bénéficiaires se partagent les frais de réseau. |

Suprnova indique des **frais de pool de 1 %** et des **frais de développement NEB de 0 %** pour Suprminer. Durant la période initiale de récompense de bloc, 19 des 20 NEB nouvellement émis par bloc reviennent au mineur ou au pool, et 1 revient au projet selon les règles du consensus. Suprnova conserve les frais des transactions incluses dans le bloc. [Frais du pool, maturité des récompenses et conditions de versement](https://neb.suprnova.cc/)

## Décider de poursuivre ou non le minage

Arrêtez un essai lancé au premier plan avec **Ctrl+C**. Notez les heures de relevé, les soldes de début et de fin, les versements et la consommation d’énergie. Un wattmètre branché à la prise mesure aussi la consommation des ventilateurs et les pertes de l’alimentation. Ces coûts pèsent surtout lorsque la marge quotidienne est faible. Pour un exemple chiffré, consultez le [comparatif de rentabilité du minage de NEB et de Pearl sur 3 RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/). Pour comprendre pourquoi les deux types de calcul alternent, voyez [ce que produit la preuve d’entraînement de NEB](/articles/neb-blockchain-proof-of-training/).
