---
title: "Laboratorio privacy Orbic RC400L con Rayhunter, DagShell e RayScout"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Configura un laboratorio privacy con Orbic RC400L e prova le dashboard locali di Rayhunter, DagShell e RayScout."
genre: ["Sicurezza wireless", "Privacy", "Diagnostica di rete"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "laboratorio privacy"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "Illustrazione editoriale di un hotspot compatto al centro di tre pannelli dashboard distinti."
coverCaption: ""
---

Un Orbic RC400L riunisce tre funzioni in un hotspot LTE tascabile. **EFF Rayhunter** segnala una segnalazione cellulare insolita. **DagShell** mostra interfacce, route e stato della connessione dell'hotspot. **RayScout** aggiunge osservazioni Wi-Fi e della cella servente e riepiloga gli avvisi di Rayhunter. Su un banco privato di test di penetrazione, le tre viste aiutano a documentare le tue apparecchiature e a capire quale livello ha prodotto un risultato.

Inizia con un'unità preparata o con un accesso autorizzato già disponibile. Verifica un servizio alla volta e annota cosa funziona dopo un riavvio. Il manutentore di RayScout documenta il funzionamento insieme a Rayhunter e, facoltativamente, DagShell. La configurazione a tre strumenti descritta qui è stata confrontata con la documentazione e il codice sorgente dei progetti. Prestazioni e stabilità su una singola unità richiedono ancora una prova hardware. [Documentazione RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## Tre strumenti e tre dashboard locali

Connettiti alla rete Wi-Fi privata dell'Orbic e inserisci l'indirizzo completo, schema e porta inclusi. Gli indirizzi seguenti presuppongono il gateway predefinito dell'hotspot e la porta predefinita di ciascun servizio.

| Strumento | Dashboard | Utilizzo |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | Avvia o rivedi una registrazione cellulare, esamina le euristiche e scarica una cattura. |
| DagShell | `https://192.168.1.1:8443/` | Controlla uptime, interfacce hotspot, route e connessioni attive. |
| RayScout | `http://192.168.1.1:8090` | Visualizza osservazioni Wi-Fi e della cella servente, stato Rayhunter ed esporta una sessione locale. |

Rayhunter e RayScout pubblicano le dashboard tramite HTTP. DagShell usa HTTPS con un certificato locale. Un avviso del browser indica che il browser non ha stabilito fiducia nel certificato. Prima di fidarti della dashboard, verifica il certificato o l'autorità di certificazione nella documentazione di provisioning. Mantieni le interfacce amministrative su un collegamento di gestione privato. [Documentazione EFF dell'interfaccia web](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Accesso alla dashboard DagShell](https://github.com/dagnazty/DagShell#accessing) · [Accesso alla dashboard RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Avvia un servizio alla volta

1. **Inizia con Rayhunter.** Controlla che l'etichetta hardware riporti RC400L. Inserisci una SIM compatibile per il monitoraggio cellulare. EFF dichiara che Rayhunter non richiede un piano a pagamento. Il normale uso dell'hotspot per Internet segue requisiti separati dell'operatore. Apri Rayhunter e verifica che ci sia una registrazione con un orario plausibile. Salva una piccola cattura di riferimento. [FAQ EFF su Rayhunter](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [Assistenza Verizon per Orbic](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **Verifica DagShell su un'unità preparata o già amministrata.** Apri la dashboard HTTPS, controlla l'uptime e confronta le viste IP e di routing con la configurazione nota del banco. Consulta le note di provisioning per la build installata e il certificato. Limita la prova alla diagnostica in sola lettura. [Documentazione del progetto DagShell](https://dagnazty.github.io/DagShell/) · [Guida a DagShell e Rayhunter](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#funzionalità-complementari)
3. **Aggiungi RayScout tramite l'accesso amministrativo USB autorizzato già disponibile.** Usa la [guida di installazione RayScout](/articles/install-rayscout-orbic-rc400l/) per l'hub ARMv7 e una dashboard solo USB. Questa configurazione si apre su `http://127.0.0.1:8090` nel computer collegato. Un servizio RayScout standard associato al Wi-Fi usa l'indirizzo della tabella. Leggi [la panoramica di RayScout](/articles/rayscout-orbic-rc400l-rf-monitoring/) prima di aggiungere un sensore Bluetooth o una sorgente GPS.
4. **Riavvia e ripeti i controlli.** Verifica la pagina di amministrazione originale, la registrazione Rayhunter e lo stato DagShell. Riavvia RayScout manualmente se hai usato la guida solo USB. Una dashboard raggiungibile dimostra che il servizio web risponde. Un orario di registrazione più recente, lo stato di rete aggiornato e nuove osservazioni verificano i tre percorsi dei dati.

**Definisci con precisione l'ambito dell'installazione.** I flussi documentati dei progetti usano percorsi di accesso privilegiato a Orbic. Un'unità preconfigurata con Rayhunter e DagShell offre un riferimento per le prime due dashboard. La procedura USB di RayScout parte da un accesso amministrativo USB già attivo. Se l'unità non dispone di tale accesso, inizia dalla demo simulata.

## Verifica i servizi con un carico ridotto

Usa il tuo access point e una topologia di rete nota. In RayScout cerca un'osservazione recente di quell'access point. In DagShell controlla route e stato dell'hotspot. In Rayhunter annota l'ora della registrazione attiva e gli eventuali avvisi euristici nominati. Confronta i risultati con la configurazione nota senza cambiare impostazioni durante la prova.

**Porte diverse non isolano le radio.** RayScout interroga le interfacce AT del modem e legge Rayhunter tramite la sua interfaccia HTTP locale. Alcune interfacce del modem si sovrappongono a quelle di DagShell. Se i risultati si bloccano o diventano incoerenti, interrompi il polling aggiuntivo del modem e ricontrolla Rayhunter da solo. Confronta i risultati dopo ogni modifica e annota versioni e sintomi. [Collector cellulare RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [Configurazione dispositivo DagShell](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

Se tutte e tre le dashboard non funzionano, riapri la pagina amministrativa originale di Orbic all'indirizzo `http://192.168.1.1` e controlla Wi-Fi e gateway. Se non funziona solo una dashboard, verifica schema e porta, poi controlla che il servizio sia attivo. [Istruzioni amministrative standard di Verizon](https://www.verizon.com/support/knowledge-base-232789/)

Usa le [FAQ di compatibilità dei dispositivi Rayhunter](/articles/how-to-flash-rayhunter-devices-complete-guide/#domande-su-dispositivi-e-compatibilità) per identificare un hotspot, la [guida alla risoluzione dei problemi Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) per i problemi di registrazione e la [guida all'analisi di sicurezza Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) per interpretare i risultati. Un avviso è un indizio da verificare. Una sessione senza avvisi non esclude la sorveglianza. [Risultati EFF dalle prime distribuzioni](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## Ordina una configurazione preparata come riferimento, se serve

STS Collective propone tre opzioni pertinenti per ordinare un Orbic. Scegli RayScout quando è disponibile un'opzione DagShell e, prima dell'ordine, verifica firmware, etichetta hardware e accessori inclusi. Usa **SIMEONONSECURITY** per ottenere fino al 20% di sconto sugli articoli idonei.

- [Orbic RC400L preparato con Rayhunter e DagShell](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [Orbic con scelta di condizioni e firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [Orbic RC400L open-box con opzioni firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

Prepara una configurazione di riferimento in base alla prima domanda a cui vuoi rispondere. Usa Rayhunter per la segnalazione cellulare, DagShell per la configurazione dell'hotspot e RayScout per le osservazioni delle reti wireless vicine. Conserva registrazioni e dati di posizione in locale finché non ne hai verificato il contenuto.
