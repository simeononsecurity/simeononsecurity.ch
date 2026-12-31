---
title: "Sovrascrittura DoD 5220.22-M e sanificazione attuale dei supporti"
date: 2023-02-12
lastmod: 2026-12-31
toc: true
draft: false
description: "Che cosa indicava la sovrascrittura DoD 5220.22-M e come scegliere e verificare una sanificazione attuale dei supporti."
tags: ["DoD 5220.22-M", "Sanificazione dei supporti", "NISPOM", "NIST SP 800-88", "Sovrascrittura dei dati", "Sicurezza dei dati"]
cover: "/img/cover/An_image_of_a_hard_drive_being_securely_erased_using_data.webp"
coverAlt: "Un disco rigido con un simbolo che rappresenta la cancellazione sicura dei dati"
coverCaption: ""
---

Il tuo strumento di cancellazione dei dischi offre il profilo **DoD 5220.22-M**. È adatto prima di cedere un’unità dismessa? La sigla indica un vecchio profilo di sovrascrittura. Scegli la tecnica in base al dispositivo, alla sensibilità dei dati, alla destinazione del supporto e alle norme applicabili. [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) descrive il quadro attuale per la sanificazione dei supporti.

{{< section-alias "cosè-la-specifica-dod-522022-m" "perché-la-specifica-dod-522022-m-è-importante" >}}

## Cosa indicava il nome storico

DoD 5220.22-M era il **manuale operativo del programma nazionale statunitense di sicurezza industriale (NISPOM)**. Una vecchia matrice di cancellazione e sanificazione indicava una sequenza di sovrascrittura per i dischi magnetici a cui si applicava. La sequenza scriveva un carattere, il suo complemento e un carattere casuale, poi verificava il risultato. La matrice escludeva il metodo per i supporti contenenti informazioni classificate come Segretissimo. Vedi [la matrice storica del NISPOM, metodo d](https://allegrosupport.com/products/d522022m.pdf).

Nel 2006 il Dipartimento della Difesa degli Stati Uniti ha tolto dal manuale le specifiche di sovrascrittura. L’attuale [norma NISPOM, 32 CFR parte 117](https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-D/part-117) disciplina la protezione delle informazioni classificate nel programma nazionale di sicurezza industriale. Per i supporti classificati che rientrano nella norma, segui gli obblighi contrattuali applicabili e le indicazioni dell’autorità di sicurezza competente. Vedi §§ 117.15(g) e 117.18 e [NIST Rev. 2, sezione 3.1.1, nota 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "implementazione-della-specifica-dod-522022-m" "come-viene-utilizzata-la-specifica-dod-522022-m" "esempi-di-software-per-la-sanificazione-dei-dati-conformi-alla-dod-522022-m" >}}

## Scegli un metodo e uno strumento attuali

- **Disco rigido magnetico (HDD).** Una sovrascrittura approvata di tutto lo spazio indirizzabile dall’utente soddisfa il metodo Clear (cancellazione) se la politica accetta quel livello. Se la politica richiede Purge (bonifica), scegli una tecnica approvata che copra le aree richieste del dispositivo.
- **SSD, unità flash USB o scheda di memoria.** Le normali passate di sovrascrittura non raggiungono le aree che il sistema host non può indirizzare. Se è richiesto Purge, usa una tecnica approvata e supportata dal dispositivo. Se nessuna tecnica di Purge approvata è al tempo stesso disponibile e verificabile, usa una tecnica di distruzione approvata.
- **Evidenze prodotte dallo strumento.** Controlla il modello esatto e l’interfaccia, le aree coperte, gli errori segnalati e i registri prodotti. Un profilo del produttore o il numero di passate, da soli, non dimostrano la conformità o l’efficacia della sanificazione.

La [guida NIST Rev. 2 alla sanificazione dei supporti](/articles/nist-800-88-ways-of-sanitizing-removable-media/) spiega come scegliere tra Clear (cancellazione), Purge (bonifica) e Destroy (distruzione), quali requisiti valgono per la cancellazione crittografica e a quali norme per i dispositivi rimanda la revisione 2.

{{< section-alias "conformità-alla-specifica-dod-522022-m" "conclusione" >}}

## Verifica il risultato prima di cedere il supporto

Controlla lo stato di completamento e gli errori o, in caso di distruzione, ispeziona i resti. Valida il risultato rispetto alla politica applicabile e ai dati interessati. Registra dispositivo, metodo, tecnica e strumento, operatore, data, evidenze di verifica, decisione di validazione e destinazione del supporto. Tieni sotto custodia controllata i dispositivi per i quali il trattamento è fallito, mentre scegli un’altra tecnica approvata o sottoponi il caso a chi di competenza. Vedi [NIST Rev. 2, sezioni 4.5–4.6 e appendice C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Per esempio, se la tua politica richiede Purge prima che un’unità flash USB lasci l’organizzazione, un rapporto che attesta la riuscita di tre normali passate di scrittura dal sistema host non soddisfa il requisito. Se non disponi di una tecnica Purge approvata per il dispositivo, documenta il rifiuto e applica una tecnica di distruzione approvata prima di farlo uscire dalla custodia.
