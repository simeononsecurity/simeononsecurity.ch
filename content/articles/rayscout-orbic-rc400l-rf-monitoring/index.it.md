---
title: "RayScout su Orbic RC400L: monitoraggio Wi-Fi e cellulare"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Scopri come RayScout combina le osservazioni Wi-Fi e cellulari di Orbic RC400L con gli avvisi di EFF Rayhunter."
genre: ["Sicurezza wireless", "Privacy", "Diagnostica di rete"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "monitoraggio Wi-Fi", "sicurezza cellulare"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "Illustrazione editoriale di un hotspot compatto accanto a trame separate di segnale Wi-Fi e cellulare."
coverCaption: ""
---
RayScout trasforma Orbic RC400L in una dashboard locale per osservare Wi-Fi e rete cellulare. Il progetto indipendente in Go di AnubisDarkwatch funziona accanto a EFF Rayhunter e acquisisce alcuni avvisi di Rayhunter. Il vantaggio principale è il contesto. Vedi l'ambiente wireless vicino e i risultati di Rayhunter nello stesso posto, poi apri Rayhunter per esaminare la registrazione cellulare originale. [Progetto RayScout](https://github.com/anubisdarkwatch/RayScout)

Se studi solo la sorveglianza cellulare, inizia con Rayhunter. Aggiungi RayScout quando le osservazioni Wi-Fi, le esportazioni con posizione o i sensori Bluetooth opzionali aiutano a rispondere a una domanda specifica. Questa panoramica riguarda RayScout versione 1.0.1, pubblicata il 2 dicembre 2026. Le funzioni descritte provengono dal codice sorgente etichettato e dalla documentazione del progetto. [RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Cosa rileva RayScout

| Ingresso | RC400L standard | Cosa aspettarsi |
| --- | --- | --- |
| Wi-Fi | Sì | Osservazioni dei punti di accesso a 2,4 e 5 GHz, con indicazioni sul produttore ricavate dai prefissi degli indirizzi MAC. |
| Rete cellulare | Sì | Informazioni sulla cella fornite dal modem e un riepilogo separato degli avvisi di Rayhunter. |
| Bluetooth Low Energy | Aggiungi un sensore | Il dispositivo complementare XIAO ESP32-S3 documentato invia osservazioni Bluetooth all'hub. |
| GPS | Aggiungi una fonte di posizione | Un telefono o un dispositivo compatibile fornisce la posizione per la registrazione geografica. |
| LoRa | Aggiungi hardware compatibile | Il ripetitore opzionale Wio-SX1262 invia avvisi via radio. |

RayScout usa gli strumenti di scansione Wi-Fi dell'hotspot e interroga periodicamente il modem per ottenere informazioni sulla cella. La scansione Wi-Fi può inviare il normale traffico di probe. Un ripetitore LoRa trasmette quando lo usi per gli avvisi. RC400L è un hotspot LTE. La capacità di RayScout di leggere campi cellulari più recenti non aggiunge una radio 5G all'Orbic. [Documentazione RayScout contrassegnata](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Manuale Orbic Speed 4G](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## Perché mantenere Rayhunter installato

**Rayhunter analizza la segnalazione cellulare propria dell'hotspot** per individuare schemi associati ai simulatori di stazioni radio base. **RayScout riepiloga alcuni risultati di Rayhunter** e li affianca alle proprie osservazioni. Apri la registrazione originale in Rayhunter quando ti servono il nome dell'euristica, l'orario o la cattura. Un cambio di cella in RayScout e un avviso di Rayhunter sono prove diverse. Nessuno dei due identifica chi gestisce un trasmettitore nelle vicinanze. [Introduzione a Rayhunter di EFF](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [Risultati di EFF dalle prime installazioni](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

Immagina che il tuo punto di accesso compaia con un secondo indirizzo radio dopo aver aggiunto un nodo mesh. RayScout ti permette di confrontare le osservazioni. Prima di considerare inattesa la nuova voce, controlla l'elenco delle radio del router. Se Rayhunter segnala un evento cellulare nello stesso momento, esaminalo e registralo separatamente. La sola coincidenza temporale non basta per collegare i due eventi.

## Leggere la dashboard e gestire le esportazioni

Sulla rete Wi-Fi privata dell'Orbic, apri **`http://192.168.1.1:8090`** per RayScout e **`http://192.168.1.1:8080`** per Rayhunter. Entrambi usano HTTP. Considera la rete Wi-Fi dell'hotspot come confine di accesso e non esporre le interfacce a reti condivise o pubbliche. Il server RayScout offre impostazioni e azioni di esportazione oltre alle osservazioni. [Documentazione della dashboard RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Guida all'interfaccia web di Rayhunter](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScout esporta in **WiGLE CSV, GeoJSON e KML**, con caricamenti facoltativi verso servizi di terze parti. Inizia con un'esportazione locale. Controlla coordinate e identificativi radio prima di condividere i dati. Una traccia raccolta vicino alle tue apparecchiature può includere reti vicine o collegare le osservazioni alla tua abitazione o a un itinerario di viaggio. [Documentazione RayScout contrassegnata](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

Per lavorare **solo in locale**, lascia vuote le credenziali di caricamento e blocca l'accesso a Internet prima di aprire **Live Map & Radar (mappa live e radar)**. La scheda apre per impostazione predefinita Street Map (mappa stradale) e richiede riquadri cartografici esterni quando è disponibile una posizione. La vista radar RSSI funziona offline. [Sorgente della mappa e del radar RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## Scegli il prossimo passo

Inizia con la [guida all'installazione di RayScout](/articles/install-rayscout-orbic-rc400l/) per avviare una dashboard simulata o aggiungere l'hub a un RC400L già amministrato. Consulta il [laboratorio privacy Orbic con tre dashboard](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) per capire il ruolo di DagShell e l'ordine in cui verificare ogni servizio. Il [confronto dei dispositivi Rayhunter](/articles/rayhunter-device-comparison-2026-complete-review/) illustra le scelte hardware. L'[analisi di sicurezza di Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) spiega come esaminare le registrazioni.

**Informativa del negozio.** Per un Orbic già preparato, consulta l'[offerta STS Collective con firmware selezionabile](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Cerca RayScout nelle offerte con l'opzione DagShell e conferma la scelta del firmware prima dell'ordine. Usa **SIMEONONSECURITY** per ottenere fino al 20% di sconto sugli articoli idonei.
