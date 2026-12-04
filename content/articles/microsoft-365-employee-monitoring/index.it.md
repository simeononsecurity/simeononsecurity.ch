---
title: "Cosa vede il tuo datore di lavoro in Microsoft 365: Teams, file e Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Scopri chi vede presenze in Teams, file di lavoro, chat eliminate e prompt di Copilot in Microsoft 365, e cosa cambia su un dispositivo gestito."
genre: ["Privacy", "Sicurezza informatica"]
tags: ["Microsoft 365", "monitoraggio dei dipendenti", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "Illustrazione editoriale di un portatile con pannelli separati per attività, riunioni e documenti"
coverCaption: ""
---

Il tuo datore di lavoro dispone di diversi modi per vedere **attività e contenuti nel tuo account di lavoro Microsoft 365**. L'organizzatore di una riunione Teams potrebbe vedere quando ti sei collegato. Chi ricopre un ruolo di reportistica assegnato potrebbe vedere il numero dei tuoi messaggi, mentre un responsabile delle indagini di conformità con le autorizzazioni necessarie potrebbe recuperare i messaggi conservati secondo un criterio di conservazione. Ogni vista risponde a uno scopo diverso e dipende da **chi ha accesso, quali impostazioni si applicano e quali dati esistono ancora**. [Report sull'utilizzo di Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Criteri di partecipazione alle riunioni di Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## Chi vede cosa in Microsoft 365?

Parti dal **ruolo della persona e dalla domanda a cui cerca di rispondere**. Un responsabile che ha organizzato una riunione accede ai dati in qualità di organizzatore. Lo stesso responsabile ha bisogno di autorizzazioni separate per vedere report nominativi sull'utilizzo o cercare contenuti conservati.

| Funzionalità di Microsoft 365 | Chi può accedervi in genere | Cosa mostra |
|---|---|---|
| **Adoption Score** (punteggio di adozione) | Ruoli di amministratore e lettore idonei | Adozione a livello di organizzazione e aggregati facoltativi per gruppo |
| **Report sull'utilizzo** | Ruoli di reportistica assegnati e ruoli di amministratore idonei | Conteggi delle attività e date dell'ultima attività, con nomi nascosti per impostazione predefinita |
| **Presenze in Teams** | Organizzatore e co-organizzatori idonei | Presenze e orari quando i criteri lo consentono |
| **Viva Insights** | Responsabili e dirigenti abilitati | Modelli aggregati di collaborazione, soggetti a soglie di privacy |
| **Purview Audit** | Utenti autorizzati per l'audit | Registrazioni degli eventi supportati |
| **Purview eDiscovery** | Investigatori autorizzati | Contenuti ricercabili nell'ambito dell'indagine |

*In caso di un episodio specifico, chiedi quale funzionalità ha prodotto il dato prima di trarre conclusioni da un conteggio, un timestamp o un risultato di ricerca.*

## Come leggere attività e presenze di Teams

### Adoption Score e report nominativi sull'utilizzo

**Adoption Score** riassume come un'organizzazione usa Microsoft 365. Microsoft supporta anche report facoltativi a livello di gruppo, ad esempio per reparto o area geografica. Il **report Teams User Activity** è un report distinto con conteggi per utente di messaggi nelle chat private, post e risposte nei canali, chiamate e riunioni. [Panoramica di Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Controlli della privacy di Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Report Teams User Activity](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

Per impostazione predefinita, Microsoft nasconde nei report sull'utilizzo **gli identificativi di utenti, gruppi e siti**. Un amministratore globale può modificare questa impostazione. Il ruolo **Usage Summary Reports Reader** continua a ricevere riepiloghi privi di dettagli sugli utenti. Microsoft dichiara che i report diventano in genere disponibili entro 24-72 ore. [Ruoli e impostazioni di privacy dei report sull'utilizzo](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

Presta attenzione alla **durata audio** nel report di Teams. Microsoft definisce il campo come il tempo di partecipazione alle chiamate o riunioni durante le quali l'utente ha inviato o ricevuto audio. Un valore di 45 minuti dice poco su quanto a lungo una persona abbia parlato. [Definizioni delle metriche di Teams](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### Presenze alle riunioni e qualità delle chiamate

I **report sulle presenze** riguardano singole riunioni. Un amministratore di Teams stabilisce se i report sono disattivati, sempre attivi o lasciati alla scelta dell'organizzatore. Quando un report è disponibile, possono accedervi l'organizzatore e i co-organizzatori idonei. [Criteri per le presenze alle riunioni](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Accesso di organizzatori e co-organizzatori](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

Due impostazioni distinte determinano **l'inclusione dei partecipanti** e **i relativi dettagli**. Con **Identify me in attendance reports**, i partecipanti scelgono se comparire quando i criteri applicabili consentono loro di scegliere. L'impostazione dei dettagli stabilisce se il report include orari di ingresso e uscita e durata, oppure soltanto l'elenco dei presenti. [Opzioni dei criteri sulle presenze](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

In caso di chiamata disturbata, i team di supporto usano **Call Quality Dashboard** per esaminare le tendenze di qualità più ampie e **Call Analytics** per diagnosticare singole chiamate o riunioni. L'accesso varia in base al ruolo Teams. Questi strumenti aiutano a indagare una connessione scadente; il report sulle presenze indica chi si è collegato alla riunione. [Configurazione e ruoli di Call Quality Dashboard](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**Esempio:** in una riunione di progetto immaginaria, un report mostra che un partecipante è entrato alle 10:04 ed è uscito alle 10:26. La riga registra **22 minuti di connessione** per la sessione mostrata. Per confermare chi ha accettato il lavoro successivo, controlla gli appunti della riunione o il registro delle attività. Il report sulle presenze risponde a un'altra domanda.

### Cosa mostra Viva Insights a un responsabile

**Viva Insights** mostra ai responsabili e dirigenti abilitati modelli aggregati di collaborazione, come il tempo trascorso in riunione. Microsoft distingue tra **dimensione minima del team**, che contribuisce a determinare l'idoneità del responsabile, e **dimensione minima del gruppo**, che sopprime i risultati dei gruppi sotto la soglia nelle viste interessate. Microsoft indica cinque come minimo per queste impostazioni e consente soglie superiori. L'accesso dei responsabili dipende anche dalla configurazione. [Impostazioni dei responsabili di Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Protezioni della privacy di Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**Esempio:** se l'organizzazione imposta la dimensione minima del gruppo a otto e, in una settimana, solo sei persone del gruppo risultano attive in Outlook e Teams, Viva sopprime l'informazione organizzativa nelle viste che applicano la soglia. Un aggregato relativo a un gruppo attivo più ampio potrebbe aiutare a discutere delle riunioni ricorrenti. Per valutare il contributo individuale, usa **risultati del lavoro e conversazioni con il personale**.

## Che cosa succede ai file e ai messaggi eliminati?

### Registri di audit e contenuti ricercabili

**Microsoft Purview Audit** registra le azioni supportate. Per esempio, un investigatore con autorizzazioni di audit potrebbe cercare un download da SharePoint e controllare l'operazione registrata, l'utente, il timestamp e l'elemento. **eDiscovery** cerca contenuti, come messaggi o documenti, nelle posizioni supportate. L'accesso dipende dalle autorizzazioni assegnate e dall'ambito del caso. [Attività di audit](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [Proprietà dei record di audit](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [Autorizzazioni eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-permissions)

L'impostazione predefinita di **Audit (Standard)** è 180 giorni. Con **Audit (Premium)**, i record di audit di Exchange Online, SharePoint, OneDrive e Microsoft Entra degli utenti idonei hanno una conservazione predefinita di un anno. Per le altre attività, in genere la durata predefinita è di 180 giorni. Se applicabili, i criteri personalizzati di conservazione degli audit hanno la precedenza. [Criteri di conservazione degli audit Purview](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

Questi periodi riguardano i **record degli eventi**. Il documento o la chat sottostanti seguono regole proprie.

{{< figure src="purview-audit-retention-comparison.webp" alt="Grafico a barre che confronta l'impostazione predefinita di 180 giorni di Audit Standard con quella di un anno per i carichi di lavoro idonei in Premium" caption="Il carico di lavoro, la licenza dell'utente e i criteri personalizzati determinano il periodo di conservazione degli audit applicabile" >}}

### Versioni di SharePoint e OneDrive di un ex dipendente

La **cronologia delle versioni** conserva le versioni precedenti di un file entro i limiti di SharePoint e OneDrive. Aiuta a rispondere alla domanda: «Che cosa conteneva il file prima di questa modifica?». Il **registro di audit** aiuta a rispondere a: «Quale account ha eseguito un'azione supportata su questo file?». L'accesso al file stesso dipende dalle autorizzazioni di condivisione e dalle procedure amministrative. [Limiti della cronologia delle versioni di SharePoint e OneDrive](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

Quando un dipendente se ne va, la **delega OneDrive** potrebbe consentire al responsabile di accedere dopo l'eliminazione dell'account. Microsoft documenta che, se configurata, per impostazione predefinita la delega automatica avviene al responsabile indicato, con la possibilità di scegliere un secondo proprietario. Il periodo predefinito di conservazione di OneDrive dopo l'eliminazione dell'account è di 30 giorni ed è configurabile. [Conservazione ed eliminazione in OneDrive](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### Chat Teams eliminate

Eliminare un messaggio rimuove la copia visibile da Teams. Un **criterio di conservazione o un blocco eDiscovery** potrebbe conservare una copia per la conformità che gli investigatori autorizzati potrebbero ancora trovare. La durata dipende dal criterio o dal blocco applicabile. Un file condiviso in Teams ha un ciclo di vita distinto in SharePoint o OneDrive. [Conservazione per Teams](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [Ricerca di contenuti Teams in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="Diagramma in cui un messaggio Teams eliminato scompare dalla chat mentre un blocco conserva una copia di conformità ricercabile" >}}

## Chi vede i prompt di Microsoft 365 Copilot?

**Microsoft 365 Copilot** rispetta l'accesso dell'utente connesso ai contenuti dell'organizzazione. Per esempio, se una bozza di criteri SharePoint è già condivisa con tutti nell'organizzazione, Copilot potrebbe mostrarla a chi vi ha accesso. Quando indaghi su un risultato inatteso, controlla **chi è autorizzato ad aprire il file**. [Privacy dei dati e autorizzazioni di accesso di Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

I **record delle interazioni Copilot** seguono regole separate. I record di audit descrivono l'attività e le risorse consultate. Microsoft documenta che il testo di prompt e risposte viene archiviato in una cartella nascosta nella cassetta postale Exchange dell'utente; gli investigatori autorizzati possono cercare contenuti idonei tramite eDiscovery. I **criteri di conservazione** regolano la conservazione e l'eliminazione delle interazioni incluse. [Architettura di audit di Copilot](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [Dati Copilot in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Criteri di conservazione Copilot](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## Un portatile personale cambia ciò che vede il datore di lavoro?

Anche un dispositivo personale genera **attività sull'account di lavoro** quando accedi e usi Teams, OneDrive o altri servizi aziendali. I registri di accesso di Microsoft Entra riguardano l'autenticazione e includono l'utente, l'applicazione e l'esito dell'accesso. [Registri di accesso Microsoft Entra](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

L'**iscrizione a Intune** rende visibili al personale autorizzato identificativi del dispositivo come modello e numero di serie. Microsoft indica che la cronologia di navigazione personale non rientra tra le informazioni rese visibili dall'iscrizione. Questa descrizione riguarda solo la visibilità dell'iscrizione. Per altre informazioni sulle regole di lavoro che riguardano i dispositivi personali, consulta la [guida alle policy BYOD](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/). [Visibilità dell'iscrizione a Intune](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

Su un endpoint coperto da **Microsoft Defender for Endpoint**, gli analisti di sicurezza con le autorizzazioni necessarie potrebbero vedere eventi di connessione di rete. La tabella documentata `DeviceNetworkEvents` include un campo per un URL o dominio remoto. Una connessione registrata potrebbe provenire da un'applicazione o da un processo in background. Prima di interpretarla come navigazione di una persona, controlla il processo che l'ha avviata. [Campi degli eventi di rete Defender](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Accesso a Defender Advanced Hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teams ti osserva | Ecco cosa vede" enable="true" >}}

## Che cosa chiedere a IT o alle risorse umane

1. **Trova l'informativa sulla privacy del luogo di lavoro.** Chiedi quali servizi Microsoft 365 e strumenti per dispositivi raccolgono dati, per quali scopi l'organizzazione li usa e chi vede i record nominativi.
2. **Chiedi informazioni sull'azione specifica.** Per una riunione Teams, controlla i criteri sulle presenze e l'accesso dell'organizzatore. Per una chat eliminata o un'interazione Copilot, chiedi informazioni sulla conservazione e sugli eventuali blocchi.
3. **Controlla separatamente l'iscrizione del dispositivo.** Se è iscritto a Intune, apri **Company Portal → Device Details** per verificare come l'organizzazione lo classifica. Chiedi inoltre a IT quali strumenti di sicurezza o profili di lavoro si applicano.
4. **Se sei un responsabile, parti dalla decisione da prendere.** Usa la vista meno dettagliata adeguata al problema. Per esempio, controlla se le riunioni ricorrenti occupano più tempo del previsto prima di chiedere i dati nominativi delle presenze.

Per i luoghi di lavoro nel Regno Unito, l'**Information Commissioner’s Office** illustra base giuridica, trasparenza, necessità e proporzionalità nelle proprie indicazioni sul monitoraggio dei lavoratori. Microsoft fornisce inoltre **indicazioni sulle valutazioni d'impatto della protezione dei dati per Office 365** alle organizzazioni che valutano come distribuire e usare il servizio. Parti dalle regole e dalle informative applicabili al tuo luogo di lavoro. [Indicazioni ICO sul monitoraggio dei lavoratori](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Indicazioni Microsoft per i titolari del trattamento Office 365](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

**Chiedi il nome del report o del criterio** ogni volta che qualcuno afferma che Microsoft 365 registra un'attività. La risposta indica quali ruoli hanno accesso, che cosa misura il record e se l'organizzazione conserva ancora il contenuto sottostante.

## Riferimenti

- [Report Microsoft 365 e impostazioni di privacy degli identificativi](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Criteri di presenza e partecipazione di Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Protezione della privacy di Microsoft Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) e [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Dati, privacy e sicurezza di Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [Protezione dei dati e monitoraggio dei lavoratori, Information Commissioner’s Office del Regno Unito](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teams ti osserva | Ecco cosa vede, The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
