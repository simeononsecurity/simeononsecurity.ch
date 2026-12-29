---
title: "GPResult: diagnosticare un criterio di gruppo di Windows mancante"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Usa GPResult per trovare i GPO di Windows mancanti o negati e capire quale GPO determina un'impostazione."
genre: ["Amministrazione di Windows", "Active Directory"]
tags: ["GPResult", "Criteri di gruppo", "Risoluzione dei problemi"]
cover: "/img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp"
coverAlt: "Ingranaggi interconnessi su sfondo scuro."
coverCaption: ""
---

Perché un'impostazione di Windows non è arrivata all'utente o al computer previsto? **GPResult** mostra il **set di criteri risultante (RSoP)** per un account o dispositivo specifico. Usa il report HTML per capire se un oggetto Criteri di gruppo (GPO) è assente, è stato negato oppure è stato applicato ma un altro criterio ha determinato l'impostazione.

- **Dove eseguirlo.** Usa il prompt dei comandi sul dispositivo interessato con Windows 11 o Windows Server, aggiunto a un dominio Active Directory.
- **Cosa serve.** Individua il GPO e l'impostazione previsti. Usa la sessione dell'utente interessato per i criteri utente e un prompt con privilegi elevati per i criteri computer.
- **Tempo e difficoltà.** Servono circa 5–10 minuti per ottenere e leggere il primo report. La lettura non richiede modifiche ai criteri di dominio.

## Genera il report sul computer interessato

Esegui il primo comando nella sessione dell'utente interessato per controllare i criteri utente. Per i criteri computer, esegui il secondo comando da un prompt dei comandi con privilegi elevati sullo stesso dispositivo.

```bat
gpresult /scope user /h "%TEMP%\gp-user.html"
gpresult /scope computer /h "%TEMP%\gp-computer.html"
```

Apri il file dalla cartella temporanea dell'account che ha eseguito il comando. Se il file esiste già, scegli un nome diverso per conservare il report precedente. Prima di confrontare i risultati, verifica l'utente o il computer indicato nel report e l'ora di elaborazione. Per un riepilogo testuale, usa `gpresult /scope user /r` o `gpresult /scope computer /r` nello stesso ambito. Il [riferimento del comando GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) elenca le opzioni del report e i dettagli per le singole piattaforme.

In Windows ARM64, usa `"%SystemRoot%\SysWOW64\gpresult.exe"` al posto di `gpresult` con gli stessi argomenti. Se [Windows Server Core](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/agpm-gpresult-not-working) rifiuta `/h`, usa il riepilogo `/r` e consulta il registro eventi come indicato sotto.

## Interpreta il risultato e scegli cosa controllare

| Cosa mostra il report | Cosa controllare |
| --- | --- |
| Il GPO compare tra i criteri negati o filtrati | Leggi il motivo. Controlla il filtro di sicurezza, il filtro WMI o se la sezione pertinente del GPO è disabilitata. |
| Il GPO non compare in nessuno dei due elenchi | Verifica l'unità organizzativa (OU) dell'account, i collegamenti abilitati, l'ereditarietà e gli eventi di elaborazione dei Criteri di gruppo. |
| Il GPO è stato applicato, ma l'impostazione è diversa | Cerca l'impostazione nel report e verifica quale GPO l'ha definita. Confronta l'ordine di precedenza nella Console Gestione Criteri di gruppo (GPMC). |

**Esempio.** Ana accede a `PC-01` e si aspetta che `Pilot-User` rimuova il comando Esegui dal menu Start. Il report utente mostra che il filtro di sicurezza ha negato `Pilot-User`. Controlla che l'account appartenga al gruppo pilota previsto e verifica nella GPMC le autorizzazioni **Lettura** e **Applica Criteri di gruppo** del GPO. Dopo una correzione autorizzata, disconnettiti, accedi di nuovo e genera un nuovo report. Verifica che il GPO sia stato applicato e che imposti il valore previsto. L'esempio illustra i risultati da cercare nel report.

Per i criteri utente, controlla anche che l’[account del computer interessato disponga dell’autorizzazione di lettura](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/cannot-apply-user-gpo-when-computer-objects-dont-have-read-permissions) per recuperare il GPO.

## Se GPResult non spiega il problema

Sul computer interessato, apri il registro **Operativo** dei Criteri di gruppo nel Visualizzatore eventi. Usa l'**ActivityID** per associare gli eventi all'ultima elaborazione non riuscita. Segui la [guida Microsoft alla risoluzione dei problemi dei Criteri di gruppo](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) per ricostruire la sequenza degli eventi. Conserva i report all'interno dell'organizzazione. Possono contenere nomi di account e dispositivi e impostazioni dei criteri.

Se il report indica un account o un collegamento errato, rivedi [come si applicano i GPO di Windows a utenti e computer](/articles/what-are-gpos-group-policy-objects/) prima di modificare l'ambito.
