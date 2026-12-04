---
title: "Installer RayScout sur un Orbic RC400L avec un accès USB autorisé"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Lancez la démo RayScout ou installez le hub sur un Orbic RC400L avec un accès administrateur USB autorisé."
genre: ["Sécurité sans fil", "Confidentialité", "Diagnostic réseau"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "installation"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "Illustration éditoriale d'un point d'accès compact relié à un ordinateur portable par USB."
coverCaption: ""
---

Installez RayScout en copiant le hub ARMv7 du projet sur un Orbic RC400L dont **la session de débogage USB existante dispose déjà d'un accès administrateur**. Lancez le hub au premier plan et ouvrez le tableau de bord par transfert USB. Sur un Orbic standard ou un appareil sans accès administrateur existant, commencez par la démo pour ordinateur ci-dessous. Elle affiche la même interface avec des observations simulées.

Ce guide porte sur la version **v1.0.1**. Les exécutables pour ordinateur sont des installateurs destinés à leurs systèmes d'exploitation respectifs. Le fichier distinct `rayscout-linux-armv7` est le binaire du hub utilisé ici. L'installateur et le fichier README associé au tag ne proposent pas les mêmes options de menu. L'installateur réseau dépend d'un chemin d'accès privilégié à l'appareil. La procédure de copie directe ci-dessous utilise votre session USB existante. Elle a été vérifiée à partir du code source associé au tag. Son exécution sur l'appareil n'a pas encore été vérifiée. [Version RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Vérifier l'appareil et télécharger les fichiers

1. Lisez l'étiquette du matériel. Utilisez un **Orbic RC400L** sur lequel EFF Rayhunter fonctionne. Un RC400LX d'apparence similaire ou un autre appareil pris en charge par Rayhunter nécessite ses propres preuves de compatibilité. [Configuration matérielle requise pour RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. Exportez les enregistrements Rayhunter dont vous avez besoin et conservez-les hors du point d'accès. Chargez l'appareil et reliez-le à un ordinateur à l'aide d'un câble USB de données. Android Debug Bridge (ADB) doit être installé sur cet ordinateur. [Commandes d'enregistrement d'EFF](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Documentation Android Debug Bridge](https://developer.android.com/tools/adb)
3. Téléchargez `rayscout-linux-armv7` depuis la version associée au tag ainsi que [`rules.json` depuis le même tag](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json). Calculez le SHA-256 du binaire avec `shasum -a 256 rayscout-linux-armv7` sur macOS, `sha256sum rayscout-linux-armv7` sur Linux ou `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` dans PowerShell. Comparez la valeur complète au champ `digest` de l'élément ARMv7 dans les [métadonnées de la version GitHub v1.0.1](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1). Une correspondance confirme que le téléchargement correspond au fichier publié.

## Copier et démarrer le hub par USB

Sur l'ordinateur, vérifiez la session USB. Pour cette procédure, ne connectez que l'Orbic. Continuez quand ADB affiche l'appareil attendu avec l'état `device` et que le shell existant indique `uid=0`. Si ADB signale `unauthorized` ou que le shell renvoie un autre identifiant utilisateur, arrêtez-vous avant de copier les fichiers. [Documentation sur les appareils et le shell ADB](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

Dans le dossier contenant les deux fichiers téléchargés, enregistrez le contenu suivant sous `config.json`. Les deux écouteurs sont liés à l'interface loopback de l'appareil. L'exemple utilise son propre dossier de données et désactive le transfert GPS pendant la vérification du tableau de bord.

```json
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "/data/rayscout-local/data",
  "rules_path": "/data/rayscout-local/rules.json",
  "cell_baseline_path": "/data/rayscout-local/cell_baseline.csv",
  "rayhunter_forward_gps": false
}
```

Créez un nouveau dossier de staging. Ces étapes installent une copie distincte du binaire et ne modifient pas les paramètres de démarrage ni du pare-feu. [Code source de la configuration RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

Continuez uniquement si ADB affiche **Staging directory created**. Exécutez les commandes ci-dessous dans l'ordre et arrêtez-vous en cas d'échec du transfert ou du changement d'autorisations.

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

Dans le shell Orbic, démarrez le hub au premier plan.

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

Laissez ce terminal ouvert. Dans un second terminal, configurez le transfert vers l'ordinateur. L'option `--no-rebind` empêche ADB de remplacer un transfert existant sur le port de l'ordinateur. [Référence des commandes ADB](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

Une fois le transfert réussi, ouvrez **`http://127.0.0.1:8090`** sur l'ordinateur connecté. Si ADB signale un conflit, arrêtez-vous et vérifiez le transfert existant. Vérifiez que le tableau de bord se charge et affiche l'état de Rayhunter. Comparez-le au tableau de bord Rayhunter accessible par le Wi-Fi du point d'accès. Une nouvelle observation de votre propre point d'accès vérifie le chemin de collecte. Attendez la mise à jour des collecteurs et consultez le journal au premier plan pour diagnostiquer les problèmes.

Quand vous avez terminé, appuyez sur **Ctrl+C** dans le terminal où RayScout s'exécute. Si vous avez créé le transfert ci-dessus, supprimez-le avec `adb forward --remove tcp:8090`. Les fichiers de staging et toute session enregistrée restent dans `/data/rayscout-local`. Avec cette procédure, le hub doit être démarré manuellement après un redémarrage. Une installation configurée pour l'accès Wi-Fi utilise **`http://192.168.1.1:8090`** par défaut. Cette configuration USB utilise l'adresse de l'ordinateur transférée par ADB. [Code source du démarrage de RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [Documentation du tableau de bord RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Essayer le tableau de bord sans Orbic

Sur macOS ou Linux, installez une chaîne d'outils Go prise en charge. Le module exige au minimum Go 1.22. Téléchargez et décompressez le code source v1.0.1 dans un nouveau dossier, accédez à `orbic-hub`, puis compilez l'exécutable du hub. Utilisez une configuration dédiée pour que la démo conserve localement HTTP, l'entrée GPS et les fichiers de session. [Installer Go](https://go.dev/doc/install) · [Module RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

```sh
go build -o ./rayscout-demo ./cmd/rayscout
cat > demo-config.json <<'EOF'
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "./demo-data",
  "rayhunter_forward_gps": false
}
EOF
./rayscout-demo -demo -config ./demo-config.json -rules ../rules.json
```

Ouvrez **`http://127.0.0.1:8090`** et attendez les observations simulées. Un test sur ordinateur avec un Mac Apple Silicon a confirmé le tableau de bord de démo et les observations d'exemple. Le code source associé au tag v1.0.1 indique `1.0.0` en interne ; utilisez donc le tag ou le digest publié pour identifier votre téléchargement. Arrêtez la démo avec **Ctrl+C**. [Démarrage de la démo RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## Commencer avec le matériel adapté

STS Collective propose des [appareils Orbic préparés avec un sélecteur de firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Cherchez RayScout dans les offres qui mentionnent DagShell. Si vous prévoyez d'installer le hub vous-même, vérifiez l'étiquette RC400L et l'accès administrateur USB existant avant de commander. Le code **SIMEONONSECURITY** donne jusqu'à 20 % de réduction sur les articles admissibles.

Lisez [ce que RayScout ajoute à Rayhunter](/articles/rayscout-orbic-rc400l-rf-monitoring/) avant d'ajouter des capteurs ou des exports. Utilisez le [guide du laboratoire de confidentialité Orbic](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) pour vérifier les trois services, ou le [guide de dépannage Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) pour diagnostiquer les enregistrements et l'appareil.
