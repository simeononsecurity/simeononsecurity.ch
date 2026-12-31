---
title: "Cum rulezi Honeygain cu Docker"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Rulează Honeygain cu Docker. Verifică limitele de dispozitive și înregistrarea, apoi oprește partajarea."
tags: ["Honeygain", "Docker", "partajarea conexiunii la internet", "IP rezidențial", "lățime de bandă"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "Ilustrație cu o persoană care conectează un router de internet la un teanc de bani."
coverCaption: ""
---

Honeygain partajează conexiunea ta la internet cu clienții săi și îți creditează contul pentru traficul eligibil. Câștigurile variază în funcție de cererea din regiunea ta. Folosește imaginea Docker oficială pentru a porni un singur container, a verifica dacă Honeygain a înregistrat dispozitivul și a opri partajarea când dorești. [De ce variază câștigurile din Honeygain](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "instalați-honey-gain-câștigați-venituri-pasive-prin-partajarea-internetului-dvs" "instrucțiuni-alternative-pentru-raspberry-pi" >}}

## Platforme acceptate și limite privind numărul de dispozitive

Imaginea oficială Honeygain rulează în containere Linux. Eticheta `latest` listează `linux/amd64`, `linux/386`, `linux/arm64` și `linux/arm/v7`. Verifică arhitectura sistemului pe care rulezi Docker înainte să descarci imaginea. Pe Windows sau macOS, folosește Docker Desktop cu containere Linux. Pe Raspberry Pi, verifică atât arhitectura sistemului de operare instalat, cât și pe cea a plăcii. [Imaginea oficială](https://hub.docker.com/r/honeygain/honeygain) · [Etichetele publicate pentru imagine](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain permite **un dispozitiv care partajează conexiunea pentru fiecare adresă IP publică** și **cel mult 10 dispozitive care partajează conexiunea simultan pe același cont**. Containerele și aplicațiile de pe aceeași conexiune se încadrează în aceeași limită. Rulează Honeygain doar pe o conexiune pe care ai permisiunea să o partajezi. [Limitele Honeygain privind numărul de dispozitive](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "creați-un-cont-honey-gain" >}}

## Creează un cont Honeygain

Creează un cont dacă nu ai deja unul. Containerul necesită adresa de e-mail a contului și o parolă Honeygain. Dacă te-ai înregistrat cu Google sau Facebook, setează mai întâi o parolă prin procedura de resetare Honeygain. [Înregistrează-te prin linkul nostru de recomandare](https://r.honeygain.me/HONEY9149D) · [Instrucțiuni de resetare a parolei Honeygain](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Instalează Docker

Instalează Docker Engine pe Linux sau Docker Desktop pe un sistem Windows ori macOS acceptat. Descarcă imaginea și citește condițiile înainte să le accepți. [Instrucțiuni de instalare Docker](https://docs.docker.com/get-started/get-docker/) · [Configurarea Honeygain cu Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "instalați-containerul-docker" "instalați-docker" "tutorial-video" >}}

## Pornește containerul

Dacă accepți condițiile, rulează blocul de mai jos în Bash. Înlocuiește `ACCOUNT_EMAIL` cu adresa ta de e-mail și `DEVICE_NAME` cu un nume pe care nu îl folosește niciun alt dispozitiv din cont. Introdu parola Honeygain când terminalul ți-o cere. Parola nu apare pe ecran. În acest exemplu, containerul rulează în fundal și nu repornește automat.

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

Parola introdusă fără afișare nu apare în comanda pe care o tastezi. Docker stochează argumentele aplicației în configurația containerului. Oricine are acces să inspecteze acest container prin Docker are acces la aceste argumente. Folosește o parolă dedicată Honeygain și rulează Docker pe un sistem de încredere. Evită să incluzi date de autentificare sau rezultate ale inspectării care expun informații sensibile în scripturi, capturi de ecran și solicitări de asistență. [Documentația Docker pentru inspectare](https://docs.docker.com/engine/cli/formatting/)

## Confirmă înregistrarea dispozitivului

```bash
docker ps --filter 'name=^/honeygain$'
```

Verifică dacă apare starea `Up` (în execuție). Autentifică-te în panoul Honeygain și caută în lista de dispozitive numele pe care l-ai introdus pentru `DEVICE_NAME`. Un container Docker în execuție nu confirmă în sine înregistrarea. Dacă dispozitivul lipsește, verifică local jurnalele containerului pentru erori de autentificare sau de rețea. Dacă Honeygain afișează `Network overused` (rețea utilizată excesiv), oprește celălalt dispozitiv Honeygain care partajează aceeași adresă IP publică înainte de a încerca din nou. [Panoul Honeygain](https://dashboard.honeygain.com/) · [Asistență pentru utilizarea excesivă a rețelei](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "concluzie" >}}

## Oprește partajarea

Oprește containerul și repetă verificarea stării de mai sus. În lista containerelor în execuție nu ar trebui să mai apară nicio intrare pentru Honeygain.

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

Dacă nu mai folosești această instalare, șterge containerul oprit pentru a elimina configurația salvată. Honeygain elimină din panou dispozitivele inactive după 14 zile. [Administrarea Honeygain cu Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [Politica de eliminare a dispozitivelor](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[Cum securizezi aplicațiile care partajează conexiunea la internet](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
