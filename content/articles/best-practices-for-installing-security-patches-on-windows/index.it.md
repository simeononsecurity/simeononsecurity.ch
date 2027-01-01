---
title: "Installare gli aggiornamenti cumulativi di sicurezza in Windows"
date: 2023-03-22
lastmod: 2027-01-01
toc: true
draft: false
description: "Scopri come installare gli aggiornamenti cumulativi di sicurezza in Windows e seguire le pratiche consigliate per proteggere il sistema dagli attacchi informatici."
tags: ["Windows", "aggiornamenti di sicurezza", "cybersicurezza", "sicurezza del sistema", "Microsoft", "aggiornamenti cumulativi", "gestione delle patch", "backup dei dati", "Spectre Meltdown", "crittografia", "vulnerabilità di sistema", "aggiornamenti di sistema", "distribuzione delle patch", "ambienti non di produzione", "configurazione del sistema", "sicurezza IT", "sistema di gestione delle patch", "scansione delle vulnerabilità", "note di rilascio", "manutenzione del sistema"]
cover: "/img/cover/best-practices-for-installing-security-patches-on-windows.webp"
coverAlt: "Un tecnico con un background eterogeneo è seduto alla scrivania davanti a un monitor con la schermata di aggiornamento di Windows. Intorno ci sono gadget tecnologici, in un ambiente scuro con accenti blu e verdi."
coverCaption: ""
---

**Installare gli aggiornamenti cumulativi di sicurezza in Windows**

Microsoft pubblica **aggiornamenti di sicurezza cumulativi** per correggere le vulnerabilità di Windows. Scegli il pacchetto per la versione e l'architettura installate. Include le correzioni precedenti della base di manutenzione e quelle nuove.

## Perché installare gli aggiornamenti cumulativi di sicurezza

Gli **aggiornamenti cumulativi di sicurezza** sono fondamentali per proteggere il sistema Windows. Correggono vulnerabilità e lacune di sicurezza che gli aggressori potrebbero sfruttare. La mancata installazione può causare gravi problemi di sicurezza e violazioni dei dati.

## Cosa sono gli aggiornamenti cumulativi di sicurezza

Un **aggiornamento cumulativo** evita l'installazione separata delle patch mensili precedenti. Da Windows 11 24H2, l'installazione dal Microsoft Update Catalog richiede ancora i checkpoint precedenti elencati per l'aggiornamento di destinazione. Consulta la [guida Microsoft agli aggiornamenti checkpoint](https://learn.microsoft.com/en-us/windows/deployment/update/catalog-checkpoint-cumulative-updates).

______

## Procedura di installazione

Per installare un **aggiornamento cumulativo di sicurezza** in Windows bastano pochi passaggi:

1. **Verifica gli aggiornamenti:** in Windows 11 apri **Impostazioni > Windows Update** o cerca Windows Update dal menu Start. Seleziona **Verifica disponibilità aggiornamenti**. Su un computer gestito, segui il calendario dell'organizzazione.

2. **Scarica e installa:** usa Windows Update se disponibile. Gestisce automaticamente i prerequisiti dei checkpoint. Per l'installazione manuale dal catalogo, scegli l'architettura corretta e applica in ordine i checkpoint necessari prima dell'aggiornamento di destinazione.

3. **Riavvia:** Al termine dell'installazione, riavvia il computer per applicare gli aggiornamenti. Riavvialo anche se il sistema non lo richiede: alcuni aggiornamenti diventano effettivi solo dopo il riavvio.

4. **Verifica l'aggiornamento installato:** in Windows 11, apri **Impostazioni > Windows Update > Cronologia degli aggiornamenti** e cerca il numero KB. Cerca **`winver`** da Start, poi confronta la build del sistema in esecuzione con la voce per la tua versione nella [cronologia delle versioni di Windows 11 di Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information). Le [domande frequenti su Windows Update](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-update-faq) mostrano il percorso del menu.

**Esempio pratico.** [KB5066835](https://support.microsoft.com/help/5066835) corrisponde alla build **26100.6899** in Windows 11 24H2 e alla **26200.6899** in 25H2. Se è installato un aggiornamento cumulativo più recente, verifica il suo KB e la sua build nella stessa tabella. Se il dispositivo è ancora sotto la build prevista per la sua versione, annota la build installata, il KB di destinazione e gli eventuali errori della cronologia prima di riprovare.

**Leggi le note di rilascio** per individuare funzionalità o impostazioni che richiedono un passaggio separato. Per mitigare Spectre e Meltdown, consulta la [guida Microsoft per i client Windows](https://support.microsoft.com/en-us/topic/kb4073119-windows-client-guidance-for-it-pros-to-protect-against-speculative-execution-side-channel-vulnerabilities-35820a8a-ae13-1299-88cc-357f104f5b11) sulle impostazioni di registro applicabili e sull'impatto sulle prestazioni.

Questi passaggi aiutano a mantenere Windows aggiornato con le ultime patch di sicurezza e a proteggere il sistema dalle minacce informatiche.

______

## Pratiche consigliate per gli aggiornamenti cumulativi di sicurezza

Segui queste pratiche consigliate per installare correttamente gli **aggiornamenti cumulativi di sicurezza**.

### Leggi le note delle patch

Prima di installare un **aggiornamento cumulativo di sicurezza**, leggi attentamente le **note di rilascio**. Contengono informazioni importanti sulla patch, tra cui problemi noti, requisiti di sistema e prerequisiti. In questo modo puoi verificare la compatibilità con il sistema e prevenire problemi durante l'installazione.

Per esempio, l'**aggiornamento di marzo 2021 per Windows 10** [KB5000802](https://support.microsoft.com/help/5000802) causava arresti anomali stampando su alcune stampanti da determinate app nelle versioni 2004 e 20H2. La voce sui problemi noti descrive il guasto e l'aggiornamento correttivo pubblicato da Microsoft.

**Alcune patch richiedono configurazioni o modifiche alle impostazioni dopo l'installazione.** Le note di rilascio di ogni aggiornamento riportano queste informazioni. Segui attentamente le istruzioni per installare e configurare correttamente la patch.

In breve, leggere le note di rilascio prima di installare un aggiornamento cumulativo di sicurezza è un passaggio importante. Esaminare le informazioni aiuta a evitare problemi e a installare correttamente l'aggiornamento.```

### Patch cumulative

Controlla il **canale di aggiornamento** prima di pianificare un'installazione manuale. Windows Update o WSUS gestiscono i checkpoint. Nel Microsoft Update Catalog, apri la finestra di download dell'aggiornamento di destinazione e identifica i checkpoint precedenti prima di preparare il pacchetto offline.

**Controlla comunque le note di rilascio di ogni patch per verificare che siano incluse tutte le patch precedenti.** In genere lo sono, ma possono esserci eccezioni. Una patch pubblicata dopo l'ultimo aggiornamento cumulativo potrebbe non essere inclusa in quello più recente e potrebbe dover essere installata separatamente.

**Controlla a parte le modifiche alla configurazione.** Le note più recenti potrebbero omettere impostazioni ancora necessarie, come quelle di registro per alcune mitigazioni di Spectre e Meltdown. Consulta le indicazioni originali per le funzionalità che usi.

In genere le patch cumulative includono tutti gli aggiornamenti di sicurezza e le patch precedenti. Continua comunque a controllare le note di rilascio per verificare che il sistema sia protetto.

### Requisiti aggiuntivi

Verifica i **requisiti aggiuntivi** prima della distribuzione. Le impostazioni applicabili a Spectre e Meltdown dipendono dalla vulnerabilità e dalla configurazione del sistema. Misura l'effetto sulle prestazioni su un dispositivo rappresentativo.

**Per evitare problemi, leggi le note di rilascio e soddisfa gli eventuali requisiti aggiuntivi.** Potrebbe essere necessario configurare nuove impostazioni o modificare quelle esistenti. Prima di intervenire, assicurati di conoscere il funzionamento del sistema.

Conoscere i requisiti aggiuntivi di un **aggiornamento cumulativo di sicurezza** aiuta a mantenere il sistema protetto. Dedica del tempo alle note di rilascio e ai requisiti.

### Esegui il backup dei dati

È buona pratica eseguire il backup dei dati prima di installare aggiornamenti o patch, soprattutto gli **aggiornamenti cumulativi di sicurezza**. Possono avere un impatto significativo sul sistema. Se si verifica un problema durante l'installazione, il backup consente di recuperare i dati.

Puoi eseguire il backup su un disco esterno, su un servizio cloud come Dropbox o Google Drive oppure con un software come Acronis o EaseUS. Qualunque metodo tu scelga, crea un backup completo del sistema e dei dati e conservalo in un luogo sicuro.

È inoltre utile creare un punto di ripristino prima di installare la patch. Il punto di ripristino è un'istantanea della configurazione e delle impostazioni del sistema. In caso di problemi, puoi usarlo per ripristinare uno stato precedente.

Eseguire il backup e creare un punto di ripristino prima di installare un **aggiornamento cumulativo di sicurezza** aiuta a proteggere il sistema e i dati durante eventuali problemi di installazione.

### Installa regolarmente le patch

Installa regolarmente gli **aggiornamenti cumulativi di sicurezza** per mantenere il sistema protetto. Queste patch risolvono nuove vulnerabilità e altri problemi di sicurezza.

Per esempio, nel 2021 Microsoft ha rilasciato diverse patch per la vulnerabilità PrintNightmare. Questa consentiva agli aggressori di assumere il controllo remoto del sistema di una vittima. Installare la patch Microsoft proteggeva da questo tipo di attacco.

Installare tempestivamente le patch mantiene il sistema aggiornato con le più recenti misure di sicurezza. Questo aiuta a prevenire potenziali attacchi e a mantenere il sistema operativo efficiente.

### Prova le patch in un ambiente non di produzione

Prova gli **aggiornamenti cumulativi di sicurezza** in un ambiente non di produzione prima di installarli in produzione. Questo permette di individuare potenziali problemi causati dalla patch.

Per esempio, supponi di avere un'applicazione web in produzione. Prima di installare una nuova patch di sicurezza, provala in un ambiente non di produzione per verificare che non causi problemi di compatibilità o prestazioni.

I test in un ambiente non di produzione consentono di individuare e risolvere i problemi prima che interessino l'applicazione attiva. Così riduci il rischio di interruzioni o perdita di dati dovute a una patch non testata.

Provare gli aggiornamenti in un ambiente non di produzione aiuta a evitare effetti negativi sull'ambiente di produzione.

### Usa un sistema di gestione delle patch

Un **sistema di gestione delle patch** è uno strumento automatizzato che aiuta a gestire e distribuire **aggiornamenti cumulativi di sicurezza** su più sistemi. Automatizza la distribuzione delle patch e riduce il tempo e il lavoro necessari per mantenere aggiornati i sistemi.

Usa **Microsoft Configuration Manager** (in precedenza SCCM) per distribuire gli aggiornamenti da una console centrale. Configura e sincronizza un punto di aggiornamento software, poi attendi che i client eseguano l’analisi e segnalino il proprio stato. Prima di ampliare la distribuzione, controlla gli aggiornamenti installati e gli errori di analisi nella raccolta pilota.

Un sistema di gestione delle patch offre diversi vantaggi, tra cui:

- **Distribuzione automatica delle patch:** automatizza la distribuzione e riduce il tempo e il lavoro necessari per aggiornare i sistemi.
- **Gestione centralizzata:** offre una console unica per monitorare e distribuire le patch su più sistemi.
- **Report e conformità:** aiuta a verificare che i sistemi siano aggiornati e conformi alle politiche di sicurezza.

Un sistema di gestione delle patch semplifica la distribuzione e aiuta a mantenere aggiornati tutti i sistemi, riducendo il rischio di violazioni di sicurezza e interruzioni.```

______

## Conclusione

Installare gli **aggiornamenti cumulativi di sicurezza** in Windows è essenziale per proteggere il sistema. Segui i passaggi e le pratiche consigliate in questo articolo per installare correttamente gli aggiornamenti e mantenere il sistema aggiornato. Esegui sempre il backup dei dati prima di installare gli aggiornamenti e prova regolarmente le patch in ambienti non di produzione prima di distribuirle in produzione. Queste pratiche riducono il rischio di attacchi informatici e aiutano a mantenere il sistema protetto.

## Riferimenti:

[1] Microsoft. (2021, 12 gennaio). Security Update Guide. Consultato il 22 marzo 2023 su https://msrc.microsoft.com/update-guide/

[2] Microsoft. Introduzione agli aggiornamenti software in Configuration Manager. https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction

[3] Acronis. (2022). Acronis True Image. Consultato il 22 marzo 2023 su https://www.acronis.com/en-us/products/true-image/

[4] EaseUS. (2022). Todo Backup. Consultato il 22 marzo 2023 su https://www.easeus.com/backup-software/

[5] National Institute of Standards and Technology. (2022, 10 febbraio). Guide to Enterprise Patch Management Technologies. Consultato il 22 marzo 2023 su https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-40r3.pdf

[6] National Cyber Security Centre. (2021). 10 Steps to Cyber Security. Consultato il 22 marzo 2023 su https://www.ncsc.gov.uk/guidance/10-steps-to-cyber-security
