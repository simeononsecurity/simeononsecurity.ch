---
title: "Costruire contenitori Docker efficienti e sicuri: Una guida per principianti"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "Crea e prova un contenitore nginx con Docker. Pubblica una porta locale, verifica HTTP e rimuovi i componenti di prova."
tags: ["docker", "contenitori", "containerizzazione", "devops", "dispiegamento", "portabilità", "efficienza", "sicurezza", "migliori pratiche", "Profilo Docker", "immagini di base", "variabili d'ambiente", "montaggi del volume", "utente root", "immagini aggiornate", "sviluppo software", "immagini del contenitore", "Hub Docker", "orchestrazione dei container", "Kubernetes"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "Un'immagine animata in 3D di un container sicuro e ben organizzato con il logo Docker, circondato da vari strumenti e attrezzature legati all'ingegneria del software e a DevOps."
coverCaption: ""
---

**Come costruire i contenitori Docker**

Docker è un potente strumento che può essere utilizzato per creare applicazioni portatili e facilmente distribuibili. In questa guida verranno illustrati i passi fondamentali per creare e costruire i contenitori Docker. Verranno inoltre illustrate alcune best practice e suggerimenti per garantire che i contenitori Docker siano efficienti, sicuri e facili da usare.

## Capire Docker

Prima di iniziare a costruire i contenitori Docker, è importante capire cos'è e come funziona Docker.

Le immagini Docker includono codice e dipendenze per un sistema operativo e un'architettura compatibili. Il contenitore parte da un'immagine. I contenitori Linux condividono un kernel Linux. Verifica montaggi e privilegi prima di avviare l'immagine.

I container sono leggeri e facili da distribuire, il che li rende una scelta popolare per la creazione e la distribuzione di applicazioni. Con Docker è possibile creare, gestire ed eseguire i container con una semplice interfaccia a riga di comando.

## Creare un'immagine Docker

Ecco i passi fondamentali per creare un'immagine Docker:

1. **Creare un file Docker**
2. **Creare l'immagine**
3. **Eseguire il contenitore**

Usa Docker Engine locale dalla versione 28 o una versione attuale di Docker Desktop in modalità contenitori Linux. Su Windows usa un terminale WSL con l'integrazione Docker. Servono Internet, Bash o Zsh e curl.

### Passo 1: Creare un file Docker

Verifica che Docker mostri un client e un server. Crea una directory vuota o scegli un altro nome se esiste già. Salva la pagina come `index.html` e la ricetta come `Dockerfile` nella directory.

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="it">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>Il test nginx funziona.</p>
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

Analizziamo questo file Docker:

- `FROM ubuntu:24.04`.
- `RUN` aggiorna l'elenco dei pacchetti e installa il server web nginx.
- `COPY index.html /var/www/html/` copia il file index.html nella radice web del contenitore.
- `EXPOSE 80`. Questa istruzione documenta la porta 80 del contenitore. Non pubblica la porta sull'host. Consulta il [riferimento Dockerfile](https://docs.docker.com/reference/dockerfile/#expose).
- `CMD ["nginx", "-g", "daemon off;"]` avvia il server nginx e lo esegue in primo piano.

### Passo 2: Creare l'immagine

Crea l'immagine dalla directory con entrambi i file. Il punto indica la directory corrente, `-t` assegna un nome all'immagine e `--pull` controlla la disponibilità dell'immagine di base aggiornata.

```bash
docker build --pull -t sos-nginx-lab:local .
```

### Passo 3: Avviare, verificare e ripulire

Avvia il contenitore e invia una richiesta HTTP. `--pull=never` richiede l'immagine locale. Attendi HTTP 200 e la pagina salvata. Con la rete predefinita, la porta viene pubblicata sull'indirizzo di loopback IPv4. Consulta il [riferimento Docker sulla pubblicazione delle porte](https://docs.docker.com/engine/network/port-publishing/) per le versioni precedenti.

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

Se la porta 8080 è occupata, usa un'altra porta libera sull'host e modifica l'URL. Se la pagina non si apre, consulta `docker logs sos-nginx-lab`. Al termine arresta e rimuovi il contenitore, poi rimuovi l'immagine di prova.

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## Migliori pratiche

Ora che sapete come costruire i contenitori Docker, esaminiamo alcune best practice per garantire che i vostri contenitori Docker siano efficienti, sicuri e facili da usare.

### Usare immagini di base piccole

Per mantenere i contenitori Docker piccoli e veloci da distribuire, è meglio usare immagini di base piccole che contengano solo le dipendenze necessarie all'applicazione. Ad esempio, invece di usare un sistema operativo completo come Ubuntu o CentOS, si può usare un'immagine più piccola come Alpine Linux o BusyBox.

### Ridurre al minimo i livelli

Aggiorna l'indice e installa il pacchetto in una sola istruzione RUN per evitare di riutilizzare un indice obsoleto nella cache.

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
vs
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### Utilizzare le variabili d'ambiente

Usa le variabili d'ambiente per impostazioni non segrete, come la porta letta dall'applicazione. I tre esempi Node.js richiedono un file di blocco Yarn Classic e uno script di avvio.

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# Imposta la directory di lavoro
WORKDIR /app

# Copia package.json e yarn.lock nel container
COPY package.json yarn.lock ./

# Installa le dipendenze
RUN yarn install --frozen-lockfile

# Copia il codice dell’applicazione nel container
COPY . .

# Espone la porta dell’applicazione
ENV PORT=3000
EXPOSE 3000

# Avvia l’applicazione
CMD ["yarn", "start"]
```

### Utilizzare i montaggi di volume

I montaggi di volume sono un modo per condividere i dati tra il sistema host e il contenitore Docker. Questo facilita la gestione dei dati e riduce le dimensioni del contenitore Docker. Ad esempio, si può usare un montaggio di volume per condividere un file di database tra il sistema host e il contenitore.

Es:
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# Imposta la directory di lavoro
WORKDIR /app

# Copia i file package.json e yarn.lock nel container
COPY package.json yarn.lock ./

# Installa le dipendenze
RUN yarn install --frozen-lockfile

# Copia il resto del codice dell’applicazione nel container
COPY . .

# Espone la porta dell’applicazione
ENV PORT=3000
EXPOSE 3000

# Avvia l’applicazione
CMD ["yarn", "start"]

# Monta un volume per i dati dell’applicazione
VOLUME ["/app/data"]
```

### Evitare l'esecuzione come root

Se manca un utente senza privilegi, crealo e selezionalo con USER. La prova nginx usa le impostazioni del pacchetto. Fuori dalla prova, esegui le applicazioni senza privilegi di root.

```Dockerfile
FROM node:22-bookworm

# Crea un utente per eseguire il container
RUN useradd --user-group --create-home --shell /bin/false app

# Cambia la directory di lavoro nella home dell’utente dell’app
WORKDIR /home/app

# Installa le dipendenze come utente dell’app
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# Copia il codice come utente dell’app
COPY --chown=app:app . .

# Espone la porta
ENV PORT=3000
EXPOSE 3000

# Avvia l’applicazione come utente dell’app
CMD ["yarn", "start"]
```

### Mantenere le immagini aggiornate

Ricrea l'immagine da una base mantenuta con indici aggiornati. Prova la nuova immagine e sostituisci il vecchio contenitore. Aggiornare la base non modifica un contenitore in esecuzione. Verifica a parte le dipendenze dell'applicazione.

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Approfondisci i tuoi studi
### Documentazione Docker
[Docker](https://www.docker.com/) è una piattaforma open-source per la creazione, la spedizione e l'esecuzione di applicazioni in container. Il sito web della documentazione di Docker fornisce informazioni dettagliate su come installare, configurare e utilizzare Docker per una varietà di sistemi operativi e casi d'uso. Il sito include anche informazioni sulle API di Docker, sui comandi della CLI di Docker e suggerimenti per la risoluzione dei problemi.

Alcune sezioni utili della documentazione di Docker includono:

- [Iniziare con Docker](https://docs.docker.com/get-started/)
- [Riferimento della CLI Docker](https://docs.docker.com/engine/reference/commandline/cli/)
- [Riferimento dell’API Docker](https://docs.docker.com/engine/api/v1.41/)
- [Riferimento Docker Compose](https://docs.docker.com/compose/compose-file/)
- [Riferimento Dockerfile](https://docs.docker.com/engine/reference/builder/)

La documentazione di Docker è un'ottima risorsa per imparare a usare Docker e per risolvere i problemi che si possono incontrare.

### Hub Docker
[Docker Hub](https://hub.docker.com/) è un repository basato sul cloud che consente di archiviare, condividere e gestire immagini Docker. Docker Hub include repository pubblici e privati, nonché build e flussi di lavoro automatizzati. È possibile utilizzare Docker Hub per archiviare le proprie immagini Docker e per trovare immagini precostituite per le applicazioni e gli strumenti software più diffusi.

Alcune utili funzioni di Docker Hub includono:

- [Cercare immagini Docker](https://hub.docker.com/search?type=image)
- [Archiviare e gestire immagini Docker nei repository](https://hub.docker.com/repositories)
- La compilazione automatica di Docker Hub è deprecata e verrà ritirata il 1º aprile 2027. Consulta la [guida alla migrazione](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/) per scegliere un flusso di compilazione supportato.

Docker Hub è uno strumento essenziale per lavorare con Docker e può far risparmiare molto tempo e fatica quando si tratta di gestire e condividere immagini Docker.


## Conclusione

Docker è uno strumento potente che può aiutare a rendere le applicazioni più portatili, efficienti e facili da distribuire. Seguendo queste best practice e questi suggerimenti, è possibile creare contenitori Docker sicuri, facili da usare e veloci da distribuire. Sia che stiate costruendo una nuova applicazione o migrando una esistente a Docker, questi passaggi vi aiuteranno a iniziare a creare contenitori Docker.

