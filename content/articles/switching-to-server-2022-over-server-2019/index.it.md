---
title: "Windows Server 2019 e 2022 a confronto e quando valutare il 2025"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Confrontate Windows Server 2022 e Server 2019 in termini di sicurezza, gestione, automazione, prestazioni e pianificazione dell'aggiornamento."
tags: ["Windows Server 2022", "Aggiornamento", "Aziende", "Sicurezza", "Gestione", "Automazione", "Prestazioni", "Scalabilità", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "Un'immagine di una sala server con file di server con Windows Server 2022. I server dovrebbero essere disposti in modo ordinato e ben illuminati, il che fa pensare a un'infrastruttura IT ben curata ed efficiente."
coverCaption: ""
---
## Introduzione

Con l'evoluzione della tecnologia, si evolve anche il software che utilizziamo per gestire le nostre aziende. Microsoft Windows Server esegue carichi aziendali su più versioni supportate. Confronta sicurezza, gestione e capacità di 2019 e 2022 prima di scegliere se passare a 2022 o 2025.

## Scegli tra 2019, 2022 e 2025

| Scelta | Quando conviene | Fine del supporto esteso Microsoft |
| --- | --- | --- |
| Mantieni [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) | Un’applicazione o un driver indispensabile impedisce il passaggio. Installa le patch e pianifica la migrazione. | 9 gennaio 2029 |
| Passa a [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) | Il fornitore supporta 2022 e non ha ancora certificato 2025. | 14 ottobre 2031 |
| Valuta [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) | Carico di lavoro, hardware e fornitore supportano la versione più recente oppure stai pianificando una nuova installazione. | 14 novembre 2034 |

[Date di manutenzione di Windows Server pubblicate da Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

__________________________________________________________________________________

### Funzioni di sicurezza migliorate

Uno dei motivi principali per effettuare l'aggiornamento a Windows Server 2022 è il miglioramento delle funzioni di sicurezza. Le [macchine virtuali schermate](https://learn.microsoft.com/en-us/windows-server/security/guarded-fabric-shielded-vm/guarded-fabric-and-shielded-vms) esistono già su Server 2019. Per i container Windows, Server 2022 consente l’autenticazione con account del servizio gestiti di gruppo (gMSA) su host esterni al dominio tramite identità portatile.

Windows Server 2022 abilita TLS 1.3 per impostazione predefinita a livello di protocollo. Le applicazioni devono supportarlo. Le protezioni Secured-core dipendono da hardware, firmware, driver e configurazione compatibili. Consulta le [novità di Windows Server 2022](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022).

[Microsoft Defender per endpoint](https://learn.microsoft.com/en-us/defender-endpoint/onboard-server), già Defender ATP, offre rilevamento e risposta alle minacce su 2019 e 2022. Registra nel servizio i server idonei.

__________________________________________________________________________________

### Gestione e automazione migliorate

La console centralizzata [Windows Admin Center](https://learn.microsoft.com/en-us/windows-server/manage/windows-admin-center/plan/installation-options) gestisce anche Server 2019. Questa piattaforma facilita agli amministratori la gestione e il monitoraggio dei server, nonché l'esecuzione di attività comuni come la creazione e la distribuzione di macchine virtuali. Su Server 2022 mostra anche lo stato Secured-core e consente di abilitare le funzioni supportate.

Automatizza aggiornamenti e backup su entrambe le versioni per ridurre il lavoro manuale e rendere coerenti le operazioni. Questo miglioramento dell'automazione può far risparmiare tempo e denaro alle aziende, in quanto riduce la necessità di interventi manuali e garantisce che le attività critiche vengano eseguite in modo coerente ed efficiente. Prova gli aggiornamenti, i backup e il ripristino sulla versione di destinazione.

__________________________________________________________________________________

### Prestazioni e scalabilità migliorate

Microsoft indica fino a 48 TB di memoria e 2.048 core logici su hardware supportato per Server 2022. Sono limiti per l’host. Misura la capacità di elaborazione e la latenza del tuo carico prima di prevedere un aumento delle prestazioni.

Per VM più grandi, Microsoft indica fino a 240 processori virtuali per VM di seconda generazione in Hyper-V su Server 2019 e fino a 1.024 su Server 2022. Entrambi gli host supportano fino a 1.024 VM in esecuzione per server. Controlla [i limiti di Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/maximum-scale-limits) e del sistema guest prima di dimensionare l’host.

__________________________________________________________________________________

## Verifica il percorso per ruolo e tipo di distribuzione

Per un server senza cluster, Microsoft indica gli aggiornamenti sul posto da 2019 a 2022 o direttamente a 2025 tramite supporto di installazione. Controlla ruolo, edizione, tipo di installazione e lingua nella [matrice di aggiornamento](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate).

Per un cluster di failover, l’aggiornamento in sequenza del sistema operativo avanza di una sola versione per volta, da 2019 a 2022 e poi a 2025. Verifica la procedura applicabile nella [matrice di ruoli e funzionalità](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features). Usa l’aggiornamento in sequenza solo per carichi idonei come Hyper-V in cluster o File server di scalabilità orizzontale. Per i cluster di failover in Azure Local, usa Lifecycle Manager.

La matrice dei ruoli indica sia l’aggiornamento sul posto sia la migrazione per Server DNS, Server DHCP e Server Web (IIS). Scegli la migrazione se devi spostare il ruolo su un altro host.

Per Active Directory Domain Services, Microsoft preferisce [aggiungere un nuovo controller di dominio e abbassare di livello quello precedente](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers). Per una VM di Azure, segui la [procedura di aggiornamento delle VM di Azure](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade) e verifica il requisito dei dischi gestiti.

## Conclusione

Server 2022 aggiunge funzioni di sicurezza, gestione e capacità per i carichi di lavoro che ne hanno bisogno. Confrontale con il supporto applicativo e prepara il ripristino.

Valuta prima 2025 per i carichi supportati. Usa 2022 quando serve per compatibilità e stabilisci una scadenza per ogni eccezione relativa a 2019. Prima di pianificare il passaggio, conferma il percorso, prova un ripristino e documenta i criteri di ritorno alla versione precedente.
