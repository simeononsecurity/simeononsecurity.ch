---
title: "PowerShell DSC: guida introduttiva"
date: 2023-04-02
lastmod: 2026-12-31
toc: true
draft: false
description: "Scoprite la potenza di PowerShell Desired State Configuration (DSC) per automatizzare e gestire le configurazioni di sistema per un ambiente sicuro e conforme."
tags: ["PowerShell", "DSC", "Gestione della configurazione", "Automazione", "Windows", "Amministrazione del sistema", "Migliori pratiche", "Conformità", "Sicurezza", "Infrastrutture", "DevOps", "Configurazione del server", "Test", "Git", "Controllo della fonte", "Regolamenti governativi", "NIST", "CIS", "Deriva della configurazione", "Risorse personalizzate"]
cover: "/img/cover/a-guide-to-using-powershell-desired-state-configuration-dsc-for-configuration-management.webp"
coverAlt: "Un'immagine a fumetti di un amministratore di sistema sicuro di sé con un mantello da supereroe, in piedi accanto a un rack di server ben organizzato, che tiene in una mano uno script DSC di PowerShell e nell'altra uno scudo con il logo di Windows, proteggendo i server dalle derive della configurazione e dalle minacce alla sicurezza."
coverCaption: ""
---

**Guida all'utilizzo di PowerShell Desired State Configuration (DSC) per la gestione della configurazione**

______

## Introduzione

PowerShell Desired State Configuration (**DSC**) è uno strumento potente e **essenziale** per gli amministratori IT e i professionisti DevOps, che consente di automatizzare la distribuzione e la configurazione dei sistemi Windows e Linux. Questo articolo fornisce una guida completa all'uso di PowerShell DSC per la gestione della configurazione, comprese le best practice, le normative governative e i riferimenti utili.

______

## Iniziare con la configurazione dello stato desiderato di PowerShell

### Cos'è PowerShell Desired State Configuration?

PowerShell Desired State Configuration (**DSC**) è un **linguaggio dichiarativo** integrato in PowerShell che consente agli amministratori di automatizzare la configurazione di sistemi, applicazioni e servizi. Fornisce un modo **standardizzato e coerente** per gestire le configurazioni e garantire che i sistemi rimangano nello stato desiderato.

### Installazione di PowerShell DSC

Usa **Windows PowerShell 5.1 e DSC 1.1** per l'esempio di IIS qui sotto. Windows PowerShell include DSC. Nelle versioni precedenti di Windows, usa [Windows Management Framework 5.1](https://www.microsoft.com/en-us/download/details.aspx?id=54616) solo se la pagina di download elenca il tuo sistema operativo e ti serve aggiornare Windows PowerShell alla versione 5.1.

Per nuove configurazioni su Windows, Linux o macOS, valuta **Microsoft DSC v3**. Lo strumento `dsc` legge JSON o YAML e viene eseguito su richiesta senza un gestore della configurazione locale. L'esempio IIS seguente usa PowerShell e MOF. Consulta la [guida alle risorse e agli adattatori di DSC v3](https://learn.microsoft.com/en-us/powershell/dsc/overview?view=dsc-3.0) prima di migrarlo.

______

## Creazione e applicazione delle configurazioni DSC

### Scrittura delle configurazioni DSC

Una configurazione DSC è uno **scritto PowerShell** che descrive lo stato desiderato di un sistema. Consiste in una o più **risorse DSC** che definiscono le impostazioni e le proprietà necessarie per i componenti del sistema. Ecco un esempio di una semplice configurazione DSC che installa il ruolo Web Server (IIS) su un server Windows:

```powershell
Configuration InstallIIS {
    Import-DscResource -ModuleName PSDesiredStateConfiguration

    Node 'localhost' {
        WindowsFeature IIS {
            Ensure = 'Present'
            Name   = 'Web-Server'
        }
    }
}
```
### Applicazione delle configurazioni DSC
Una volta scritta una configurazione DSC, è possibile applicarla a un sistema di destinazione utilizzando il cmdlet **Start-DscConfiguration**. Innanzitutto, compilate lo script di configurazione eseguendolo in PowerShell:

```powershell
InstallIIS
```

Questo genera un file **MOF** (Managed Object Format) che contiene la configurazione compilata. Successivamente, applicare la configurazione al sistema di destinazione usando il seguente comando:

```powershell
Start-DscConfiguration -Path .\InstallIIS -Wait -Verbose
```

## Migliori pratiche per l'utilizzo di PowerShell DSC

### Modularizzare le configurazioni

Create configurazioni **modulari e riutilizzabili** separando i vari componenti della vostra infrastruttura in **risorse DSC individuali**. Questo approccio consente di **mantenere e scalare** facilmente le configurazioni man mano che l'ambiente cresce.

### Utilizzare il controllo dei sorgenti

Conservate sempre le vostre configurazioni DSC e le risorse personalizzate in un **sistema di controllo dei sorgenti** come Git. Questa pratica vi consente di tenere traccia delle modifiche, di collaborare con il vostro team e di tornare facilmente alle versioni precedenti delle vostre configurazioni quando necessario.

### Testate le vostre configurazioni

Il **test** è un aspetto cruciale della gestione delle configurazioni. Prima di distribuire una configurazione DSC, testatela in un **ambiente non di produzione** per assicurarvi che funzioni come previsto e non introduca conseguenze indesiderate. È possibile utilizzare strumenti come [Pester](https://github.com/pester/Pester) per il test automatico delle configurazioni DSC.

______

## Regolamenti e linee guida governative

### Linee guida NIST

Il National Institute of Standards and Technology (NIST) fornisce linee guida per la gestione della configurazione dei sistemi. In particolare, la pubblicazione [NIST SP 800-53](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) contiene una sezione (CM-2) sulle configurazioni di base, rilevante per l'uso di DSC. Le linee guida sottolineano l'importanza di mantenere, monitorare e controllare le modifiche alle configurazioni di sistema. PowerShell DSC può aiutare le organizzazioni a rispettare queste linee guida fornendo un metodo coerente e automatizzato per gestire le configurazioni di sistema.

### Legge federale del 2014 sulla modernizzazione della sicurezza delle informazioni (FISMA) {#legge-federale-sulla-gestione-della-sicurezza-delle-informazioni-fisma}

La [Legge federale del 2014 sulla modernizzazione della sicurezza delle informazioni (FISMA)](https://www.cisa.gov/topics/cyber-threats-and-advisories/federal-information-security-modernization-act) impone alle agenzie federali di sviluppare, documentare e attuare un programma di sicurezza delle informazioni per l’intera agenzia. Usa PowerShell DSC per applicare le impostazioni di sistema approvate nell’ambito della gestione della configurazione.
______

## Conclusione

PowerShell Desired State Configuration (DSC) è uno strumento potente e flessibile per automatizzare la distribuzione e la gestione delle configurazioni di sistema. Seguendo le best practice e aderendo alle normative governative, è possibile garantire che i sistemi dell'organizzazione rimangano nello stato desiderato, mantenendo la conformità. Non dimenticate di sfruttare le risorse fornite in questo articolo per migliorare la vostra comprensione di PowerShell DSC e migliorare i vostri processi di gestione della configurazione.
______

## Riferimenti

- [Documentazione ufficiale di PowerShell Desired State Configuration (DSC)](https://learn.microsoft.com/en-us/powershell/dsc/getting-started/wingettingstarted?view=dsc-1.1)
- [NIST SP 800-53 - Security and Privacy Controls for Federal Information Systems and Organizations](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
- [Legge federale del 2014 sulla modernizzazione della sicurezza delle informazioni (FISMA)](https://www.cisa.gov/topics/cyber-threats-and-advisories/federal-information-security-modernization-act)
- [Pester - framework di test per PowerShell](https://github.com/pester/Pester)
- [Guida per principianti all'uso della crittografia per proteggere i dati](https://simeononsecurity.com/articles/a-beginners-guide-to-using-encryption-for-data-protection/)
- [Buone pratiche per installare patch di sicurezza su Windows](https://simeononsecurity.com/articles/best-practices-for-installing-security-patches-on-windows/)




