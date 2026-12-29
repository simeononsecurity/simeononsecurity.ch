---
title: "Oggetti Criteri di gruppo (GPO): una guida al controllo di Windows"
date: 2023-06-11
toc: true
draft: false
description: "Come i GPO di Windows raggiungono utenti e computer, con un esempio pratico e una verifica con GPResult."
genre:
- Gestione della Rete
- Oggetti Criteri di gruppo
- GPO
- Amministrazione Windows
- Infrastruttura IT
- Sicurezza di Rete
- Active Directory
- Gestione della Configurazione
- Gestione delle Group Policy
- Ottimizzazione della Rete
tags:
- GPO
- Oggetti Criteri di gruppo
- Gestione della Rete
- Amministrazione Windows
- Active Directory
- Gestione della Configurazione
- Sicurezza di Rete
- Gestione delle Group Policy
- Ottimizzazione della Rete
- Infrastruttura IT
- Gestione Efficace della Rete
- Ottimizzazione delle Impostazioni di Rete
- Politiche di Sicurezza Avanzate
- Semplificazione delle Operazioni
- Best Practice per le Group Policy
- Risoluzione dei Problemi dei GPO
- Gerarchia e Ereditarietà dei GPO
- Console di Gestione delle Group Policy
- Strumenti per la Gestione della Rete
- Consigli per la Risoluzione dei Problemi dei GPO
cover: /img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp
coverAlt: Un'immagine in stile simbolico che illustra una rete di ingranaggi interconnessi, simbolo di una gestione e ottimizzazione efficiente della rete.
coverCaption: 'Sblocca il Potere dei GPO: semplifica oggi la gestione della tua rete!'
lastmod: 2026-12-29
---
## GPO 101: Tutto ciò che devi sapere sugli oggetti Criteri di gruppo

**Un oggetto Criteri di gruppo (GPO)** è un insieme di impostazioni dei criteri di Windows che gestisci centralmente nei **Servizi di dominio Active Directory (AD DS)**. Come applichi un'impostazione del desktop a un utente e una del firewall a un computer? Collega ogni GPO dove si trova l'account di destinazione. L'esempio pilota mostra come verificare entrambi i risultati con `gpresult`.

{{< youtube id="rEhTzP-ScBo" >}}

### Cosa sono i GPO e come funzionano?

Un GPO di dominio contiene due sezioni. **Configurazione computer** gestisce le impostazioni del dispositivo, come le regole del firewall, e viene in genere elaborata all'avvio. **Configurazione utente** gestisce le impostazioni dell'utente connesso, come il comportamento del desktop, e viene in genere elaborata all'accesso. Windows aggiorna in background anche i criteri applicabili. Con l'elaborazione predefinita, l'account computer e l'account utente hanno ciascuno un ambito determinato dalla rispettiva posizione in Active Directory.

#### Esempio pratico: applicare criteri a un utente e a un computer

In un dominio di test, inserisci l'account utente `ana` in `OU=PilotUsers` e l'account del computer aggiunto al dominio `PC-01` in `OU=PilotComputers`. Lascia disattivata l'elaborazione loopback e verifica che entrambi i collegamenti siano abilitati e che gli account previsti superino i filtri.

1. Nella **Console Gestione Criteri di gruppo (GPMC)**, collega `Pilot-User` a `OU=PilotUsers`. In **Configurazione utente**, abilita l'impostazione che rimuove il comando Esegui dal menu Start.
2. Collega `Pilot-Computer` a `OU=PilotComputers`. In **Configurazione computer**, abilita Windows Firewall per il profilo di dominio.
3. Riavvia `PC-01` e accedi come `ana`. Esegui `gpresult /scope user /r` nella sessione di Ana. Da un prompt con privilegi elevati su `PC-01`, esegui `gpresult /scope computer /r`. Cerca `Pilot-User` nei risultati utente e `Pilot-Computer` nei risultati computer.

Se un utente esterno a `PilotUsers` accede a `PC-01`, il GPO del computer continua ad applicarsi. Se Ana accede a un computer idoneo del dominio esterno a `PilotComputers`, continua a ricevere il GPO utente. Sui dispositivi condivisi, come i chioschi, fa eccezione l'[elaborazione loopback](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing#loopback-processing-mode). In modalità di unione Windows usa anche l'elenco dei GPO del computer per determinare le impostazioni utente. In modalità di sostituzione lo usa al posto dell'elenco dell'utente.

I GPO offrono un'ampia configurabilità, permettendo agli amministratori di definire impostazioni in vari ambiti, come:

1. **Criteri di sicurezza**. Usa i GPO per configurare Windows Firewall, l'assegnazione dei diritti utente e le opzioni di sicurezza.

2. **Installazione e Configurazione del Software**: I GPO facilitano l'installazione e la configurazione automatica di pacchetti software sui computer target. Gli amministratori possono definire GPO che specificano quali applicazioni software devono essere distribuite e installate automaticamente sui computer all'interno del dominio. Questa capacità semplifica le attività di gestione del software e garantisce configurazioni software coerenti in tutta la rete.

3. **Impostazioni del Desktop**: I GPO permettono agli amministratori di definire e applicare impostazioni del desktop sui computer in rete. Queste impostazioni possono includere sfondi del desktop, configurazioni dello screensaver, preferenze della barra delle applicazioni e altri aspetti visivi o funzionali dell'ambiente desktop. Utilizzando i GPO per le impostazioni del desktop, le organizzazioni possono mantenere un'esperienza utente standardizzata sui loro computer in rete.

4. **Script di Accesso**: I GPO possono essere utilizzati per eseguire script di accesso, che sono insiemi di istruzioni che vengono eseguite quando un utente accede al proprio computer. Gli script di accesso possono svolgere varie azioni, come mappare unità di rete, connettersi a risorse di rete, eseguire comandi o configurare impostazioni specifiche per l'utente. Questo consente agli amministratori di automatizzare attività e configurazioni specifiche dell'utente durante il processo di accesso.

La versatilità e la potenza dei GPO li rendono uno strumento vitale per una gestione efficiente della rete, un'applicazione coerente delle politiche e un'amministrazione semplificata. Per approfondire i GPO e imparare a sfruttarli efficacemente, puoi fare riferimento alla [documentazione ufficiale Microsoft sulle Group Policy](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview).

### Vantaggi dell'uso dei GPO

**Gli oggetti Criteri di gruppo (GPO)** offrono numerosi vantaggi nella gestione e configurazione delle impostazioni all'interno della tua rete. Ecco alcuni dei principali benefici:

1. **Gestione e Configurazione Centralizzata**: I GPO ti permettono di gestire e configurare centralmente le impostazioni per gruppi di computer o utenti nella tua rete. Questo approccio centralizzato semplifica l'amministrazione e fa risparmiare tempo e fatica, soprattutto nelle reti più grandi. Invece di configurare manualmente le impostazioni su ogni computer o account utente, puoi definire le politiche una sola volta e farle applicare automaticamente ai destinatari rilevanti.

2. **Applicazione Coerente delle Politiche**: Con i GPO puoi applicare politiche e impostazioni in modo coerente in tutta la rete. Definendo le politiche a livello di dominio o unità organizzativa (OU), puoi assicurarti che tutti i computer e gli utenti rispettino le configurazioni specificate. Questa coerenza migliora la sicurezza e riduce il rischio di vulnerabilità o configurazioni errate che possono portare a violazioni della sicurezza o problemi operativi.

3. **Automazione delle attività di gestione della rete**: Le GPO consentono di automatizzare varie attività di gestione della rete, semplificando le operazioni e garantendo coerenza. Ad esempio, puoi utilizzare le GPO per automatizzare **l'installazione e la configurazione del software**, permettendoti di distribuire pacchetti software ai computer target senza intervento manuale. Inoltre, puoi applicare **impostazioni del desktop** come sfondo, salvaschermo e opzioni di sicurezza su tutta la rete. Le GPO consentono anche l'esecuzione di **script di accesso** che eseguono azioni specifiche quando gli utenti effettuano il login, come mappare unità di rete o eseguire comandi personalizzati.

Sfruttando la potenza delle GPO, puoi ottenere una gestione efficiente, un'applicazione coerente delle policy e una semplificazione dell'automazione delle attività di gestione della rete. Questo porta infine a una maggiore produttività, sicurezza e stabilità all'interno del tuo ambiente di rete.

Per saperne di più sulle GPO e sulle loro funzionalità, puoi fare riferimento alla [documentazione ufficiale Microsoft sulle Group Policy](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview).


### Gerarchia e ereditarietà delle GPO

Windows elabora i Criteri di gruppo in questo ordine predefinito. **Criteri locali → sito → dominio → OU padre → OU figlia**. Un'**unità organizzativa (OU)** è un contenitore di Active Directory per oggetti come gli account utente e computer. Il GPO risiede a livello di dominio. I suoi collegamenti determinano dove Windows lo prende in considerazione per l'applicazione.

Per esempio, se colleghi un GPO alla OU `Marketing`, gli account idonei nella OU figlia `Design` in genere lo ereditano. Se un GPO collegato a `Design` configura la stessa impostazione, in genere prevale il GPO della OU figlia. Un **collegamento forzato** o il **blocco dell'ereditarietà** modificano queste regole. I filtri di sicurezza e WMI restringono ulteriormente i destinatari del GPO collegato.

Consulta la [guida Microsoft all'elaborazione dei Criteri di gruppo](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing) per l'ordine di precedenza e le eccezioni.


### Group Policy Management Console (GPMC)
La **Group Policy Management Console (GPMC)** è uno strumento potente che facilita la gestione degli **oggetti Criteri di gruppo (GPO)** nella tua rete. Fornisce un'interfaccia grafica intuitiva per creare, modificare e gestire le GPO in modo efficiente.

Con la GPMC, puoi eseguire varie attività relative alla gestione delle GPO, tra cui:

1. **Visualizzare e gestire la gerarchia delle GPO**: La GPMC ti permette di visualizzare e navigare nella gerarchia delle GPO nella tua rete. Puoi facilmente comprendere la relazione tra le diverse GPO e il loro collegamento alle **Unità Organizzative (OU)**.
2. **Creare e modificare le GPO**: La GPMC offre opzioni intuitive per creare nuove GPO. Ad esempio, puoi cliccare con il tasto destro su un'OU e selezionare "Crea una GPO in questo dominio e collegala qui." Questo ti consente di associare facilmente le GPO a OU specifiche. Una volta create, puoi modificare le GPO selezionandole nella GPMC e cliccando sul pulsante "Modifica".
3. **Collegare le GPO alle OU**: La GPMC ti consente di collegare le GPO a OU specifiche, assicurando che le policy e le impostazioni definite nelle GPO vengano applicate ai computer e agli utenti corrispondenti all'interno di quelle OU. Questo meccanismo di collegamento aiuta a implementare configurazioni mirate per diversi gruppi nella tua rete.
4. **Visualizzare lo stato e le impostazioni delle GPO**: La GPMC fornisce informazioni complete sullo stato e sulle impostazioni delle tue GPO. Puoi facilmente verificare le policy applicate, le configurazioni e i dettagli di ereditarietà per ogni GPO. Questa visibilità ti permette di convalidare e risolvere efficacemente i problemi di distribuzione delle GPO.
5. **Delegare le attività di gestione delle GPO**: La GPMC supporta la delega delle attività di gestione delle GPO ad altri amministratori. Questa funzionalità ti consente di distribuire responsabilità e semplificare i processi di gestione delle GPO all'interno della tua organizzazione.

Installa GPMC come funzionalità di Windows Server o tramite gli **Strumenti di amministrazione remota del server (RSAT)** su un client Windows supportato. Consulta la [guida Microsoft all'installazione e alla gestione di GPMC](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console).


### Creazione e modifica delle GPO
Creare e modificare gli **oggetti Criteri di gruppo (GPO)** è un processo relativamente semplice utilizzando la **Group Policy Management Console (GPMC)**. Per creare una nuova GPO, basta cliccare con il tasto destro sull'OU dove vuoi collegare la GPO e selezionare "Crea una GPO in questo dominio e collegala qui." Puoi quindi assegnare un nome alla GPO e configurarne le impostazioni.
Per esempio, collega un GPO del firewall a una OU di test che contiene account computer. Imposta le opzioni del firewall in **Configurazione computer** e verifica il risultato su un computer pilota prima di ampliare l'ambito del collegamento.

Per modificare un GPO, basta selezionare il GPO nel GPMC e cliccare sul pulsante "Modifica". Questo aprirà l'**Editor Criteri di Gruppo**, che consente di configurare le impostazioni nel GPO. All'interno dell'Editor Criteri di Gruppo, puoi navigare tra le diverse categorie di criteri e modificare le impostazioni in base alle tue esigenze.
Ad esempio, supponiamo che tu abbia un GPO esistente che definisce le impostazioni del desktop per un gruppo di utenti. Puoi selezionare il GPO nel GPMC, cliccare sul pulsante "Modifica" e poi navigare alla sezione "Configurazione utente" nell'Editor Criteri di Gruppo. Da lì, puoi modificare varie impostazioni relative all'ambiente desktop, come sfondo, salvaschermo o reindirizzamento delle cartelle.

Quando crei e modifichi i GPO, è importante seguire le **best practice** per garantire che i tuoi GPO siano efficaci ed efficienti. Questo include **testare i GPO** in un ambiente non di produzione prima di distribuirli nella rete e **documentare le configurazioni dei GPO** per riferimento futuro. Seguire queste pratiche aiuta a minimizzare il rischio di conseguenze indesiderate e assicura che i tuoi GPO siano allineati ai requisiti della tua rete.

Per informazioni più dettagliate sulla creazione e modifica dei GPO, puoi fare riferimento alla [documentazione ufficiale Microsoft](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console).

### Impostazioni e configurazioni comuni dei GPO

Quando si parla degli **oggetti Criteri di gruppo (GPO)**, esistono molte impostazioni e configurazioni che possono essere utilizzate per gestire e controllare la tua rete. Ecco alcune delle impostazioni e configurazioni più comuni:

- **Criteri di sicurezza**. Usa i GPO per configurare Windows Firewall, l'assegnazione dei diritti utente e le opzioni di sicurezza.

- **Installazione e configurazione software**: i GPO offrono un meccanismo potente per **distribuire applicazioni** e **configurare le impostazioni delle applicazioni** sui computer in rete. Puoi usare i GPO per installare automaticamente pacchetti software, personalizzare le impostazioni delle applicazioni e garantire configurazioni software coerenti in tutta la rete. Ad esempio, puoi distribuire strumenti di produttività come Microsoft Office o applicazioni specifiche per il tuo settore.

- **Impostazioni desktop**: con i GPO puoi definire e applicare **impostazioni desktop** sui computer in rete. Questo include la configurazione dello sfondo del desktop, del salvaschermo, delle preferenze della barra delle applicazioni e altro. Applicando impostazioni desktop standardizzate, puoi garantire un'esperienza utente coerente e mantenere un aspetto visivo uniforme in tutta l'organizzazione.

- **Script di accesso**: i GPO consentono l'esecuzione di **script di accesso** quando gli utenti effettuano il login sui loro computer. Questi script possono eseguire varie azioni, come mappare unità di rete, connettersi a risorse, eseguire comandi o configurare impostazioni specifiche per l'utente. Gli script di accesso automatizzano attività ripetitive e permettono di personalizzare l'ambiente utente durante l'accesso.

- **Impostazioni di Microsoft Edge**. Usa i modelli amministrativi di Edge per gestire opzioni come la pagina iniziale e le impostazioni del proxy. Consulta la [guida Microsoft alla configurazione di Edge con i Criteri di gruppo](https://learn.microsoft.com/en-us/deployedge/configure-microsoft-edge).

- **Impostazioni di Windows Update**: i GPO permettono di configurare le **impostazioni di Windows Update** sui computer in rete. Puoi specificare politiche di aggiornamento automatico, pianificare l'installazione degli aggiornamenti e controllare il comportamento degli aggiornamenti. Questo assicura che i computer della rete rimangano aggiornati con le ultime patch di sicurezza e aggiornamenti delle funzionalità.

Microsoft spiega come l'[ambito e il filtro dei Criteri di gruppo](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope) determinano a chi si applicano queste impostazioni.

Utilizzando la potenza dei GPO e personalizzando queste impostazioni per adattarle agli obiettivi della tua organizzazione, puoi stabilire un ambiente di rete ben gestito e controllato, su misura per le tue esigenze specifiche.

### Risoluzione dei problemi dei GPO

Inizia dal computer e dall'utente interessati. I risultati mostrano quali criteri Windows ha applicato alla sessione e al dispositivo.

- **Manca un GPO**. Nella sessione dell'utente interessato, esegui `gpresult /scope user /r`. Per i criteri computer, esegui `gpresult /scope computer /r` da un prompt con privilegi elevati sul dispositivo interessato. Se il GPO non compare, controlla la OU dell'account, lo stato del collegamento, la sezione pertinente del GPO ed eventuali filtri di sicurezza o WMI.
- **Prevale l'impostazione sbagliata**. Usa un report HTML di GPResult per individuare l'impostazione effettiva e il GPO che prevale. In GPMC, **Risultati Criteri di gruppo** mostra i risultati osservati e **Modellazione Criteri di gruppo** simula le modifiche proposte.
- **I risultati differiscono tra controller di dominio**. Controlla la replica del contenitore del GPO in Active Directory e quella dei relativi file in SYSVOL.

Usa la [guida alla risoluzione dei problemi con GPResult](/articles/gpresult-troubleshoot-group-policy/) per generare un report HTML e interpretare i criteri mancanti o negati. Per confrontare i report prima e dopo ogni modifica, segui [l’esercitazione con GPResult in una sola unità organizzativa di test](/articles/group-policy-not-applying-gpresult/).

Segui la [guida Microsoft alla risoluzione dei problemi dei Criteri di gruppo](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) per raccogliere il report GPResult e controllare il registro eventi dei Criteri di gruppo. Il [riferimento del comando `gpresult`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) elenca le opzioni del report.

### Migliori pratiche per la gestione delle GPO

Per massimizzare l'efficacia e l'efficienza dei tuoi **oggetti Criteri di gruppo (GPO)**, devi seguire le **migliori pratiche per la gestione delle GPO**. Attenendoti a queste pratiche, puoi assicurare il corretto svolgimento delle tue **attività di gestione della rete**. Ecco alcune pratiche consigliate:

- **Testa le GPO in un ambiente non di produzione**: Prima di distribuire le GPO nella rete di produzione, devi **testarle in un ambiente non di produzione**. Questo ti permette di identificare e correggere eventuali problemi o conflitti prima che impattino la rete live.

- **Documenta le configurazioni delle GPO**: **Documentare le configurazioni delle tue GPO** è essenziale per riferimenti futuri e per la risoluzione dei problemi. Questa documentazione dovrebbe includere dettagli come lo **scopo della GPO**, le sue **impostazioni** e eventuali **dipendenze o requisiti**.

- **Usa nomi descrittivi**: Assegna **nomi descrittivi e significativi** alle tue GPO. Nomi chiari e intuitivi facilitano l'identificazione dello scopo o della funzione di ogni GPO, specialmente quando gestisci molte GPO nella tua rete.

- **Usa i filtri per restringere l'ambito**. Il collegamento di un GPO definisce l'ambito iniziale. Il filtro di sicurezza limita gli utenti o i computer idonei in base alle autorizzazioni. Il filtro WMI valuta le condizioni sul computer di destinazione.

- **Evita la sovracomplessità delle GPO**: Sebbene le GPO offrano grande flessibilità, è importante **evitare di complicarle eccessivamente**. Includere troppe impostazioni o configurazioni in una singola GPO può renderne difficile la gestione e la risoluzione dei problemi. Considera invece di creare GPO separate per scopi o configurazioni diverse, mantenendo ogni GPO focalizzata su un insieme specifico di impostazioni.

Implementando queste migliori pratiche, puoi ottimizzare la gestione delle tue GPO, semplificare le attività di configurazione della rete e garantire un funzionamento coerente ed efficiente della tua rete.

Per ulteriori indicazioni sulle migliori pratiche di gestione delle GPO, puoi fare riferimento alla **documentazione ufficiale Microsoft sulla gestione delle Group Policy**. Questa risorsa fornisce informazioni dettagliate e raccomandazioni per aiutarti a gestire efficacemente le GPO nella tua rete.

## Conclusione

{{< figure src="gpo-hierarchy-inheritance-active-directory.webp" alt="Diagramma che mostra la gerarchia e l'ereditarietà dei GPO all'interno di un dominio Active Directory, dai GPO a livello di dominio fino ai GPO delle unità organizzative" >}}

In sintesi, gli **oggetti Criteri di gruppo (GPO)** offrono vantaggi significativi nella gestione e configurazione delle impostazioni all'interno di una rete Windows. Utilizzando la gerarchia e l'ereditarietà delle GPO, la Group Policy Management Console (GPMC) e seguendo le migliori pratiche, puoi gestire efficacemente le GPO e mantenere la coerenza nella tua rete.

Le GPO forniscono un controllo centralizzato su aspetti critici come le **politiche di sicurezza**, le **installazioni software** e le **impostazioni del desktop**. Questo livello di controllo aiuta a far rispettare configurazioni standardizzate, migliorare la sicurezza e semplificare le attività di gestione della rete.

Scegli dove collegare il GPO in base alla posizione dell'account di destinazione. Con l'elaborazione predefinita, usa la OU dell'account computer per le impostazioni del dispositivo e la OU dell'account utente per quelle dell'utente. Verifica entrambi i risultati su un computer pilota prima di estendere l'applicazione dei GPO.

La **Group Policy Management Console (GPMC)** è uno strumento potente che facilita la gestione e l'amministrazione delle GPO. Fornisce un'interfaccia completa per creare, modificare e collegare le GPO ai contenitori appropriati nella tua rete. Inoltre, la GPMC consente di eseguire attività avanzate come backup e ripristino, reportistica e delega delle autorizzazioni amministrative.

Quando risolvi problemi relativi alle GPO, strumenti come **GPResult** e **Group Policy Modeling** possono aiutarti a diagnosticare e risolvere i problemi. GPResult ti permette di visualizzare le impostazioni GPO applicate a un computer o utente specifico, mentre Group Policy Modeling consente di simulare l'applicazione delle GPO per identificare eventuali conflitti o discrepanze.

Seguendo le **migliori pratiche per la gestione delle GPO**, inclusi test in ambienti non di produzione, documentazione delle configurazioni, uso di nomi descrittivi, implementazione del filtraggio di sicurezza e evitamento della sovracomplessità, puoi ottimizzare l'efficacia e l'efficienza delle tue GPO.

In generale, le GPO aiutano gli amministratori IT a semplificare le attività di gestione della rete, far rispettare configurazioni coerenti e migliorare la sicurezza nelle reti Windows. Adottare le GPO e i relativi strumenti e migliori pratiche può migliorare significativamente l'amministrazione IT e contribuire a un ambiente di rete ben gestito.

Per ulteriori informazioni e indicazioni dettagliate sulla gestione delle GPO, puoi fare riferimento alla **documentazione ufficiale Microsoft sulle Group Policy**. Questa risorsa fornisce informazioni complete, esempi e migliori pratiche per assisterti nell'uso efficace delle GPO nella tua rete.

## Riferimenti

- [Panoramica delle Group Policy - Documentazione Microsoft](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview)
- [Console Gestione Criteri di gruppo (GPMC) su Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console)
- [Risoluzione dei problemi delle Group Policy - Documentazione Microsoft](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance)
- [Ambito e filtro dei Criteri di gruppo su Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope)
