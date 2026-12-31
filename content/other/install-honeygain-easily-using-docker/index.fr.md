---
title: "Comment exécuter Honeygain avec Docker"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Lancez Honeygain avec Docker. Vérifiez les limites et l’enregistrement des appareils, puis arrêtez le partage."
tags: ["Honeygain", "Docker", "partage de connexion Internet", "IP résidentielle", "bande passante"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "Illustration d’une personne qui relie un routeur Internet à une pile de billets."
coverCaption: ""
---

Honeygain partage votre connexion Internet avec ses clients et crédite votre compte pour le trafic admissible. Vos gains varient selon la demande dans votre région. Utilisez l’image Docker officielle pour lancer un seul conteneur, vérifier que Honeygain a enregistré l’appareil et arrêter le partage quand vous le souhaitez. [Pourquoi les gains sur Honeygain varient](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "installer-honey-gain--gagnez-un-revenu-passif-en-partageant-votre-internet" "instructions-alternatives-pour-raspberry-pi" >}}

## Plateformes prises en charge et limites sur le nombre d’appareils

L’image officielle de Honeygain s’exécute dans des conteneurs Linux. L’étiquette `latest` répertorie `linux/amd64`, `linux/386`, `linux/arm64` et `linux/arm/v7`. Vérifiez l’architecture de la machine qui héberge Docker avant de télécharger l’image. Sous Windows ou macOS, utilisez Docker Desktop avec des conteneurs Linux. Sur un Raspberry Pi, vérifiez l’architecture du système d’exploitation installé ainsi que celle de la carte. [Image officielle](https://hub.docker.com/r/honeygain/honeygain) · [Étiquettes publiées de l’image](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain autorise **un seul appareil qui partage la connexion par adresse IP publique** et **jusqu’à 10 appareils en partage simultané par compte**. Les conteneurs et les applications qui utilisent la même connexion sont soumis à la même limite. Exécutez Honeygain uniquement sur une connexion que vous avez le droit de partager. [Limites de Honeygain sur le nombre d’appareils](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "créer-un-compte-honey-gain-" >}}

## Créer un compte Honeygain

Créez un compte si nécessaire. Pour lancer le conteneur, il vous faut l’adresse e-mail du compte et un mot de passe Honeygain. Si vous avez créé le compte avec Google ou Facebook, définissez d’abord un mot de passe via la procédure de réinitialisation de Honeygain. [Inscrivez-vous via notre lien de parrainage](https://r.honeygain.me/HONEY9149D) · [Instructions de réinitialisation du mot de passe Honeygain](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Installer Docker

Installez Docker Engine sous Linux ou Docker Desktop sur une machine Windows ou macOS compatible. Téléchargez l’image et lisez les conditions avant de les accepter. [Instructions d’installation de Docker](https://docs.docker.com/get-started/get-docker/) · [Configuration de Honeygain avec Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "installer-le-conteneur-docker-" "tutoriel-vidéo-" >}}

## Démarrer le conteneur

Si vous acceptez les conditions, exécutez le bloc ci-dessous dans Bash. Remplacez `ACCOUNT_EMAIL` par votre adresse e-mail et `DEVICE_NAME` par un nom unique parmi les appareils de votre compte. Saisissez votre mot de passe Honeygain lorsque le terminal vous le demande. Le mot de passe ne s’affiche pas pendant la saisie. Dans cet exemple, le conteneur s’exécute en arrière-plan et ne redémarre pas automatiquement.

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

La saisie masquée évite d’inscrire le mot de passe dans la commande que vous tapez. Docker conserve les arguments de l’application dans la configuration du conteneur. Toute personne autorisée à inspecter ce conteneur avec Docker a accès à ces arguments. Utilisez un mot de passe réservé à Honeygain et un hôte Docker de confiance. Évitez d’inclure des identifiants ou des résultats d’inspection contenant des données sensibles dans les scripts, les captures d’écran et les demandes d’assistance. [Documentation sur l’inspection dans Docker](https://docs.docker.com/engine/cli/formatting/)

## Confirmer l’enregistrement de l’appareil

```bash
docker ps --filter 'name=^/honeygain$'
```

Vérifiez que l’état `Up` (en cours d’exécution) s’affiche. Connectez-vous au tableau de bord de Honeygain et recherchez dans la liste des appareils le nom que vous avez saisi pour `DEVICE_NAME`. Le seul fait que le conteneur Docker soit en cours d’exécution ne confirme pas l’enregistrement. Si l’appareil n’apparaît pas, consultez les journaux du conteneur sur la machine locale pour repérer les erreurs de connexion au compte ou de réseau. Si Honeygain affiche `Network overused` (utilisation excessive du réseau), arrêtez l’autre appareil Honeygain qui partage la même adresse IP publique avant de réessayer. [Tableau de bord Honeygain](https://dashboard.honeygain.com/) · [Aide sur l’utilisation excessive du réseau](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "conclusion" >}}

## Arrêter le partage

Arrêtez le conteneur et relancez la vérification d’état ci-dessus. La liste des conteneurs en cours d’exécution ne devrait afficher aucune ligne Honeygain.

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

Si vous n’avez plus besoin de cette installation, supprimez le conteneur arrêté pour effacer sa configuration enregistrée. Honeygain retire les appareils inactifs du tableau de bord au bout de 14 jours. [Gestion de Honeygain avec Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [Règles de retrait des appareils](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[Comment sécuriser les applications de partage de connexion Internet](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
