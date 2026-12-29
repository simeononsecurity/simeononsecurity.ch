---
title: "I criteri di gruppo non si applicano? Individua la causa con GPResult"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "GPResult rileva collegamenti GPO mancanti, blocchi del filtro di sicurezza e impostazioni di una GPO prioritaria."
genre: ["Amministrazione di Windows", "Diagnostica di sistema"]
tags: ["Criteri di gruppo", "GPResult", "Active Directory", "Precedenza delle GPO"]
cover: "/img/cover/group-policy-gpresult-diagnostics.webp"
coverAlt: "Illustrazione di una lente d’ingrandimento sopra fogli di rapporti sovrapposti, accanto a una postazione di lavoro"
coverCaption: ""
---

Hai configurato un criterio computer in Active Directory, ma la postazione continua a usare la vecchia impostazione. Perché i criteri di gruppo non si applicano? Esegui GPResult sul computer interessato e verifica tre aspetti in ordine. **La GPO rientra nell’ambito di applicazione? Il computer ha superato il filtro di sicurezza? Quale GPO prevale per l’impostazione?**

Al termine dell’esercitazione avrai sei rapporti HTML e un registro diagnostico che associa ogni modifica al suo esito. Per ripassare i collegamenti e l’ereditarietà, leggi la [guida introduttiva agli oggetti Criteri di gruppo](/articles/what-are-gpos-group-policy-objects/).

<!--more-->

## Prepara un’unità organizzativa di prova e genera i rapporti

Usa un dominio Active Directory non di produzione, un’unità organizzativa (OU) di nome `GPResult-Lab` e una postazione Windows 11 Pro o Enterprise x64 chiamata `LAB-PC01` e aggiunta al dominio. Inserisci l’**account computer** direttamente nell’OU di prova. Usa un account autorizzato a gestire le GPO di prova e i relativi collegamenti, oltre a disporre dell’accesso come amministratore locale sul client.

Nella Console Gestione Criteri di gruppo (GPMC), crea due GPO senza collegamenti, `LAB-GP-Target` e `LAB-GP-Override`. In entrambe modifica **Configurazione computer > Criteri > Modelli amministrativi > Sistema > Visualizza messaggi di stato altamente dettagliati**. Imposta la GPO di destinazione su **Abilitato** e la seconda GPO su **Disabilitato**. Lascia attiva la configurazione computer in entrambe, mantieni il filtro di sicurezza predefinito e non aggiungere filtri WMI. Prima di iniziare, controlla Ereditarietà Criteri di gruppo nell’OU di prova per identificare eventuali GPO concorrenti. Microsoft documenta l’[impostazione per i messaggi di stato dettagliati](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-admx-logon#verbosestatus).

Su `LAB-PC01` esegui i comandi seguenti in un **Prompt dei comandi** con privilegi elevati. Usa una nuova cartella locale per ogni esecuzione. Attendi che l’elaborazione del criterio computer abbia esito positivo prima di salvare il rapporto. Esegui i comandi uno alla volta. Fermati se la preparazione della cartella o l’aggiornamento dei criteri non riesce.

```cmd
set "GPRESULT_RUN=%USERPROFILE%\GPResult-Lab-%RANDOM%-%RANDOM%"
mkdir "%GPRESULT_RUN%" && cd /d "%GPRESULT_RUN%"
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-before.html
```

Apri il file HTML e verifica il nome del computer, l’ora dell’ultima elaborazione del criterio e il controller di dominio. Nei risultati del computer cerca il nome della GPO, poi l’impostazione del criterio e la relativa **GPO vincente**. GPResult legge l’ultimo set di criteri risultante (RSoP) elaborato. GPUpdate richiede un nuovo ciclo di elaborazione. Consulta la documentazione Microsoft sui comandi [GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) e [GPUpdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate).

## Confronta tre coppie di rapporti prima e dopo le modifiche

Questi **estratti esemplificativi dei rapporti** mostrano i risultati attesi. Genera i tuoi file HTML su Windows e riporta nel registro diagnostico i messaggi esatti dei tuoi rapporti.

### 1. La GPO è fuori dall’ambito di applicazione

Finché entrambe le GPO sono prive di collegamenti, `LAB-GP-Target` dovrebbe risultare assente sia dall’elenco delle GPO applicate sia da quello delle GPO negate in `01-scope-before.html`. Nella GPMC verifica che la GPO di destinazione non sia collegata né a `GPResult-Lab` né a un contenitore padre o sito pertinente. Collega la GPO di destinazione all’OU di prova. Lascia la seconda GPO scollegata.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-after.html
```

| Rapporto | Estratto atteso |
|--------|------------------|
| **Prima** | `LAB-GP-Target` assente |
| **Dopo** | `LAB-GP-Target` applicata. Prevale la GPO di destinazione con **Abilitato**. |

### 2. Il filtro di sicurezza impedisce l’applicazione della GPO

Mantieni il collegamento della GPO di destinazione. Nelle sue autorizzazioni, sotto **Delega > Avanzate**, lascia attiva l’autorizzazione **Lettura** per **Utenti autenticati** e deseleziona **Consenti** per **Applica Criteri di gruppo**. Lascia deselezionata la casella Nega e verifica che al computer di prova non sia stata concessa in altro modo l’autorizzazione ad applicare il criterio. Aggiorna il criterio e salva il rapporto precedente alla modifica.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-before.html
```

Nella GPO di destinazione, sotto **Ambito > Filtro di sicurezza**, aggiungi `LAB-PC01` come oggetto computer. Verifica che il computer disponga ora delle autorizzazioni **Lettura** e **Applica Criteri di gruppo**. Aggiorna il criterio e salva il rapporto successivo alla modifica. Se il computer non compare, seleziona **Tipi di oggetto > Computer** nella finestra di selezione.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-after.html
```

| Rapporto | Estratto atteso |
|--------|------------------|
| **Prima** | `LAB-GP-Target` compare tra le GPO negate per effetto del filtro di sicurezza |
| **Dopo** | `LAB-GP-Target` applicata. Prevale la GPO di destinazione con **Abilitato**. |

### 3. Un’altra GPO prevale per l’impostazione

Mantieni le autorizzazioni funzionanti della GPO di destinazione. Collega `LAB-GP-Override` alla stessa OU e imposta **l’ordine dei collegamenti su 1** per questa GPO. Nella stessa OU ha normalmente la precedenza il collegamento con il numero d’ordine più basso. Consulta le [regole di elaborazione dei Criteri di gruppo](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing) di Microsoft.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-before.html
```

Nella scheda **Oggetti Criteri di gruppo collegati** dell’OU, sposta `LAB-GP-Target` in prima posizione. Lascia abilitati entrambi i collegamenti. Aggiorna il criterio e salva il rapporto successivo alla modifica.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-after.html
```

| Rapporto | Estratto atteso |
|--------|------------------|
| **Prima** | Entrambe le GPO sono applicate. Prevale la seconda GPO con **Disabilitato**. |
| **Dopo** | Entrambe le GPO sono applicate. Prevale la GPO di destinazione con **Abilitato**. |

## Salva il registro diagnostico e ripristina l’ambiente di prova

Usa questo esempio compilato come modello. Allega ogni coppia di rapporti al ticket oppure inseriscila nell’archivio delle evidenze approvato. Includi **l’ora di elaborazione e il controller di dominio indicati in ogni rapporto**. Limita l’accesso ai file HTML perché identificano computer, account, gruppi e impostazioni dei criteri.

| Campo del registro | Esempio dell’esercitazione |
|--------------|-------------|
| **Destinazione** | `LAB-PC01`, ambito computer, OU `GPResult-Lab` |
| **Impostazione attesa** | Visualizza messaggi di stato altamente dettagliati, **Abilitato** |
| **Ambito** | `01-scope-before.html` / `01-scope-after.html`. Aggiunto il collegamento all’OU. La GPO di destinazione è diventata visibile ed è stata applicata. |
| **Sicurezza** | `02-security-before.html` / `02-security-after.html`. Concesse al computer di prova le autorizzazioni di lettura e di applicazione del criterio. Il rifiuto è scomparso. |
| **Precedenza** | `03-precedence-before.html` / `03-precedence-after.html`. Spostata la GPO di destinazione al primo posto nell’ordine dei collegamenti. Ora prevale la GPO di destinazione al posto della seconda GPO. |

Copia questi campi nel ticket per ogni file HTML.

```text
File del rapporto:
Ora di acquisizione e fuso orario:
Ora dell’ultima elaborazione dei criteri del computer:
Controller di dominio:
Stato del GPO o motivo del rifiuto:
GPO prevalente e valore dell’impostazione:
```

Se il rapporto rimane obsoleto o l’aggiornamento non riesce, apri **Visualizzatore eventi > Registri applicazioni e servizi > Microsoft > Windows > GroupPolicy > Operativo**. Individua il ciclo non riuscito tramite il relativo **ActivityID**, quindi controlla l’errore registrato e quale controller di dominio ha elaborato il criterio. Dopo una modifica, verifica che il client rilevi il nuovo stato della GPO e del collegamento tramite la replica del dominio prima di cambiare altro. Se il problema riguarda un criterio utente, raccogli i risultati dell’utente interessato con `gpresult /scope user /h user.html` nella sua sessione. La [guida Microsoft alla risoluzione dei problemi dei Criteri di gruppo](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) spiega come correlare gli eventi.

Al termine, rimuovi solo i due collegamenti di prova, aggiorna il criterio computer e genera un rapporto di verifica finale. Controlla che entrambe le GPO di prova siano assenti e confronta l’impostazione con lo stato iniziale. Conserva la coppia di rapporti per ogni decisione, così chi amministrerà il sistema dopo di te saprà cosa è cambiato e perché.
