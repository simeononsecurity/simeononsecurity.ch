---
title: "Come eseguire Honeygain con Docker"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Esegui Honeygain con Docker. Controlla i limiti dei dispositivi, verifica la registrazione e interrompi la condivisione."
tags: ["Honeygain", "Docker", "condivisione della connessione Internet", "IP residenziale", "larghezza di banda"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "Illustrazione di una persona che collega un router Internet a una pila di denaro."
coverCaption: ""
---

Honeygain condivide la tua connessione Internet con i suoi clienti e accredita sul tuo account un compenso per il traffico idoneo. I guadagni variano in base alla domanda nella tua zona. Usa l’immagine Docker ufficiale per avviare un contenitore, verificare la registrazione del dispositivo e interrompere la condivisione quando vuoi. [Perché i guadagni su Honeygain variano](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "installare-honey-gain-guadagna-in-modo-passivo-condividendo-il-tuo-internet" "istruzioni-alternative-per-raspberry-pi" >}}

## Piattaforme supportate e limiti dei dispositivi

L’immagine ufficiale di Honeygain esegue contenitori Linux. Il tag `latest` elenca `linux/amd64`, `linux/386`, `linux/arm64` e `linux/arm/v7`. Controlla l’architettura dell’host Docker prima di scaricare l’immagine. Su Windows o macOS usa Docker Desktop con contenitori Linux. Su Raspberry Pi controlla sia la scheda sia l’architettura del sistema operativo installato. [Immagine ufficiale](https://hub.docker.com/r/honeygain/honeygain) · [Tag delle immagini pubblicate](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain consente **un solo dispositivo attivo in condivisione per indirizzo IP pubblico** e **fino a 10 dispositivi in condivisione contemporaneamente per account**. Contenitori e app sulla stessa connessione rientrano nello stesso limite. Usa Honeygain solo su una connessione che hai il permesso di condividere. [Limiti dei dispositivi Honeygain](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "creare-un-account-honey-gain" >}}

## Crea un account Honeygain

Crea un account se ti serve. Il contenitore richiede l’indirizzo email dell’account e una password Honeygain. Se ti sei registrato con Google o Facebook, imposta prima una password con la procedura di reimpostazione di Honeygain. [Registrati tramite il nostro link di invito](https://r.honeygain.me/HONEY9149D) · [Istruzioni per reimpostare la password di Honeygain](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Installa Docker

Installa Docker Engine su Linux o Docker Desktop su un host Windows o macOS compatibile. Scarica l’immagine e leggi le condizioni d’uso prima di accettarle. [Istruzioni per installare Docker](https://docs.docker.com/get-started/get-docker/) · [Configurazione di Honeygain in Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "installare-il-contenitore-docker" "installare-docker" "video-tutorial" >}}

## Avvia il contenitore

Se accetti le condizioni, esegui il blocco seguente in Bash. Sostituisci `ACCOUNT_EMAIL` con il tuo indirizzo email e `DEVICE_NAME` con un nome univoco tra i dispositivi del tuo account. Digita la password di Honeygain quando Bash te la chiede senza mostrare i caratteri. Il contenitore dell’esempio resta in esecuzione in background e non si riavvia automaticamente.

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

Con l’inserimento nascosto, la password non compare nel comando che digiti. Docker salva comunque gli argomenti dell’applicazione nella configurazione del contenitore. Chi dispone dell’accesso per ispezionare questo contenitore con Docker ha accesso agli argomenti. Usa una password riservata a Honeygain e un host Docker fidato. Non inserire credenziali o output di ispezione non oscurato in script, schermate o richieste di assistenza. [Documentazione di Docker sull’ispezione](https://docs.docker.com/engine/cli/formatting/)

## Verifica la registrazione del dispositivo

```bash
docker ps --filter 'name=^/honeygain$'
```

Controlla che lo stato sia `Up` (in esecuzione). Accedi al pannello di Honeygain e cerca nell’elenco dei dispositivi il nome che hai indicato per `DEVICE_NAME`. Un contenitore Docker in esecuzione non basta a confermare la registrazione. Se il dispositivo manca, controlla in locale i log del contenitore per individuare errori di accesso o di rete. Se Honeygain segnala `Network overused` (rete già in uso), arresta l’altro dispositivo Honeygain che condivide lo stesso IP pubblico prima di riprovare. [Pannello di Honeygain](https://dashboard.honeygain.com/) · [Assistenza per l’errore di rete già in uso](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "conclusione" >}}

## Interrompi la condivisione

Arresta il contenitore e ripeti il controllo dello stato qui sopra. Nell’elenco dei contenitori in esecuzione non dovrebbe comparire alcuna riga per Honeygain.

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

Se non ti serve più questa configurazione, rimuovi il contenitore arrestato per eliminare la configurazione salvata. Honeygain rimuove i dispositivi inattivi dal pannello dopo 14 giorni. [Gestione di Honeygain in Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [Regole per la rimozione dei dispositivi](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[Come proteggere le applicazioni di condivisione della connessione Internet](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
