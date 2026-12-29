---
title: "Effiziente und sichere Docker-Container bauen: Ein Leitfaden für Einsteiger"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "Erstellen und testen Sie einen nginx-Container mit Docker. Veröffentlichen Sie einen lokalen Port, prüfen Sie HTTP und räumen Sie den Test auf."
tags: ["Docker", "Container", "Containerisierung", "devops", "Bereitstellung", "Tragbarkeit", "Effizienz", "Sicherheit", "beste Praktiken", "Dockerdatei", "Basisbilder", "Umgebungsvariablen", "Volumenhalterungen", "Stammbenutzer", "aktuelle Bilder", "Software-Entwicklung", "Container-Bilder", "Docker-Hub", "Container-Orchestrierung", "Kubernetes"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "Ein animiertes 3D-Bild eines sicheren, gut organisierten Containers mit dem Docker-Logo darauf, umgeben von verschiedenen Werkzeugen und Geräten aus den Bereichen Software-Engineering und DevOps."
coverCaption: ""
---

**Wie man Docker-Container baut**

Docker ist ein leistungsfähiges Tool zur Erstellung portabler und einfach zu implementierender Anwendungen. In diesem Leitfaden werden wir die grundlegenden Schritte zum Erstellen und Erstellen von Docker-Containern behandeln. Wir gehen auch auf einige bewährte Verfahren und Tipps ein, um sicherzustellen, dass Ihre Docker-Container effizient, sicher und einfach zu verwenden sind.

## Docker verstehen

Bevor wir mit der Erstellung von Docker-Containern beginnen, ist es wichtig zu verstehen, was Docker ist und wie es funktioniert.

Docker-Images enthalten Anwendungscode und Abhängigkeiten für ein kompatibles Betriebssystem und eine passende Prozessorarchitektur. Ein Container läuft aus einem Image. Linux-Container teilen einen Linux-Kernel. Prüfen Sie Einhängungen und Rechte vor dem Start.

Container sind leichtgewichtig und einfach zu implementieren, was sie zu einer beliebten Wahl für die Erstellung und Implementierung von Anwendungen macht. Mit Docker können Sie Container über eine einfache Befehlszeilenschnittstelle erstellen, verwalten und ausführen.

## Erstellen eines Docker-Images

Im Folgenden werden die grundlegenden Schritte zur Erstellung eines Docker-Abbilds beschrieben:

1. **Erstellen einer Dockerdatei**
2. **Erstellen des Images**
3. **Starten Sie den Container**

Nutzen Sie eine lokale Docker Engine ab Version 28 oder aktuelles Docker Desktop im Linux-Containermodus. Unter Windows verwenden Sie ein WSL-Terminal mit Docker-Integration. Sie benötigen Internetzugang, Bash oder Zsh und curl.

### Schritt 1: Erstellen einer Dockerdatei

Prüfen Sie, ob Docker einen Client und Server meldet. Erstellen Sie ein leeres Verzeichnis. Wählen Sie einen anderen Namen, falls es bereits existiert. Speichern Sie die Seite als `index.html` und die Bauanleitung als `Dockerfile` in diesem Verzeichnis.

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="de">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>Der nginx-Test läuft.</p>
</html>
```

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

Lassen Sie uns dieses Dockerfile aufschlüsseln:

- `FROM ubuntu:24.04`.
- `RUN` aktualisiert die Paketliste und installiert den nginx-Webserver.
- `COPY index.html /var/www/html/` kopiert die Datei index.html in das Web-Root des Containers.
- `EXPOSE 80`. Diese Anweisung dokumentiert Port 80 des Containers. Sie veröffentlicht keinen Port auf dem Host. Siehe die [Dockerfile-Referenz](https://docs.docker.com/reference/dockerfile/#expose).
- `CMD ["nginx", "-g", "daemon off;"]` startet den nginx-Server und führt ihn im Vordergrund aus.

### Schritt 2: Erstellen Sie das Image

Starten Sie den Build im Verzeichnis mit beiden Dateien. Der Punkt steht für das aktuelle Verzeichnis, `-t` benennt das Image und `--pull` prüft auf ein aktuelles Basis-Image.

```bash
docker build --pull -t sos-nginx-lab:local .
```

### Schritt 3: Starten, prüfen und aufräumen

Starten Sie den Container und senden Sie eine HTTP-Anfrage. `--pull=never` erfordert das lokale Image. Erwarten Sie HTTP 200 und die gespeicherte Seite. Mit Standard-Netzwerkeinstellungen bindet dieser Befehl den Port an die IPv4-Loopback-Adresse. Hinweise zu älteren Versionen stehen in der [Docker-Referenz zur Portveröffentlichung](https://docs.docker.com/engine/network/port-publishing/).

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

Ist Port 8080 belegt, wählen Sie einen freien Host-Port und passen Sie die URL an. Lädt die Seite nicht, prüfen Sie `docker logs sos-nginx-lab`. Stoppen und entfernen Sie am Ende Container und Test-Image.

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## Beste Praktiken

Nachdem Sie nun wissen, wie man Docker-Container erstellt, wollen wir nun einige bewährte Vorgehensweisen durchgehen, um sicherzustellen, dass Ihre Docker-Container effizient, sicher und einfach zu verwenden sind.

### Kleine Basis-Images verwenden

Damit Ihre Docker-Container klein bleiben und schnell bereitgestellt werden können, verwenden Sie am besten kleine Basis-Images, die nur die für Ihre Anwendung erforderlichen Abhängigkeiten enthalten. Anstelle eines vollständigen Betriebssystems wie Ubuntu oder CentOS können Sie beispielsweise ein kleineres Image wie Alpine Linux oder BusyBox verwenden.

### Ebenen minimieren

Aktualisieren Sie den Paketindex und installieren Sie das Paket in derselben RUN-Anweisung, damit kein alter Index aus dem Cache verwendet wird.

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
gegen
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### Umgebungsvariablen verwenden

Nutzen Sie Umgebungsvariablen für nicht geheime Einstellungen wie den Anwendungsport. Die drei Node.js-Ausschnitte setzen eine Yarn-Classic-Sperrdatei und ein Startskript voraus.

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# Arbeitsverzeichnis festlegen
WORKDIR /app

# package.json und yarn.lock in den Container kopieren
COPY package.json yarn.lock ./

# Abhängigkeiten installieren
RUN yarn install --frozen-lockfile

# Anwendungscode in den Container kopieren
COPY . .

# Anwendungsport freigeben
ENV PORT=3000
EXPOSE 3000

# Anwendung starten
CMD ["yarn", "start"]
```

### Volume Mounts verwenden

Volume Mounts sind eine Möglichkeit, Daten zwischen Ihrem Hostsystem und Ihrem Docker-Container zu teilen. Dies erleichtert die Datenverwaltung und verringert die Größe Ihres Docker-Containers. Sie können zum Beispiel eine Volume-Einhängung verwenden, um eine Datenbankdatei zwischen Ihrem Host-System und Ihrem Container zu teilen.

Beispiel:
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# Arbeitsverzeichnis festlegen
WORKDIR /app

# package.json- und yarn.lock-Dateien in den Container kopieren
COPY package.json yarn.lock ./

# Abhängigkeiten installieren
RUN yarn install --frozen-lockfile

# Restlichen Anwendungscode in den Container kopieren
COPY . .

# Anwendungsport freigeben
ENV PORT=3000
EXPOSE 3000

# Anwendung starten
CMD ["yarn", "start"]

# Volume für Anwendungsdaten einbinden
VOLUME ["/app/data"]
```

### Vermeiden Sie die Ausführung als Root

Legen Sie bei Bedarf zuerst ein Konto ohne Root-Rechte an und wählen Sie es mit USER aus. Der nginx-Test verwendet die Paketvorgaben. Führen Sie Anwendungen außerhalb des Tests ohne Root-Rechte aus.

```Dockerfile
FROM node:22-bookworm

# Benutzer zum Ausführen des Containers erstellen
RUN useradd --user-group --create-home --shell /bin/false app

# Arbeitsverzeichnis zum Homeverzeichnis des App-Benutzers ändern
WORKDIR /home/app

# Abhängigkeiten als App-Benutzer installieren
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# Anwendungscode als App-Benutzer kopieren
COPY --chown=app:app . .

# Port freigeben
ENV PORT=3000
EXPOSE 3000

# Anwendung als App-Benutzer starten
CMD ["yarn", "start"]
```

### Bilder auf dem neuesten Stand halten

Erstellen Sie das Image mit einer gepflegten Basis und aktuellen Paketindizes neu. Testen Sie das Image und ersetzen Sie den alten Container. Eine neue Basis aktualisiert keinen laufenden Container. Prüfen Sie die Anwendungsabhängigkeiten separat.

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Weitere Studien
### Docker-Dokumentation
[Docker](https://www.docker.com/) ist eine Open-Source-Plattform für die Erstellung, den Versand und die Ausführung von Anwendungen in Containern. Die Docker-Dokumentationswebsite bietet detaillierte Informationen zur Installation, Konfiguration und Verwendung von Docker für eine Vielzahl von Betriebssystemen und Anwendungsfällen. Die Website enthält auch Informationen über Docker-APIs, Docker-CLI-Befehle und Tipps zur Fehlerbehebung.

Einige nützliche Abschnitte der Docker-Dokumentation umfassen:

- [Mit Docker starten](https://docs.docker.com/get-started/)
- [Docker-CLI-Referenz](https://docs.docker.com/engine/reference/commandline/cli/)
- [Docker-API-Referenz](https://docs.docker.com/engine/api/v1.41/)
- [Docker-Compose-Referenz](https://docs.docker.com/compose/compose-file/)
- [Dockerfile-Referenz](https://docs.docker.com/engine/reference/builder/)

Die Docker-Dokumentation ist eine großartige Ressource, um die Verwendung von Docker zu erlernen und Probleme zu beheben, auf die Sie stoßen könnten.

### Docker Hub
[Docker Hub](https://hub.docker.com/) ist ein Cloud-basiertes Repository, mit dem Sie Docker-Images speichern, freigeben und verwalten können. Docker Hub umfasst öffentliche und private Repositories sowie automatisierte Builds und Workflows. Sie können Docker Hub verwenden, um Ihre eigenen Docker-Images zu speichern und um vorgefertigte Images für beliebte Softwareanwendungen und Tools zu finden.

Einige nützliche Funktionen von Docker Hub sind:

- [Docker-Images suchen](https://hub.docker.com/search?type=image)
- [Docker-Images in Repositories speichern und verwalten](https://hub.docker.com/repositories)
- Die automatischen Builds von Docker Hub sind veraltet und werden am 1. April 2027 eingestellt. Eine unterstützte Alternative finden Sie im [Migrationsleitfaden](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/).

Docker Hub ist ein unverzichtbares Tool für die Arbeit mit Docker und kann Ihnen viel Zeit und Mühe bei der Verwaltung und Freigabe von Docker-Images ersparen.

## Fazit

Docker ist ein leistungsstarkes Tool, mit dem Sie Ihre Anwendungen portabler, effizienter und einfacher bereitstellen können. Wenn Sie diese bewährten Verfahren und Tipps befolgen, können Sie Docker-Container erstellen, die sicher, einfach zu verwenden und schnell zu implementieren sind. Unabhängig davon, ob Sie eine neue Anwendung erstellen oder eine bestehende Anwendung auf Docker migrieren, werden Ihnen diese Schritte den Einstieg in die Erstellung von Docker-Containern erleichtern.

