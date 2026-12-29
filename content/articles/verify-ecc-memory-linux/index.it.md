---
title: "Come verificare la memoria ECC su Linux"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Verifica se l’ECC è attivo su Linux. Controlla l’hardware, il firmware e i contatori degli errori di memoria."
genre: ["Guide hardware","Affidabilità del sistema"]
tags: ["Memoria ECC","Linux","EDAC","Errori di memoria","Laboratorio domestico"]
cover: "/img/cover/ecc-memory-linux-diagnostics.webp"
coverAlt: "Illustrazione di un modulo di memoria sopra una scheda madre scura con piste color ciano"
coverCaption: ""
---

Per verificare se la **memoria ECC** è attiva su Linux, controlla la combinazione di componenti, verifica la modalità di memoria attiva nel firmware e cerca le segnalazioni di errori di memoria sull’host. Un contatore leggibile a zero indica che il sistema non ha registrato errori di quel tipo per quel controller nel periodo di conteggio. Se mancano i contatori, la segnalazione su Linux resta da verificare.

Esegui i controlli sull’**host fisico** del tuo laboratorio domestico o sul dispositivo di archiviazione collegato alla rete (NAS). Una macchina virtuale vede l’hardware e la telemetria che il suo hypervisor mette a disposizione. La [guida alla memoria ECC](/articles/the-role-of-ecc-memory-in-mitigating-data-corruption/) spiega come la correzione degli errori protegge i dati.

## Controlla l’hardware e il firmware

Confronta con la documentazione del produttore i modelli esatti di **processore e scheda madre o NAS e i codici dei moduli di memoria installati**. Verifica il tipo di modulo supportato e quali slot devono essere occupati. Cerca una conferma esplicita del supporto ECC a livello di sistema per la combinazione di processore e memoria. L’ECC integrato nella DDR5 opera all’interno di ogni chip DRAM e lascia fuori dalla sua copertura il collegamento al controller di memoria. [Spiegazione di Kingston sull’ECC integrato nei chip DDR5](https://www.kingston.com/en/blog/pc-performance/ddr5-overview)

Nel **BIOS o UEFI**, controlla la modalità di memoria attiva se il produttore la mostra. Annota la versione del firmware e l’impostazione esatta visualizzata. Se la scheda mostra solo `Auto`, consulta la descrizione del produttore per la tua configurazione. Una voce nell’inventario non basta per stabilire l’impostazione attiva.

Usa [dmidecode](https://www.nongnu.org/dmidecode/) per leggere **SMBIOS**, l’inventario hardware fornito dal firmware. Il tipo 16 descrive l’insieme fisico della memoria. Il tipo 17 descrive i dispositivi di memoria installati. Leggi il codice del modulo in ogni slot occupato e confronta la larghezza dei dati (`Data Width`) con la larghezza totale (`Total Width`) quando entrambe sono disponibili.

```sh
sudo dmidecode --type 16
sudo dmidecode --type 17
```

Nel tipo 16, un **tipo di correzione degli errori (`Error Correction Type`)** pari a `Multi-bit ECC` indica che il firmware segnala il supporto ECC multibit per l’insieme. Una larghezza totale maggiore della larghezza dei dati è un altro indizio. Prima di trarre conclusioni, conferma la modalità configurata con dati del firmware o del driver. [Specifica SMBIOS, tipi 16 e 17](https://www.dmtf.org/sites/default/files/standards/documents/DSP0134_3.9.0.pdf)

## Leggi i dati sugli errori di memoria in Linux

In Linux, **EDAC** indica il rilevamento e la correzione degli errori. Un driver compatibile con la segnalazione degli errori espone i controller di memoria come `mc0`, `mc1` e così via. Esegui questa verifica in sola lettura in una shell POSIX come `sh`. [Documentazione EDAC di Linux](https://docs.kernel.org/driver-api/edac.html)

```sh
for mc in /sys/devices/system/edac/mc/mc[0-9]*; do
  [ -d "$mc" ] || continue
  for field in mc_name ce_count ue_count seconds_since_reset; do
    [ -r "$mc/$field" ] || continue
    printf '%s/%s ' "${mc##*/}" "$field"
    cat "$mc/$field"
  done
done
```

**`ce_count`** conta gli errori correggibili. **`ue_count`** conta gli errori non correggibili. Usa **`seconds_since_reset`** per interpretare il periodo di conteggio quando il driver espone questo campo. Se presente, `dimm_edac_mode` in una directory `dimm*` o `rank*` indica la modalità segnalata dal driver per il modulo o il rango corrispondente. [Interfaccia sysfs di EDAC in Linux](https://www.kernel.org/doc/Documentation/ABI/testing/sysfs-devices-edac)

Se il ciclo non mostra conteggi utilizzabili, controlla il **registro del kernel per l’avvio corrente**. Su un host con systemd, esegui il comando qui sotto. Sugli altri sistemi, esamina il registro del kernel con `sudo dmesg`. Cerca una segnalazione che riguardi esplicitamente la memoria. Un messaggio di inizializzazione del driver o un errore hardware generico non basta per verificare la segnalazione degli errori di memoria.

```sh
sudo journalctl -k -b --no-pager | grep -Ei 'EDAC|GHES|APEI|hardware error|ECC'
```

Su alcuni sistemi, **il firmware riceve per primo l’errore** e trasmette al sistema operativo una registrazione dell’errore. Cerca una sezione relativa alla memoria nella registrazione. Leggi l’evento nel suo contesto nel registro completo e controlla il registro di gestione dell’hardware se il sistema ne dispone. L’assenza di messaggi non conferma la consegna degli eventi. Se l’accesso al registro non riesce, annota il problema a parte. [Formato delle registrazioni di errore del firmware in Linux](https://docs.kernel.org/firmware-guide/acpi/apei/output_format.html)

## Confronta due host di laboratorio domestico

Questi **esempi illustrativi** mostrano come interpretare la stessa indicazione nell’inventario del firmware alla luce di riscontri diversi in Linux.

| Riscontro | Host A, contatori in Linux | Host B, nessun contatore utilizzabile |
| --- | --- | --- |
| Hardware | Il produttore supporta il processore, la scheda e i moduli DIMM installati | Il produttore supporta il processore, la scheda e i moduli DIMM installati |
| Firmware | SMBIOS indica `Multi-bit ECC`. Il firmware mostra la modalità ECC attiva | SMBIOS indica `Multi-bit ECC`. La modalità attiva non è disponibile |
| Linux | `mc0/ce_count 0` e `mc0/ue_count 0` | Nessun conteggio EDAC leggibile né registrazione di errori di memoria per l’avvio corrente |
| Esito da annotare | ECC attivo secondo il firmware. Contatori Linux disponibili con zero errori registrati | Supporto ECC documentato. Modalità attiva e segnalazione in Linux da verificare |

*Sull’host A, lo zero descrive l’intervallo osservato. Sull’host B, annota i riscontri mancanti e controlla il meccanismo di segnalazione documentato dal produttore.*

## Conserva la lista di controllo

- **Hardware:** Annota i modelli del processore e della scheda madre o del NAS e i codici dei moduli DIMM installati. Salva la configurazione supportata dal produttore.
- **Firmware:** Annota separatamente la versione del firmware, la modalità di memoria attiva se compare e il tipo di correzione indicato da SMBIOS.
- **Linux:** Annota la versione del kernel restituita da `uname -r`, il nome del controller, i conteggi CE e UE, il tempo trascorso dall’azzeramento dei contatori se disponibile e le eventuali voci di registro specifiche per la memoria.
- **Decisione:** Indica separatamente se l’ECC è attivo e se Linux segnala gli errori. Salva una rilevazione di riferimento con la data. Se gli errori corretti si ripetono, confronta le rilevazioni entro lo stesso intervallo di conteggio e segui le indicazioni diagnostiche del produttore.
