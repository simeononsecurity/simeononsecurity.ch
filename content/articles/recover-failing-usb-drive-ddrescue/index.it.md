---
title: "Come recuperare file da un’unità USB difettosa con GNU ddrescue"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Recupera file da un’unità USB difettosa su Linux. Riprendi la creazione di un’immagine con GNU ddrescue usando un file di mappa e verifica i file recuperati."
genre: ["Recupero dati", "Linux"]
tags: ["GNU ddrescue", "recupero di file da USB", "creazione di immagini disco", "PhotoRec"]
cover: "/img/cover/recover-failing-usb-drive-ddrescue.webp"
coverAlt: "Una chiavetta USB accanto a un’unità portatile, con una scia di luce blu tra le due."
coverCaption: ""
---

La tua unità USB restituisce errori di lettura anche se Linux mostra ancora la capacità prevista? Se l’unità rimane connessa, **crea un’immagine dell’intera unità con GNU ddrescue**. Salva l’immagine del disco (una copia dell’intero dispositivo) e il file di mappa (un registro dell’avanzamento della copia) su un’altra unità fisica.

Riprendi la copia con il file di mappa e recupera i file dall’immagine. Se perdere i file sarebbe inaccettabile, fermati e rivolgiti a un servizio professionale di recupero dati.

L’esercizio usa un’immagine di 16 MiB con due file noti. Copierai il primo MiB, riprenderai la copia con lo stesso file di mappa e verificherai i file recuperati confrontando le somme di controllo SHA-256 con quelle originali.

## Decidi se fermarti

**Fermati e contatta un servizio professionale di recupero dati** se non hai una copia di sicurezza e perdere i file sarebbe inaccettabile. Fai lo stesso se il connettore è danneggiato, l’unità si scalda più del normale, Linux indica una capacità errata o il dispositivo si disconnette ripetutamente. Scollega l’unità dopo aver interrotto la creazione dell’immagine. Evita di ricollegarla o di tentare di ripararla più volte.

Prova un primo passaggio di copia se l’unità USB resta connessa, mostra la capacità prevista e accetti il rischio di perdere i dati. Lascia l’origine smontata. Non formattare l’unità difettosa, non riparare il suo file system e non salvarci nulla. Consulta le [indicazioni di sicurezza di GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Important-advice).

## Esercitati con un’immagine di prova

Apri un terminale su Debian o Ubuntu con privilegi di amministratore per installare gli strumenti dell’esercizio. Il pacchetto si chiama `gddrescue` e il comando per creare l’immagine è `ddrescue`.

```bash
sudo apt install gddrescue dosfstools mtools
```

### Crea l’origine e registra le somme di controllo

Apri una nuova shell per l’esercizio. Dopo aver creato la directory temporanea, esegui tutti i comandi dell’esercizio con il tuo utente abituale, su file normali. Il file system FAT comincia all’inizio dell’immagine. Non serve quindi una tabella delle partizioni né montare l’immagine.

```bash
lab=$(mktemp -d) && cd "$lab" || exit 1
mkdir originals recovered
printf '123,456\n' > originals/REPORT.TXT
head -c 2097152 /dev/zero | LC_ALL=C tr '\000' 'A' > originals/SAMPLE.BIN
(cd originals && sha256sum REPORT.TXT SAMPLE.BIN) > SHA256SUMS

truncate -s 16M source.img
mkfs.fat source.img
mcopy -i source.img originals/REPORT.TXT originals/SAMPLE.BIN ::
```

### Copia il primo MiB e riprendi la copia

Il primo comando limita la copia a **1 MiB**. Con dati di prova integri, il punto di arresto è prevedibile. L’esercizio non introduce errori di lettura.

```bash
ddrescue --no-scrape --size=1MiB source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
```

L’immagine dovrebbe avere una dimensione di 1.048.576 byte. Il file di mappa registra gli intervalli copiati da ddrescue. Mantieni **gli stessi file di ingresso, uscita e mappa** e rimuovi il limite di dimensione. Ddrescue salta gli intervalli già completati e copia il resto. Consulta il [manuale di GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Algorithm).

```bash
ddrescue --no-scrape source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
cmp source.img rescue.img
```

Se le immagini coincidono, la dimensione sarà di 16.777.216 byte e `cmp` non produrrà alcun risultato a schermo. Su un’unità reale alcuni intervalli potrebbero restare illeggibili. Per considerare completa l’immagine, il totale `rescued` nella mappa deve coincidere con la dimensione dell’origine, e `non-tried`, `non-trimmed`, `non-scraped` e `bad-sector` devono essere tutti a zero. La conclusione del passaggio non offre da sola questa garanzia.

### Estrai e verifica entrambi i file

Leggi i file da `rescue.img` e scrivili nella directory separata `recovered`. Verifica lì le somme di controllo usando l’elenco ricavato dai file originali.

```bash
mcopy -i rescue.img ::REPORT.TXT recovered/REPORT.TXT
mcopy -i rescue.img ::SAMPLE.BIN recovered/SAMPLE.BIN
(cd recovered && sha256sum -c ../SHA256SUMS)
```

Nell’output in inglese, entrambe le righe dovrebbero terminare con `OK`. Se una somma non corrisponde o manca un file, la verifica non è riuscita. In un recupero reale senza somme di controllo precedenti, apri o prova i file recuperati su un supporto integro. Riuscire ad aprire un file offre meno garanzie della corrispondenza tra le somme di controllo.

## Crea un’immagine dell’unità difettosa su Linux

### Verifica l’origine e la destinazione

Identifica **l’intero dispositivo USB** dal tipo di connessione, dal modello, dal numero di serie se disponibile e dalla dimensione. Per creare l’immagine usa la voce del disco, per esempio `/dev/sdb`. Smonta tutte le partizioni montate dell’origine con il gestore dei file o con `umount`, poi verifica che l’origine e le sue partizioni non mostrino punti di montaggio.

```bash
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS
ls -l /dev/disk/by-id/
```

Usa **un’altra unità fisica** con spazio per l’intera capacità dell’unità USB e per i file recuperati. Scegli un file system che supporti un’immagine di quelle dimensioni. Sostituisci `/mnt/healthy` con il punto di montaggio effettivo della destinazione. Individua, nell’albero dei dispositivi mostrato da `lsblk`, l’origine indicata da `findmnt`.

Per esempio, se `findmnt` indica `/dev/sdc1`, controlla che `lsblk` elenchi la partizione sotto `/dev/sdc` e che l’unità USB difettosa sia un altro dispositivo, come `/dev/sdb`. Fermati se manca il punto di montaggio o se non riesci a confermare che la destinazione si trova su un’altra unità fisica.

```bash
findmnt --mountpoint /mnt/healthy
df -h /mnt/healthy
```

Assegna a `source` il collegamento verificato all’intero dispositivo sotto `/dev/disk/by-id/`, senza il suffisso di partizione. Imposta `recovery` sull’unità integra. Crea una nuova directory per ciascun dispositivo USB. Se non riesci a creare la directory o non hai la certezza sul collegamento all’origine, fermati e controlla i percorsi.

```bash
source=/dev/disk/by-id/REPLACE_WITH_VERIFIED_USB_ID
recovery=/mnt/healthy/usb-recovery
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS -- "$source"
mkdir -- "$recovery"
```

### Esegui il primo passaggio

Controlla l’ordine degli argomenti prima di confermare. L’origine va per prima, poi il file immagine e infine il file di mappa. `--no-scrape` salta la fase di lettura approfondita, così ddrescue dedica meno tempo alle zone difficili al primo passaggio.

```bash
sudo ddrescue --ask --no-scrape "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Se devi fermarti, premi **Ctrl+C** e lascia che ddrescue salvi il file di mappa e termini. Prima di riprendere, conferma di nuovo l’identità del dispositivo e lo stato di montaggio. Riesegui lo stesso comando con la stessa immagine e lo stesso file di mappa. Tieni insieme i due file durante il recupero e dopo. Consulta le [opzioni di GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Invoking-ddrescue).

### Recupera i file dall’immagine

Se il tuo strumento di recupero legge il file system dell’immagine, prova a copiare i file mantenendo intatti i nomi e le cartelle. Usa uno strumento che apra l’immagine in sola lettura. Lavora su una copia dell’immagine se intendi provare a riparare il file system.

Se il file system è illeggibile, prova **PhotoRec** sull’immagine. Su Debian o Ubuntu installa il pacchetto `testdisk` per ottenere il comando `photorec`. PhotoRec cerca le firme dei file e in genere perde i nomi originali e la struttura delle directory.

```bash
mkdir -- "$recovery/photorec-output"
photorec "$recovery/usb.img"
```

Seleziona la partizione interessata nell’immagine e scegli **Search** (Cerca). Scegli **Other** (Altro) per FAT, exFAT o NTFS. Se PhotoRec offre **Whole** (Intera partizione) per un file system danneggiato, usa l’opzione per esaminare tutta la partizione selezionata.

Seleziona `photorec-output` sull’unità integra. PhotoRec salva i file recuperati nelle cartelle `recup_dir.*`. Consulta la [guida passo passo di PhotoRec](https://www.cgsecurity.org/wiki/PhotoRec_Step_By_Step) per le schermate di selezione.

### Decidi se riprovare a leggere le zone illeggibili

Controlla i file recuperati prima di leggere di nuovo l’unità USB. Se mancano ancora file essenziali e l’unità è stabile, conferma l’identità dell’origine e lo stato di montaggio prima di tentare un passaggio aggiuntivo. Questo comando consente anche la fase di lettura approfondita. Il numero di tentativi non pone un limite alla durata.

```bash
sudo ddrescue --ask --retry-passes=1 "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Fermati se l’unità comincia a disconnettersi, si scalda o manifesta problemi di lettura più gravi. Se ddrescue recupera altri dati, ripeti l’estrazione in una nuova directory di uscita per conservare i file precedenti. Rivolgiti a un servizio professionale se i file ancora mancanti lo giustificano.

## Conserva i file recuperati e verificati

Copia i file recuperati che hai verificato in un’altra posizione su un supporto integro. Tieni insieme l’immagine e il file di mappa finché non hai controllato i file che ti servivano. Per altre piattaforme e situazioni, consulta la [panoramica degli strumenti di recupero dati](/articles/best-data-recovery-tools-recover-lost-files/).
