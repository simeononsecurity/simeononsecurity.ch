---
title: "Com executar Honeygain amb Docker"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Executa Honeygain amb Docker. Consulta els límits de dispositius, verifica el registre i deixa de compartir."
tags: ["Honeygain", "Docker", "compartició d’Internet", "IP residencial", "amplada de banda"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "Il·lustració d’una persona que connecta un encaminador d’Internet a una pila de diners."
coverCaption: ""
---

Honeygain comparteix la teva connexió a Internet amb els seus clients i abona al teu compte l’import corresponent al trànsit que compleix els requisits. Els ingressos varien segons la demanda a la teva regió. Fes servir la imatge oficial de Docker per iniciar un únic contenidor, comprovar que Honeygain ha registrat el dispositiu i deixar de compartir la connexió quan vulguis. [Per què varien els ingressos de Honeygain](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "installa-honey-gain-guanya-ingressos-passius-compartint-la-teva-internet" "instruccions-alternatives-per-a-raspberry-pi" >}}

## Plataformes compatibles i límits de dispositius

La imatge oficial de Honeygain funciona en contenidors Linux. L’etiqueta `latest` inclou `linux/amd64`, `linux/386`, `linux/arm64` i `linux/arm/v7`. Comprova l’arquitectura de l’equip que executa Docker abans de baixar la imatge. A Windows o macOS, fes servir Docker Desktop amb contenidors Linux. Si fas servir una Raspberry Pi, comprova tant l’arquitectura del sistema operatiu instal·lat com la de la placa. [Imatge oficial](https://hub.docker.com/r/honeygain/honeygain) · [Etiquetes publicades de la imatge](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain permet **un dispositiu que comparteixi la connexió per cada adreça IP pública** i **fins a 10 dispositius que comparteixin la connexió alhora per compte**. Els contenidors i les aplicacions de la mateixa connexió estan subjectes al mateix límit. Executa Honeygain només en una connexió que tinguis permís per compartir. [Límits de dispositius de Honeygain](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "crea-un-compte-a-honey-gain" >}}

## Crea un compte de Honeygain

Crea un compte si encara no en tens. El contenidor necessita l’adreça electrònica del compte i una contrasenya de Honeygain. Si t’has registrat amb Google o Facebook, estableix primer una contrasenya amb el procediment de restabliment de Honeygain. [Registra’t amb el nostre enllaç de recomanació](https://r.honeygain.me/HONEY9149D) · [Instruccions per restablir la contrasenya de Honeygain](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Instal·la Docker

Instal·la Docker Engine a Linux o Docker Desktop en un equip compatible amb Windows o macOS. Baixa la imatge i llegeix les condicions abans d’acceptar-les. [Instruccions per instal·lar Docker](https://docs.docker.com/get-started/get-docker/) · [Configuració de Honeygain amb Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "installa-el-contenidor-docker" "tutorial-en-vídeo" >}}

## Inicia el contenidor

Si acceptes les condicions, executa el bloc següent a Bash. Substitueix `ACCOUNT_EMAIL` per la teva adreça electrònica i `DEVICE_NAME` per un nom que no tingui cap altre dispositiu del teu compte. Introdueix la contrasenya de Honeygain quan se’t demani. No es mostrarà quan l’escriguis. L’exemple s’executa en segon pla i no es reinicia automàticament.

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

La introducció oculta evita que la contrasenya aparegui a l’ordre que escrius. Docker desa els arguments de l’aplicació a la configuració del contenidor. Qualsevol persona amb accés per inspeccionar aquest contenidor amb Docker té accés a aquests arguments. Fes servir una contrasenya exclusiva de Honeygain i executa Docker en un equip de confiança. No incloguis credencials ni resultats d’inspecció amb dades sensibles visibles en scripts, captures de pantalla o sol·licituds d’assistència. [Documentació d’inspecció de Docker](https://docs.docker.com/engine/cli/formatting/)

## Confirma el registre del dispositiu

```bash
docker ps --filter 'name=^/honeygain$'
```

Comprova que aparegui l’estat `Up` (en execució). Inicia la sessió al tauler de Honeygain i cerca a la llista de dispositius el nom que has introduït per a `DEVICE_NAME`. El fet que el contenidor de Docker estigui en execució no confirma el registre. Si el dispositiu no hi apareix, consulta els registres del contenidor a l’equip local per detectar errors d’inici de sessió o de xarxa. Si Honeygain mostra `Network overused` (ús excessiu de la xarxa), atura l’altre dispositiu de Honeygain que comparteix la mateixa IP pública abans de tornar-ho a provar. [Tauler de Honeygain](https://dashboard.honeygain.com/) · [Ajuda sobre l’ús excessiu de la xarxa](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "conclusió" >}}

## Deixa de compartir la connexió

Atura el contenidor i torna a executar la comprovació d’estat anterior. A la llista de contenidors en execució no hi hauria d’haver cap fila de Honeygain.

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

Si ja no necessites aquesta instal·lació, elimina el contenidor aturat per descartar la configuració desada. Honeygain elimina del tauler els dispositius inactius al cap de 14 dies. [Gestió de Honeygain amb Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [Política d’eliminació de dispositius](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[Com protegir les aplicacions que comparteixen la connexió a Internet](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
