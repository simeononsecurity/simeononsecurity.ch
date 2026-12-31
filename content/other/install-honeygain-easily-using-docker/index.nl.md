---
title: "Honeygain draaien met Docker"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Draai Honeygain in Docker. Controleer de apparaatlimieten en registratie en stop met delen."
tags: ["Honeygain", "Docker", "internet delen", "residentieel IP-adres", "bandbreedte"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "Illustratie van iemand die een internetrouter met een stapel geld verbindt."
coverCaption: ""
---

Honeygain deelt je internetverbinding met zijn klanten en schrijft tegoed bij voor verkeer dat meetelt. Je opbrengst hangt af van de vraag in je regio. Gebruik de officiële Docker-image om één container te starten, de registratie van het apparaat te controleren en het delen te stoppen wanneer je wilt. [Waarom je opbrengst bij Honeygain varieert](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "installeer-honey-gain-verdien-passief-inkomen-door-uw-internet-te-delen" "alternatieve-instructies-voor-raspberry-pi" >}}

## Ondersteunde platforms en apparaatlimieten

De officiële Honeygain-image draait als Linux-container. De tag `latest` vermeldt `linux/amd64`, `linux/386`, `linux/arm64` en `linux/arm/v7`. Controleer de architectuur van je Docker-host voordat je de image ophaalt. Gebruik op Windows of macOS Docker Desktop met Linux-containers. Controleer op een Raspberry Pi zowel het model van het bord als de architectuur van het geïnstalleerde besturingssysteem. [Officiële image](https://hub.docker.com/r/honeygain/honeygain) · [Gepubliceerde imagetags](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain staat **één actief delend apparaat per openbaar IP-adres** en **maximaal 10 gelijktijdig delende apparaten per account** toe. Containers en apps op dezelfde verbinding vallen onder dezelfde limiet. Gebruik Honeygain alleen op een verbinding die je mag delen. [Apparaatlimieten van Honeygain](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "maak-een-honey-gain-account-aan" >}}

## Maak een Honeygain-account aan

Maak zo nodig een account aan. De container heeft het e-mailadres van je account en een Honeygain-wachtwoord nodig. Heb je je via Google of Facebook geregistreerd? Stel dan eerst een wachtwoord in via de herstelprocedure van Honeygain. [Meld je aan via onze verwijzingslink](https://r.honeygain.me/HONEY9149D) · [Instructies voor wachtwoordherstel bij Honeygain](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Installeer Docker

Installeer Docker Engine op Linux of Docker Desktop op een ondersteunde Windows- of macOS-host. Haal de image op en lees de gebruiksvoorwaarden voordat je akkoord gaat. [Installatie-instructies voor Docker](https://docs.docker.com/get-started/get-docker/) · [Honeygain instellen in Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "installeer-de-docker-container" "docker-installeren" "video-tutorial" >}}

## Start de container

Ga je akkoord met de voorwaarden? Voer dan het onderstaande blok uit in Bash. Vervang `ACCOUNT_EMAIL` door je e-mailadres en `DEVICE_NAME` door een apparaatnaam die binnen je account uniek is. Voer je Honeygain-wachtwoord in wanneer Bash erom vraagt. De invoer blijft verborgen. De container in dit voorbeeld draait op de achtergrond zonder automatisch te herstarten.

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

Door de verborgen invoer staat het wachtwoord zelf niet in de opdracht die je typt. Docker slaat de applicatieargumenten wel op in de containerconfiguratie. Iedereen met toegang om deze container via Docker te inspecteren, heeft toegang tot die argumenten. Gebruik een uniek Honeygain-wachtwoord en een vertrouwde Docker-host. Neem geen inloggegevens of onbewerkte inspectie-uitvoer op in scripts, schermafbeeldingen of supporttickets. [Docker-documentatie over containerinspectie](https://docs.docker.com/engine/cli/formatting/)

## Controleer de apparaatregistratie

```bash
docker ps --filter 'name=^/honeygain$'
```

Controleer of de status `Up` (draait) is. Meld je aan bij het Honeygain-dashboard en zoek in de apparatenlijst de naam die je voor `DEVICE_NAME` hebt ingevuld. Een draaiende Docker-container bevestigt de registratie op zichzelf niet. Ontbreekt het apparaat? Bekijk lokaal de containerlogboeken op aanmeldings- of netwerkfouten. Meldt Honeygain `Network overused` (netwerk al in gebruik)? Stop dan het andere Honeygain-apparaat op hetzelfde openbare IP-adres en probeer opnieuw. [Honeygain-dashboard](https://dashboard.honeygain.com/) · [Hulp bij een netwerk dat al in gebruik is](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "conclusie" >}}

## Stop met delen

Stop de container en herhaal de bovenstaande statuscontrole. Er hoort geen Honeygain-regel meer in de lijst met draaiende containers te staan.

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

Verwijder de gestopte container als je deze installatie niet meer nodig hebt. Daarmee verwijder je de opgeslagen containerconfiguratie. Honeygain verwijdert inactieve apparaten na 14 dagen uit het dashboard. [Honeygain beheren in Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [Beleid voor het verwijderen van apparaten](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[Apps voor het delen van je internetverbinding beveiligen](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
