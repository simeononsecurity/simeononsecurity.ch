---
title: "Automazione della conformità STIG di Windows Server con gli script STIG"
date: 2020-09-09
lastmod: 2026-12-23
description: "Automazione STIG storica per Windows Server 2012 R2, 2016 e 2019 e indicazioni per valutare le baseline attuali."
---

## Ambito storico

Lo [script STIG per server Windows autonomi](https://github.com/simeononsecurity/Standalone-Windows-Server-STIG-Script) è un riferimento storico per automatizzare le impostazioni di sicurezza dei server meno recenti. Il README elenca queste baseline del sistema operativo:

- Windows Server 2012 R2: STIG V3R2
- Windows Server 2016: STIG V2R2
- Windows Server 2019: STIG V2R2

Si tratta di revisioni storiche, non di baseline attuali o prove di compatibilità con Windows Server 2022 o 2025. Non utilizzare sui server l'automazione separata per i client Windows 10/11.

## Valutare i requisiti attuali

Le guide tecniche di implementazione della sicurezza (STIG) descrivono requisiti di configurazione per prodotti e versioni specifici. L'automazione riduce le attività ripetitive, ma il completamento di uno script non dimostra la conformità. Verificare le impostazioni applicabili ai ruoli del server, all'hardware, alle applicazioni installate e ai criteri di sicurezza.

- Consultare il [catalogo STIG del DoD](https://www.cyber.mil/stigs) per i requisiti e le revisioni in vigore.
- Verificare l'edizione del sistema operativo e lo stato degli aggiornamenti di sicurezza secondo i [criteri del ciclo di vita Microsoft](https://learn.microsoft.com/en-us/lifecycle/).
- Confrontare le impostazioni con il [Microsoft Security Compliance Toolkit](https://www.microsoft.com/en-us/download/details.aspx?id=55319). Una baseline Microsoft non sostituisce lo STIG applicabile.

## Prima di modificare la configurazione

1. Esaminare il codice sorgente specifico del server e ogni modifica ai criteri. Non eseguire direttamente uno script scaricato.
2. Eseguire il backup dei criteri e dei dati esistenti e predisporre un piano di ripristino.
3. Prima della distribuzione in produzione, eseguire test in un ambiente isolato corrispondente al server di destinazione.
4. Dopo la distribuzione approvata, verificare il funzionamento dei servizi e i singoli controlli STIG. Documentare separatamente eccezioni e controlli manuali.

Lo script storico non è una guida di installazione verificata per le versioni moderne di Windows Server e non garantisce la conformità.
