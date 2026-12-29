---
title: "Crearea unor containere Docker eficiente și sigure"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "Construiește și testează un container nginx cu Docker. Publică un port local, verifică răspunsul HTTP și șterge resursele de test."
tags: ["Docker", "containere", "containerizare", "DevOps", "implementare", "portabilitate", "eficiență", "securitate", "bune practici", "Dockerfile", "imagini de bază", "variabile de mediu", "montări de volume", "utilizator root", "imagini actualizate", "dezvoltare software", "imagini de container", "Docker Hub", "orchestrarea containerelor", "Kubernetes"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "Imagine animată 3D a unui container sigur și bine organizat, cu sigla Docker, înconjurat de diverse instrumente și echipamente folosite în ingineria software și DevOps."
coverCaption: ""
---

**Cum să creezi containere Docker**

Docker este un instrument puternic cu care poți crea aplicații portabile și ușor de implementat. În acest ghid vom prezenta pașii de bază pentru crearea și construirea containerelor Docker. Vom trece în revistă și câteva bune practici și sfaturi pentru ca acestea să fie eficiente, sigure și ușor de utilizat.

## Înțelegerea Docker

Înainte de a începe să construiești containere Docker, este important să înțelegi ce este Docker și cum funcționează.

Imaginile Docker includ codul și dependențele pentru un sistem de operare și o arhitectură compatibile. Un container pornește dintr-o imagine. Containerele Linux folosesc un nucleu Linux comun. Verifică montările și privilegiile înainte de pornire.

Containerele sunt ușoare și ușor de implementat, ceea ce le face o alegere populară pentru construirea și implementarea aplicațiilor. Cu Docker, poți crea, gestiona și rula containere printr-o interfață simplă de linie de comandă.

## Construirea unei imagini Docker

Iată pașii de bază pentru crearea unei imagini Docker:

1. **Creează un Dockerfile**
2. **Construiește imaginea**
3. **Rulează containerul**

Folosește Docker Engine local versiunea 28 sau mai nouă ori un Docker Desktop actual în modul containere Linux. În Windows, deschide un terminal WSL cu integrare Docker. Ai nevoie de internet, Bash sau Zsh și curl.

### Pasul 1: Creează un Dockerfile

Verifică dacă Docker afișează un client și un server. Creează un director gol sau alege alt nume dacă există deja. Salvează pagina ca `index.html` și rețeta ca `Dockerfile` în acel director.

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="ro">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>Testul nginx funcționează.</p>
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

Să analizăm acest Dockerfile:

- `FROM ubuntu:24.04`.
- `RUN` actualizează lista de pachete și instalează serverul web nginx.
- `COPY index.html /var/www/html/` copiază fișierul index.html în rădăcina web a containerului.
- `EXPOSE 80`. Instrucțiunea documentează portul 80 al containerului. Nu îl publică pe gazdă. Consultă [referința Dockerfile](https://docs.docker.com/reference/dockerfile/#expose).
- `CMD ["nginx", "-g", "daemon off;"]` pornește serverul nginx și îl rulează în prim-plan.

### Pasul 2: Construiește imaginea

Construiește din directorul cu ambele fișiere. Punctul selectează directorul curent, `-t` denumește imaginea, iar `--pull` verifică imaginea de bază actuală.

```bash
docker build --pull -t sos-nginx-lab:local .
```

### Pasul 3: Pornește, verifică și curăță

Pornește containerul și trimite o cerere HTTP. `--pull=never` necesită imaginea locală. Așteaptă HTTP 200 și pagina salvată. Cu rețeaua implicită, portul este publicat pe adresa IPv4 de buclă locală. Vezi [referința Docker despre publicarea porturilor](https://docs.docker.com/engine/network/port-publishing/) pentru versiunile mai vechi.

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

Dacă portul 8080 este ocupat, alege un port liber pe gazdă și adaptează adresa URL. Dacă pagina nu se încarcă, verifică `docker logs sos-nginx-lab`. Oprește și șterge containerul și imaginea de test la final.

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## Bune practici

Acum că știi cum să construiești containere Docker, să trecem în revistă câteva bune practici pentru a le menține eficiente, sigure și ușor de utilizat.

### Folosește imagini de bază mici

Pentru a menține containerele Docker mici și a le implementa rapid, este mai bine să folosești imagini de bază mici, care conțin doar dependențele de care are nevoie aplicația. De exemplu, în locul unui sistem de operare complet precum Ubuntu sau CentOS, poți folosi o imagine mai mică, precum Alpine Linux sau BusyBox.

### Minimizează numărul de straturi

Actualizează indexul și instalează pachetul într-o singură instrucțiune RUN pentru a evita reutilizarea unui index învechit din cache.

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
în loc de
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### Folosește variabile de mediu

Folosește variabile de mediu pentru setări care nu sunt secrete, cum ar fi portul aplicației. Cele trei fragmente Node.js presupun un fișier de blocare Yarn Classic și un script de pornire.

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# Setează directorul de lucru
WORKDIR /app

# Copiază package.json și yarn.lock în container
COPY package.json yarn.lock ./

# Instalează dependențele
RUN yarn install --frozen-lockfile

# Copiază codul aplicației în container
COPY . .

# Expune portul aplicației
ENV PORT=3000
EXPOSE 3000

# Pornește aplicația
CMD ["yarn", "start"]
```

### Folosește montări de volume

Montările de volume permit partajarea datelor între sistemul gazdă și containerul Docker. Acest lucru facilitează gestionarea datelor și reduce dimensiunea containerului Docker. De exemplu, poți monta un volum pentru a partaja un fișier de bază de date între sistemul gazdă și container.

Exemplu:
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# Setează directorul de lucru
WORKDIR /app

# Copiază fișierele package.json și yarn.lock în container
COPY package.json yarn.lock ./

# Instalează dependențele
RUN yarn install --frozen-lockfile

# Copiază restul codului aplicației în container
COPY . .

# Expune portul aplicației
ENV PORT=3000
EXPOSE 3000

# Pornește aplicația
CMD ["yarn", "start"]

# Montează un volum pentru datele aplicației
VOLUME ["/app/data"]
```

### Evită rularea ca root

Dacă imaginea nu include un utilizator fără drepturi de root, creează unul și selectează-l cu USER. Testul nginx folosește setările pachetului. Configurează aplicațiile din afara testului să ruleze fără drepturi de root.

```Dockerfile
FROM node:22-bookworm

# Creează un utilizator nou pentru rularea containerului
RUN useradd --user-group --create-home --shell /bin/false app

# Schimbă directorul de lucru cu directorul personal al utilizatorului app
WORKDIR /home/app

# Instalează dependențele ca utilizatorul app
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# Copiază codul aplicației ca utilizatorul app
COPY --chown=app:app . .

# Expune portul
ENV PORT=3000
EXPOSE 3000

# Pornește aplicația ca utilizatorul app
CMD ["yarn", "start"]
```

### Menține imaginile actualizate

Reconstruiește folosind o bază întreținută și indici actuali. Testează imaginea și înlocuiește containerul vechi. Actualizarea bazei nu actualizează un container aflat în execuție. Verifică separat dependențele aplicației.

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Continuă să înveți
### Documentația Docker
[Docker](https://www.docker.com/) este o platformă open-source pentru construirea, distribuirea și rularea aplicațiilor în containere. Site-ul documentației Docker oferă informații detaliate despre instalarea, configurarea și utilizarea Docker pe diverse sisteme de operare și în diferite scenarii. Site-ul include și informații despre API-urile Docker, comenzile Docker CLI și sfaturi pentru depanare.

Câteva secțiuni utile din documentația Docker:

- [Începe să folosești Docker](https://docs.docker.com/get-started/)
- [Referință Docker CLI](https://docs.docker.com/engine/reference/commandline/cli/)
- [Referință Docker API](https://docs.docker.com/engine/api/v1.41/)
- [Referință Docker Compose](https://docs.docker.com/compose/compose-file/)
- [Referință Dockerfile](https://docs.docker.com/engine/reference/builder/)

Documentația Docker este o resursă excelentă pentru a învăța să folosești Docker și pentru a depana problemele întâmpinate.

### Docker Hub

[Docker Hub](https://hub.docker.com/) este un depozit bazat pe cloud, care îți permite să stochezi, să partajezi și să gestionezi imagini Docker. Include depozite publice și private, precum și compilări și fluxuri de lucru automatizate. Poți folosi Docker Hub pentru a stoca propriile imagini Docker și pentru a găsi imagini precompilate pentru aplicații și instrumente software populare.

Câteva funcții utile ale Docker Hub:

- [Caută imagini Docker](https://hub.docker.com/search?type=image)
- [Stochează și gestionează imagini în depozite](https://hub.docker.com/repositories)
- Funcția de construire automată din Docker Hub este învechită și va fi retrasă la 1 aprilie 2027. Consultă [ghidul de migrare](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/) pentru un flux de construire acceptat.

Docker Hub este un instrument esențial pentru lucrul cu Docker și îți poate economisi mult timp și efort când gestionezi și partajezi imagini.

## Concluzie

Docker este un instrument puternic care poate face aplicațiile mai portabile, mai eficiente și mai ușor de implementat. Urmând aceste bune practici și sfaturi, poți crea containere Docker sigure, ușor de folosit și rapide de implementat. Fie că dezvolți o aplicație nouă, fie că migrezi una existentă la Docker, acești pași te vor ajuta să începi să construiești containere Docker.
