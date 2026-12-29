---
title: "Padroneggiare l'amministrazione di Active Directory con PowerShell: Guida all'installazione e all'uso"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Installa o verifica RSAT, diagnostica i comandi di Active Directory mancanti e i problemi di connessione al dominio, poi conferma l’accesso con una query in sola lettura."
genre: ["Tecnologia", "Finestre", "PowerShell", "Active Directory", "Amministrazione", "Scripting", "IT", "Automazione", "Server Windows", "Microsoft"]
tags: ["modulo Active Directory per PowerShell", "importare il modulo active directory in PowerShell", "modulo Active Directory per Windows PowerShell", "directory attiva Installazione di PowerShell", "installare la directory attiva PowerShell", "PowerShell installare modulo directory attiva Windows 10", "installare directory attiva Modulo PowerShell Windows 10", "ottenere il modulo PowerShell della directory attiva", "Amministrazione AD", "Windows Active Directory", "I cmdlet di PowerShell", "recuperare le informazioni su AD", "creare oggetti AD", "modificare gli oggetti AD", "gestire la sicurezza di AD", "Gestione utenti AD", "Gestione dei gruppi AD", "Gestione delle sale operatorie", "Scripting PowerShell", "Amministrazione di Windows Server", "Microsoft PowerShell", "automatizzare le attività di AD", "Installazione del modulo PowerShell", "Guida all'amministrazione AD", "Gestione di Active Directory", "Gestione della sicurezza AD", "Automazione PowerShell", "Comandi PowerShell di Active Directory", "Riferimento al cmdlet PowerShell"]
cover: "/img/cover/An_image_depicting_a_network_of_interconnected.webp"
coverAlt: "Un'immagine che raffigura una rete di server interconnessi e icone di utenti, che simboleggia la gestione e l'automazione di Active Directory."
coverCaption: "Sbloccare la potenza dell'amministrazione di Active Directory con PowerShell."
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

Il primo errore indica che PowerShell non trova il comando. Controlla il modulo, la shell e infine la connessione al dominio. L’errore di importazione indica che la shell corrente non ha trovato un file di modulo valido.

## Installazione del modulo Active Directory per PowerShell

Apri Windows PowerShell 5.1 (`powershell.exe`) sul computer in cui ti servono i cmdlet. Un elenco vuoto indica di solito che manca RSAT o che il modulo è fuori dal percorso di ricerca della shell.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10 e Windows 11 - PowerShell

Su Windows 10 o 11 Pro o Enterprise supportato, verifica lo stato da una sessione Windows PowerShell con privilegi elevati. Se vedi `NotPresent`, segui le [istruzioni Microsoft per installare RSAT](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) per gli strumenti AD DS e AD LDS. Dopo l’installazione lo stato previsto è `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Esegui il comando seguente solo se manca la funzionalità, poi controlla di nuovo lo stato.

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows Server

Su Windows Server verifica la funzionalità da una sessione Windows PowerShell con privilegi elevati. Se manca, segui le [istruzioni RSAT per Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) per installare la funzionalità PowerShell per AD.

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Esegui il comando seguente solo se manca la funzionalità, poi controlla di nuovo lo stato.

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### Sistemi offline

Per un host offline usa una fonte approvata di funzionalità su richiesta corrispondente alla versione di Windows oppure la fonte approvata per Windows Server.

## Importazione del modulo Active Directory in PowerShell

Importa il modulo e verifica il comando nella stessa shell. La risposta deve contenere `Get-ADDomain` con origine `ActiveDirectory`. L’importazione non richiede privilegi di amministratore locale.

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

Se l’importazione riesce in Windows PowerShell 5.1 ma fallisce in PowerShell 7 (`pwsh.exe`), consulta la [tabella Microsoft di compatibilità dei moduli](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility) per la versione di Windows e RSAT. Usa la sessione 5.1 mentre risolvi la differenza di shell o percorso del modulo.

## Verifica la connessione al controller di dominio

Se il comando è disponibile ma non trova un server predefinito con Active Directory Web Services (ADWS), verifica la rete aziendale o VPN, il DNS di AD e la porta TCP 9389 su un controller noto. Sostituisci il nome host di esempio. `TcpTestSucceeded : True` conferma la connessione TCP. La richiesta richiede anche credenziali valide e permessi di lettura.

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## Utilizzo del modulo Active Directory per PowerShell

Usa un account di dominio con i permessi necessari. La guida di riferimento Microsoft comprende anche la creazione e modifica degli oggetti e l’appartenenza ai gruppi.

### Recupero di informazioni su Active Directory

Per gestire efficacemente un ambiente Active Directory (AD), è fondamentale recuperare informazioni su vari oggetti AD, come utenti, gruppi e unità organizzative (UO). PowerShell offre potenti cmdlet che semplificano il processo di recupero.

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps) Questo cmdlet consente di recuperare informazioni dettagliate sugli utenti AD. È possibile ottenere attributi come nome utente, nome visualizzato, indirizzo e-mail e altro ancora. Ad esempio, per recuperare tutti gli utenti il cui nome utente inizia con "johndoe", è possibile eseguire il seguente comando:

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  Questo comando restituisce un elenco di oggetti utente che corrispondono al filtro specificato.

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps) Con il cmdlet Get-ADGroup è possibile ottenere informazioni sui gruppi AD. Fornisce l'accesso a dettagli quali il nome del gruppo, i membri, la descrizione e altro ancora. Ad esempio, per recuperare tutti i gruppi di sicurezza nell'ambiente AD, è possibile eseguire il seguente comando:

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  Questo fornirà un elenco di gruppi di sicurezza in Active Directory.

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps) Il cmdlet Get-ADOrganizationalUnit è utilizzato per recuperare informazioni sulle UO di AD. Consente di accedere a proprietà come il nome dell'OU, la descrizione, l'OU padre e altro ancora. Per recuperare tutte le OU nel dominio, è possibile utilizzare il seguente comando:

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  L'esecuzione di questo comando visualizza un elenco di tutte le UO di Active Directory.

Utilizzando queste potenti cmdlet, è possibile recuperare facilmente informazioni specifiche su utenti, gruppi e OU di AD, consentendo un'amministrazione e una gestione efficienti dell'ambiente Active Directory.


Queste cmdlet consentono di recuperare attributi specifici, filtrare i risultati ed eseguire query avanzate per ottenere le informazioni desiderate.

## Riferimenti

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## Verifica l’accesso con una query in sola lettura

Esegui [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) con un account autorizzato alla lettura del dominio. Sostituisci `example.com` con il nome DNS del dominio e `dc01.example.com` con il nome del controller di dominio. I due valori restituiti rispecchiano il tuo dominio. La query verifica l’accesso alla directory interrogando direttamente il dominio.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
