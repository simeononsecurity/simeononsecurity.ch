---
title: "NIST SP 800-88 Rev. 2: guida alla sanitizzazione dei supporti"
date: 2023-02-11
lastmod: 2026-12-31
toc: true
draft: false
description: "Scegli Clear, Purge o Destroy per HDD, SSD e unità flash rimovibili. Verifica e documenta il risultato."
tags: ["Sanitizzazione dei supporti", "NIST SP 800-88", "Dischi rigidi", "SSD", "Chiavette USB", "Dischi ottici", "Sicurezza dei dati"]
cover: "/img/cover/An_image_of_a_person_holding_a_USB_flash_drive_with_a_shreder.webp"
coverAlt: "Una persona tiene una chiavetta USB vicino a un trituratore"
coverCaption: ""
---

Dopo una normale cancellazione o una formattazione rapida, i file sensibili possono restare recuperabili su alcuni dischi rigidi, SSD e chiavette USB dismessi. Come sanitizzare il dispositivo prima del riutilizzo o dello smaltimento? Scegli **Clear, Purge o Destroy** in base alla tecnologia, alla sensibilità dei dati, alla destinazione e alle regole della tua organizzazione. La pubblicazione [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) ha sostituito la revisione 1 nel settembre 2025.

{{< section-alias "perché-sanificare-i-supporti-rimovibili" "tipi-di-distruzione-in-nist-800-88-revision-1" "distruzione-fisica" "clear-cancellazione" "purge" >}}

## Cancellazione logica, bonifica e distruzione

- **Cancellazione logica (Clear).** Applica tecniche logiche a tutte le posizioni di memoria indirizzabili dall’utente. Protegge dalle tecniche di recupero semplici e non invasive tramite l’interfaccia utente.
- **Bonifica (Purge).** Rende impraticabile il recupero con tecniche di laboratorio all’avanguardia e lascia il supporto potenzialmente riutilizzabile. Preferisci la bonifica quando possibile. A seconda del dispositivo, una tecnica approvata può prevedere un comando dedicato di sovrascrittura, la cancellazione dei blocchi o la cancellazione crittografica. Ripetere la sovrascrittura dal sistema host non trasforma la cancellazione logica in bonifica.
- **Distruzione (Destroy).** Rende impraticabile il recupero con tecniche di laboratorio all’avanguardia e impedisce di riutilizzare il supporto per archiviare dati. Usa attrezzature approvate e un processo adatto al supporto.

La Rev. 2 definisce i criteri di scelta e di verifica. Per le tecniche specifiche del dispositivo consulta [IEEE 2883](https://standards.ieee.org/ieee/2883/10277/) o un’altra norma accettata dalla tua organizzazione. Verifica il modello esatto e l’interfaccia rispetto alla procedura approvata.

## Scegli una tecnica in base al supporto

- **Disco rigido magnetico (HDD).** Se le regole ammettono Clear, usa una sovrascrittura approvata di tutte le posizioni indirizzabili dall’utente. Per la bonifica, usa una tecnica nativa del dispositivo approvata, con copertura documentata delle aree irraggiungibili dalle normali scritture, come i settori rimappati. La smagnetizzazione approvata è un’opzione per i dischi compatibili se il riutilizzo non è necessario.
- **SSD.** Il livellamento dell’usura, lo spazio di riserva e i blocchi rimappati limitano le scritture eseguite dal sistema host. Per la bonifica, usa una tecnica approvata supportata dal dispositivo, come la cancellazione dei blocchi o la cancellazione crittografica se ne soddisfa i requisiti. La smagnetizzazione è inefficace sugli SSD.
- **Chiavetta USB o scheda di memoria.** Se le regole ammettono Clear, usa una tecnica approvata che copra tutto lo spazio indirizzabile dall’utente. Controlla se il dispositivo e il collegamento consentono di usare una tecnica di bonifica approvata. Se la bonifica è obbligatoria e nessuna tecnica approvata è al tempo stesso disponibile e verificabile, usa un processo di distruzione approvato.
- **Disco ottico.** Se nessuna tecnica logica approvata raggiunge la protezione richiesta, per esempio su CD, DVD o Blu-ray registrabili una sola volta, usa un processo di distruzione approvato per supporti ottici.

Ricorri alla **cancellazione crittografica** solo se una cifratura adeguata ha protetto tutti i dati interessati dall’inizio o dall’ultima sanitizzazione efficace e il processo sanitizza tutte le copie delle chiavi pertinenti, incluse le copie recuperabili di backup o in custodia. Verifica l’affidabilità dell’implementazione e quali chiavi sono coperte. Consulta la [Rev. 2, sezione 3.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "conclusione" >}}

## Verifica, convalida e documenta

1. **Verifica l’esecuzione.** Controlla lo stato di completamento, gli errori, le anomalie e le condizioni del dispositivo. Per la distruzione, ispeziona i residui e accerta quali attrezzature sono state usate.
2. **Convalida il risultato.** Stabilisci se la tecnica e le prove soddisfano la protezione richiesta. Se la convalida fallisce, mantieni il dispositivo sotto custodia controllata e adotta un’altra tecnica approvata o un metodo più rigoroso.
3. **Documenta la destinazione.** Registra identificativo del dispositivo, tipo di supporto, metodo, tecnica, operatore, data, prove di verifica, decisione di convalida e destinazione. Consulta la [Rev. 2, sezioni 4.5–4.6 e appendice C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Considera un SSD con dati sensibili destinato all’esterno della tua organizzazione. Se le regole richiedono la bonifica e il modello supporta una cancellazione dei blocchi approvata, registra l’esito del comando e convalida la copertura prima di consegnare l’unità. Se il dispositivo segnala un errore e non sono disponibili altre tecniche di bonifica approvate, trattienilo fino alla distruzione approvata e registra la destinazione finale.

Se uno strumento offre un vecchio profilo di sovrascrittura, verifica la copertura effettiva e l’approvazione prima di scegliere il metodo. Consulta la [storia dei profili di sovrascrittura DoD 5220.22-M](/articles/dod-5220.22-m-data-sanitization-summarized/).
