---
title: "Efficiënte en veilige Docker-containers bouwen: Een gids voor beginners"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "Bouw en test een nginx-container met Docker. Publiceer een lokale poort, controleer HTTP en ruim de testonderdelen op."
tags: ["docker", "containers", "containerisatie", "devops", "inzet", "draagbaarheid", "efficiëntie", "beveiliging", "beste praktijken", "Dockerfile", "basisbeelden", "omgevingsvariabelen", "volumekoppelingen", "root-gebruiker", "actuele beelden", "softwareontwikkeling", "containerbeelden", "Docker Hub", "container orkestratie", "Kubernetes"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "Een 3D-geanimeerde afbeelding van een veilige, goed georganiseerde container met het Docker-logo erop, omringd door verschillende gereedschappen en apparatuur die te maken hebben met software engineering en DevOps."
coverCaption: ""
---

**Hoe bouw je Docker Containers**

Docker is een krachtig hulpmiddel dat kan worden gebruikt om draagbare en gemakkelijk inzetbare toepassingen te maken. In deze gids behandelen we de basisstappen voor het maken en bouwen van Docker-containers. We bespreken ook enkele beproefde werkwijzen en tips om ervoor te zorgen dat uw Docker-containers efficiënt, veilig en gebruiksvriendelijk zijn.

## Docker begrijpen

Voordat we beginnen met het bouwen van Docker-containers, is het belangrijk om te begrijpen wat Docker is en hoe het werkt.

Docker-images bevatten code en afhankelijkheden voor een geschikt besturingssysteem en een passende processorarchitectuur. Een container draait vanuit een image. Linux-containers delen een Linux-kernel. Controleer koppelingen en rechten voordat je start.

Containers zijn licht en gemakkelijk te implementeren, waardoor ze een populaire keuze zijn voor het bouwen en implementeren van toepassingen. Met Docker kunt u containers maken, beheren en uitvoeren met een eenvoudige opdrachtregelinterface.

## Een Docker Image bouwen

Hier zijn de basisstappen om een Docker image te maken:

1. **Maak een Dockerfile**
2. **Bouw de image**
3. **Run de container**

Gebruik lokale Docker Engine 28 of nieuwer, of actuele Docker Desktop in Linux-containermodus. Gebruik op Windows een WSL-terminal met Docker-integratie. Je hebt internet, Bash of Zsh en curl nodig.

### Stap 1: Maak een Dockerfile aan

Controleer of Docker een client en server meldt. Maak een lege map of kies een andere naam als deze al bestaat. Sla de pagina op als `index.html` en het bouwrecept als `Dockerfile` in die map.

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="nl">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>De nginx-test draait.</p>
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

Laten we deze Dockerfile uit elkaar halen:

- `FROM ubuntu:24.04`.
- `RUN` werkt de pakketlijst bij en installeert de nginx webserver.
- `COPY index.html /var/www/html/` kopieert het index.html bestand naar de web root van de container.
- `EXPOSE 80`. Deze instructie documenteert containerpoort 80. Ze publiceert de poort niet op de host. Zie de [Dockerfile-referentie](https://docs.docker.com/reference/dockerfile/#expose).
- `CMD ["nginx", "-g", "daemon off;"]` start de nginx server en draait deze op de voorgrond.

### Stap 2: Bouw de afbeelding

Bouw vanuit de map met beide bestanden. De punt kiest de huidige map, `-t` geeft het image een naam en `--pull` controleert op het actuele basis-image.

```bash
docker build --pull -t sos-nginx-lab:local .
```

### Stap 3: starten, controleren en opruimen

Start de container en stuur een HTTP-verzoek. `--pull=never` vereist het lokale image. Verwacht HTTP 200 en de opgeslagen pagina. Met standaardnetwerkinstellingen publiceert dit de poort op het IPv4-loopbackadres. Zie de [Docker-referentie over poortpublicatie](https://docs.docker.com/engine/network/port-publishing/) voor oudere versies.

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

Is poort 8080 bezet, kies dan een vrije hostpoort en pas de URL aan. Laadt de pagina niet, bekijk dan `docker logs sos-nginx-lab`. Stop en verwijder na afloop de container en verwijder het test-image.

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## Beste Praktijken

Nu je weet hoe je Docker-containers bouwt, laten we enkele beproefde werkwijzen doornemen om ervoor te zorgen dat je Docker-containers efficiënt, veilig en gemakkelijk te gebruiken zijn.

### Gebruik kleine basisafbeeldingen

Om uw Docker containers klein en snel te implementeren te houden, gebruikt u best kleine base images die enkel de afhankelijkheden bevatten die uw applicatie nodig heeft. Bijvoorbeeld, in plaats van een volledig besturingssysteem zoals Ubuntu of CentOS te gebruiken, kunt u een kleiner image zoals Alpine Linux of BusyBox gebruiken.

### Lagen minimaliseren

Ververs de pakketindex en installeer het pakket in één RUN-instructie om een verouderde index uit de cache te vermijden.

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
vs
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### Omgevingsvariabelen gebruiken

Gebruik omgevingsvariabelen voor niet-geheime instellingen zoals de poort die de toepassing leest. De drie Node.js-fragmenten gaan uit van een Yarn Classic-lockbestand en een startscript.

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# De werkmap instellen
WORKDIR /app

# package.json en yarn.lock naar de container kopiëren
COPY package.json yarn.lock ./

# Afhankelijkheden installeren
RUN yarn install --frozen-lockfile

# Applicatiecode naar de container kopiëren
COPY . .

# De applicatiepoort beschikbaar maken
ENV PORT=3000
EXPOSE 3000

# De applicatie starten
CMD ["yarn", "start"]
```

### Volumekoppelingen gebruiken

Volume mounts zijn een manier om gegevens te delen tussen uw hostsysteem en uw Docker-container. Dit maakt het gemakkelijker om gegevens te beheren en vermindert de grootte van je Docker-container. U kunt bijvoorbeeld een volume mount gebruiken om een databasebestand te delen tussen uw hostsysteem en uw container.

Ex:
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# De werkmap instellen
WORKDIR /app

# De bestanden package.json en yarn.lock naar de container kopiëren
COPY package.json yarn.lock ./

# Afhankelijkheden installeren
RUN yarn install --frozen-lockfile

# Overige applicatiecode naar de container kopiëren
COPY . .

# De applicatiepoort beschikbaar maken
ENV PORT=3000
EXPOSE 3000

# De applicatie starten
CMD ["yarn", "start"]

# Een volume koppelen voor applicatiegegevens
VOLUME ["/app/data"]
```

### Vermijd rennen als root

Maak eerst een gebruiker zonder rootrechten aan als het image er geen heeft. Selecteer die met USER. De nginx-test gebruikt de pakketinstellingen. Voer toepassingen buiten de test zonder rootrechten uit.

```Dockerfile
FROM node:22-bookworm

# Een gebruiker maken om de container uit te voeren
RUN useradd --user-group --create-home --shell /bin/false app

# De werkmap wijzigen naar de thuismap van de app-gebruiker
WORKDIR /home/app

# Afhankelijkheden installeren als app-gebruiker
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# Applicatiecode kopiëren als app-gebruiker
COPY --chown=app:app . .

# De poort beschikbaar maken
ENV PORT=3000
EXPOSE 3000

# De applicatie starten als app-gebruiker
CMD ["yarn", "start"]
```

### Afbeeldingen actueel houden

Bouw opnieuw met een onderhouden basis en actuele pakketindexen. Test het nieuwe image en vervang de oude container. Een bijgewerkte basis wijzigt geen draaiende container. Controleer de afhankelijkheden van de toepassing afzonderlijk.

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Verder leren
### Docker Documentatie
[Docker](https://www.docker.com/) is een open-source platform voor het bouwen, verschepen en draaien van applicaties in containers. De Docker-documentatiewebsite biedt gedetailleerde informatie over de installatie, configuratie en het gebruik van Docker voor verschillende besturingssystemen en gebruikssituaties. De website bevat ook informatie over Docker API's, Docker CLI-commando's en tips voor probleemoplossing.

Enkele nuttige secties van de Docker-documentatie zijn:

- [Aan de slag met Docker](https://docs.docker.com/get-started/)
- [Docker CLI-referentie](https://docs.docker.com/engine/reference/commandline/cli/)
- [Docker API-referentie](https://docs.docker.com/engine/api/v1.41/)
- [Docker Compose-referentie](https://docs.docker.com/compose/compose-file/)
- [Dockerfile-referentie](https://docs.docker.com/engine/reference/builder/)

De Docker-documentatie is een geweldige bron om te leren hoe Docker te gebruiken en om problemen op te lossen die u kunt tegenkomen.

### Docker Hub
[Docker Hub](https://hub.docker.com/) is een cloud-gebaseerde repository waarmee u Docker-images kunt opslaan, delen en beheren. Docker Hub bevat publieke en private repositories, evenals geautomatiseerde builds en workflows. U kunt Docker Hub gebruiken om uw eigen Docker-images op te slaan, maar ook om vooraf gebouwde images te vinden voor populaire softwaretoepassingen en tools.

Enkele nuttige functies van Docker Hub zijn:

- [Docker-images zoeken](https://hub.docker.com/search?type=image)
- [Docker-images in repositories opslaan en beheren](https://hub.docker.com/repositories)
- De automatische builds van Docker Hub zijn verouderd en stoppen op 1 april 2027. Zie de [migratiehandleiding](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/) voor een ondersteund bouwproces.

Docker Hub is een essentieel hulpmiddel voor het werken met Docker, en het kan u veel tijd en moeite besparen bij het beheren en delen van Docker-images.


## Conclusie

Docker is een krachtig hulpmiddel dat kan helpen uw toepassingen draagbaarder, efficiënter en gemakkelijker te implementeren te maken. Door deze beproefde werkwijzen en tips te volgen, kunt u Docker-containers maken die veilig, gebruiksvriendelijk en snel te implementeren zijn. Of u nu een nieuwe applicatie bouwt of een bestaande naar Docker migreert, deze stappen helpen u op weg met het bouwen van Docker-containers.

