---
title: "Crear contenidors Docker eficients i segurs"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "Construeix i prova un contenidor nginx amb Docker. Publica un port local, comprova la resposta HTTP i elimina els recursos de prova."
tags: ["Docker", "contenidors", "contenidorització", "DevOps", "desplegament", "portabilitat", "eficiència", "seguretat", "bones pràctiques", "Dockerfile", "imatges base", "variables d'entorn", "muntatges de volums", "usuari root", "imatges actualitzades", "desenvolupament de programari", "imatges de contenidor", "Docker Hub", "orquestració de contenidors", "Kubernetes"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "Imatge animada en 3D d'un contenidor segur i ben organitzat amb el logotip de Docker, envoltat de diverses eines i equips relacionats amb l'enginyeria de programari i DevOps."
coverCaption: ""
---

**Com crear contenidors Docker**

Docker és una eina potent que permet crear aplicacions portables i fàcils de desplegar. En aquesta guia explicarem els passos bàsics per crear i construir contenidors Docker. També repassarem bones pràctiques i consells perquè els contenidors Docker siguin eficients, segurs i fàcils d'utilitzar.

## Entendre Docker

Abans de començar a construir contenidors Docker, és important entendre què és Docker i com funciona.

Les imatges Docker empaqueten codi i dependències per a un sistema operatiu i una arquitectura compatibles. El contenidor s'executa a partir d'una imatge. Els contenidors Linux comparteixen un nucli Linux. Revisa els muntatges i privilegis abans de l'execució.

Els contenidors són lleugers i fàcils de desplegar, per això són una opció popular per crear i desplegar aplicacions. Amb Docker, pots crear, gestionar i executar contenidors amb una interfície de línia d'ordres senzilla.

## Construir una imatge Docker

Aquests són els passos bàsics per crear una imatge Docker:

1. **Crea un Dockerfile**
2. **Construeix la imatge**
3. **Executa el contenidor**

Fes servir Docker Engine local 28 o posterior, o Docker Desktop actualitzat en mode de contenidors Linux. Al Windows, obre un terminal WSL amb la integració Docker. Cal Internet, Bash o Zsh i curl.

### Pas 1: Crea un Dockerfile

Comprova que Docker mostra un client i un servidor. Crea un directori buit o tria un nom nou si ja existeix. Desa la pàgina com a `index.html` i la recepta com a `Dockerfile` dins del directori.

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="ca">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>La prova de nginx funciona.</p>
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

Desglossem aquest Dockerfile:

- `FROM ubuntu:24.04`.
- `RUN` actualitza la llista de paquets i instal·la el servidor web nginx.
- `COPY index.html /var/www/html/` copia el fitxer index.html a l'arrel web del contenidor.
- `EXPOSE 80`. Aquesta instrucció documenta el port 80 del contenidor. No publica el port a l'amfitrió. Consulta la [referència del Dockerfile](https://docs.docker.com/reference/dockerfile/#expose).
- `CMD ["nginx", "-g", "daemon off;"]` inicia el servidor nginx i l'executa en primer pla.

### Pas 2: Construeix la imatge

Construeix des del directori amb els dos fitxers. El punt indica el directori actual, `-t` dona nom a la imatge i `--pull` comprova la versió actual de la imatge base.

```bash
docker build --pull -t sos-nginx-lab:local .
```

### Pas 3: executar, verificar i netejar

Inicia el contenidor i envia una petició HTTP. `--pull=never` requereix la imatge local. Hauries d'obtenir HTTP 200 i la pàgina desada. Amb la configuració de xarxa predeterminada, el port es publica al bucle local IPv4. Consulta la [referència de Docker sobre la publicació de ports](https://docs.docker.com/engine/network/port-publishing/) per a versions anteriors.

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

Si el port 8080 està ocupat, tria'n un de lliure i canvia l'URL. Si la pàgina no es carrega, consulta `docker logs sos-nginx-lab`. En acabar, atura i elimina el contenidor i elimina la imatge de prova.

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## Bones pràctiques

Ara que saps com construir contenidors Docker, repassem algunes bones pràctiques perquè siguin eficients, segurs i fàcils d'utilitzar.

### Utilitza imatges base petites

Per mantenir petits els contenidors Docker i desplegar-los ràpidament, és millor utilitzar imatges base petites que només incloguin les dependències que necessita l'aplicació. Per exemple, en lloc d'utilitzar un sistema operatiu complet com Ubuntu o CentOS, pots fer servir una imatge més petita com Alpine Linux o BusyBox.

### Redueix el nombre de capes

Actualitza l'índex i instal·la el paquet en una sola instrucció RUN per evitar reutilitzar un índex obsolet en memòria cau.

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
en lloc de
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### Utilitza variables d'entorn

Fes servir variables d'entorn per a opcions no secretes, com el port que llegeix l'aplicació. Els tres fragments de Node.js parteixen d'un fitxer de bloqueig Yarn Classic i un script d'arrencada.

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# Estableix el directori de treball
WORKDIR /app

# Copia package.json i yarn.lock al contenidor
COPY package.json yarn.lock ./

# Instal·la les dependències
RUN yarn install --frozen-lockfile

# Copia el codi de l'aplicació al contenidor
COPY . .

# Exposa el port de l'aplicació
ENV PORT=3000
EXPOSE 3000

# Inicia l'aplicació
CMD ["yarn", "start"]
```

### Utilitza muntatges de volums

Els muntatges de volums permeten compartir dades entre el sistema amfitrió i el contenidor Docker. Això facilita la gestió de les dades i redueix la mida del contenidor Docker. Per exemple, pots muntar un volum per compartir un fitxer de base de dades entre el sistema amfitrió i el contenidor.

Exemple:
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# Estableix el directori de treball
WORKDIR /app

# Copia els fitxers package.json i yarn.lock al contenidor
COPY package.json yarn.lock ./

# Instal·la les dependències
RUN yarn install --frozen-lockfile

# Copia la resta del codi de l'aplicació al contenidor
COPY . .

# Exposa el port de l'aplicació
ENV PORT=3000
EXPOSE 3000

# Inicia l'aplicació
CMD ["yarn", "start"]

# Munta un volum per a les dades de l'aplicació
VOLUME ["/app/data"]
```

### Evita executar-lo com a root

Si la imatge no té cap usuari sense privilegis adequat, crea'l i selecciona'l amb USER. La prova amb nginx fa servir la configuració del paquet. Fora de la prova, executa les aplicacions sense privilegis de root.

```Dockerfile
FROM node:22-bookworm

# Crea un usuari nou per executar el contenidor
RUN useradd --user-group --create-home --shell /bin/false app

# Canvia el directori de treball al directori personal de l'usuari app
WORKDIR /home/app

# Instal·la les dependències com a usuari app
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# Copia el codi de l'aplicació com a usuari app
COPY --chown=app:app . .

# Exposa el port
ENV PORT=3000
EXPOSE 3000

# Inicia l'aplicació com a usuari app
CMD ["yarn", "start"]
```

### Mantén les imatges actualitzades

Reconstrueix la imatge amb una base mantinguda i índexs de paquets actuals. Prova la imatge nova i substitueix el contenidor antic. Actualitzar la base no modifica un contenidor en execució. Revisa les dependències de l'aplicació per separat.

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Continua aprenent
### Documentació de Docker
[Docker](https://www.docker.com/) és una plataforma de codi obert per construir, distribuir i executar aplicacions en contenidors. El lloc web de documentació de Docker ofereix informació detallada sobre com instal·lar, configurar i utilitzar Docker en diversos sistemes operatius i casos d'ús. També inclou informació sobre les API de Docker, les ordres del Docker CLI i consells per resoldre problemes.

Aquestes són algunes seccions útils de la documentació de Docker:

- [Comença amb Docker](https://docs.docker.com/get-started/)
- [Referència del Docker CLI](https://docs.docker.com/engine/reference/commandline/cli/)
- [Referència de l'API de Docker](https://docs.docker.com/engine/api/v1.41/)
- [Referència de Docker Compose](https://docs.docker.com/compose/compose-file/)
- [Referència de Dockerfile](https://docs.docker.com/engine/reference/builder/)

La documentació de Docker és un bon recurs per aprendre a utilitzar Docker i resoldre els problemes que puguis trobar.

### Docker Hub

[Docker Hub](https://hub.docker.com/) és un repositori al núvol que permet emmagatzemar, compartir i gestionar imatges Docker. Inclou repositoris públics i privats, així com compilacions automatitzades i fluxos de treball. Pots utilitzar Docker Hub per desar les teves imatges Docker i també per trobar imatges ja construïdes per a aplicacions i eines de programari populars.

Algunes funcions útils de Docker Hub són:

- [Cerca imatges Docker](https://hub.docker.com/search?type=image)
- [Emmagatzema i gestiona imatges en repositoris](https://hub.docker.com/repositories)
- La funció de compilació automàtica de Docker Hub està obsoleta i es retirarà l'1 d'abril de 2027. Consulta la [guia de migració](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/) per trobar un flux de compilació compatible.

Docker Hub és una eina essencial per treballar amb Docker i pot estalviar molt de temps i esforç en gestionar i compartir imatges.

## Conclusió

Docker és una eina potent que pot fer que les aplicacions siguin més portables, eficients i fàcils de desplegar. Si segueixes aquestes bones pràctiques i consells, pots crear contenidors Docker segurs, fàcils d'utilitzar i ràpids de desplegar. Tant si crees una aplicació nova com si migres una d'existent a Docker, aquests passos t'ajudaran a començar a construir contenidors Docker.
