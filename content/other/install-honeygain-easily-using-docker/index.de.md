---
title: "Honeygain mit Docker ausführen"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Starte Honeygain mit Docker. Prüfe Gerätelimits und Registrierung und beende die Freigabe."
tags: ["Honeygain", "Docker", "Internetfreigabe", "Privatanschluss-IP", "Bandbreite"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "Illustration einer Person, die einen Internetrouter mit einem Geldstapel verbindet."
coverCaption: ""
---

Honeygain gibt deine Internetverbindung für seine Kunden frei und schreibt deinem Konto eine Vergütung für anrechenbaren Datenverkehr gut. Der Ertrag hängt von der Nachfrage in deiner Region ab. Nutze das offizielle Docker-Image, um einen Container zu starten, die Geräteregistrierung zu prüfen und die Freigabe bei Bedarf zu beenden. [Warum die Honeygain-Erträge schwanken](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "installieren-sie-honey-gain-verdienen-sie-passives-einkommen-indem-sie-ihr-internet-teilen" "alternative-anleitungen-für-raspberry-pi" >}}

## Unterstützte Plattformen und Gerätelimits

Das offizielle Honeygain-Image läuft als Linux-Container. Der Tag `latest` listet `linux/amd64`, `linux/386`, `linux/arm64` und `linux/arm/v7`. Prüfe die Architektur deines Docker-Hosts vor dem Herunterladen. Nutze unter Windows oder macOS Docker Desktop mit Linux-Containern. Prüfe bei einem Raspberry Pi sowohl die Platine als auch die Architektur des installierten Betriebssystems. [Offizielles Image](https://hub.docker.com/r/honeygain/honeygain) · [Veröffentlichte Image-Tags](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain erlaubt **ein aktiv freigebendes Gerät pro öffentlicher IP-Adresse** und **bis zu 10 gleichzeitig freigebende Geräte pro Konto**. Für Container und Apps am selben Anschluss gilt dasselbe Limit. Führe Honeygain nur an einem Anschluss aus, den du freigeben darfst. [Gerätelimits bei Honeygain](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "erstellen-sie-ein-honey-gain-konto" >}}

## Honeygain-Konto erstellen

Erstelle bei Bedarf ein Konto. Der Container benötigt deine Konto-E-Mail-Adresse und ein Honeygain-Passwort. Wenn du dich über Google oder Facebook registriert hast, lege über die Passwort-Zurücksetzung von Honeygain zuerst ein Passwort fest. [Über unseren Empfehlungslink registrieren](https://r.honeygain.me/HONEY9149D) · [Anleitung zum Zurücksetzen des Honeygain-Passworts](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Docker installieren

Installiere Docker Engine unter Linux oder Docker Desktop auf einem unterstützten Windows- oder macOS-Host. Lade das Image herunter und lies die Nutzungsbedingungen, bevor du ihnen zustimmst. [Docker-Installationsanleitung](https://docs.docker.com/get-started/get-docker/) · [Honeygain in Docker einrichten](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "installieren-sie-den-docker-container" "video-tutorial" >}}

## Container starten

Wenn du den Bedingungen zustimmst, führe den folgenden Block in Bash aus. Ersetze `ACCOUNT_EMAIL` durch deine E-Mail-Adresse und `DEVICE_NAME` durch einen Gerätenamen, der in deinem Konto eindeutig ist. Gib dein Honeygain-Passwort an der Eingabeaufforderung ein. Bash zeigt die Eingabe nicht an. Der Container läuft im Hintergrund ohne automatische Neustarts.

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

Mit der verdeckten Eingabe steht das Passwort selbst nicht im eingegebenen Befehl. Docker speichert die Anwendungsargumente dennoch in der Containerkonfiguration. Wer diesen Container mit Docker inspizieren darf, hat Zugriff auf die Argumente. Verwende ein eigenes Passwort für Honeygain und einen vertrauenswürdigen Docker-Host. Halte Zugangsdaten und ungeschwärzte Inspektionsausgaben aus Skripten, Bildschirmfotos und Supportanfragen heraus. [Docker-Dokumentation zur Containerinspektion](https://docs.docker.com/engine/cli/formatting/)

## Geräteregistrierung bestätigen

```bash
docker ps --filter 'name=^/honeygain$'
```

Prüfe, ob der Status `Up` (läuft) lautet. Melde dich beim Honeygain-Dashboard an und suche in der Geräteliste nach genau dem Namen, den du für `DEVICE_NAME` eingetragen hast. Ein laufender Docker-Container allein bestätigt die Registrierung nicht. Fehlt das Gerät, prüfe die Containerprotokolle lokal auf Anmelde- oder Netzwerkfehler. Meldet Honeygain `Network overused` (Netzwerk bereits belegt), stoppe das andere Honeygain-Gerät mit derselben öffentlichen IP-Adresse und versuche es erneut. [Honeygain-Dashboard](https://dashboard.honeygain.com/) · [Hilfe bei bereits belegtem Netzwerk](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "schlussfolgerung" >}}

## Freigabe beenden

Stoppe den Container und wiederhole die Statusprüfung oben. Die Liste der laufenden Container sollte keine Zeile für Honeygain enthalten.

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

Wenn du die Einrichtung nicht mehr brauchst, entferne den gestoppten Container samt gespeicherter Konfiguration. Honeygain entfernt inaktive Geräte nach 14 Tagen aus dem Dashboard. [Honeygain in Docker verwalten](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [Regeln zur Entfernung von Geräten](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[Anwendungen zur Internetfreigabe absichern](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
