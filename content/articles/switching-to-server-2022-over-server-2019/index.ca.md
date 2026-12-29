---
title: "Windows Server 2019 o 2022 i quan avaluar el 2025"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Compara Windows Server 2022 i Server 2019 en seguretat, gestió, automatització, rendiment i planificació de l'actualització."
tags: ["Windows Server 2022", "Actualització", "Empreses", "Seguretat", "Gestió", "Automatització", "Rendiment", "Escalabilitat", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "Una sala amb files de servidors que executen Windows Server 2022. Els servidors estan ben ordenats i il·luminats, com en una infraestructura de TI eficient i ben mantinguda."
coverCaption: ""
---

## Introducció

La tecnologia evoluciona, i també ho fa el programari que fem servir per gestionar les empreses. Microsoft Windows Server executa càrregues empresarials en diverses versions compatibles. Compareu 2019 i 2022 en seguretat, administració i capacitat abans de triar 2022 o 2025.

## Trieu entre 2019, 2022 i 2025

| Decisió | Quan convé | Fi del suport ampliat de Microsoft |
| --- | --- | --- |
| Manteniu [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) | Una aplicació o un controlador imprescindible impedeix el canvi. Continueu aplicant pedaços i fixeu una data de migració. | 9 de gener de 2029 |
| Passeu a [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) | El proveïdor suporta 2022 i encara no ha certificat 2025. | 14 d’octubre de 2031 |
| Avalueu [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) | La càrrega, el maquinari i el proveïdor admeten la versió nova o prepareu un desplegament nou. | 14 de novembre de 2034 |

[Dates de manteniment del Windows Server publicades per Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

__________________________________________________________________________________

### Funcions de seguretat millorades

Un motiu clau per actualitzar és la millora de la seguretat. Les [màquines virtuals protegides](https://learn.microsoft.com/en-us/windows-server/security/guarded-fabric-shielded-vm/guarded-fabric-and-shielded-vms) ja existeixen al Server 2019. Per als contenidors de Windows, Server 2022 permet autenticar comptes de servei administrats de grup (gMSA) en amfitrions fora del domini amb una identitat portable.

Windows Server 2022 activa TLS 1.3 per defecte a la capa de protocol. Les aplicacions també l’han de suportar. La protecció del nucli segur depèn del maquinari, el microprogramari, els controladors i la configuració compatibles. Consulteu les [novetats del Windows Server 2022](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022).

El [Microsoft Defender per a punt de connexió](https://learn.microsoft.com/en-us/defender-endpoint/onboard-server), abans Defender ATP, ofereix detecció i resposta en 2019 i 2022. Incorporeu els servidors elegibles al servei.

__________________________________________________________________________________

### Millores en gestió i automatització

La consola central [Windows Admin Center](https://learn.microsoft.com/en-us/windows-server/manage/windows-admin-center/plan/installation-options) també administra Server 2019. Aquesta plataforma facilita la gestió i la supervisió dels servidors, així com tasques habituals com crear i desplegar màquines virtuals. En Server 2022 també mostra l’estat del nucli segur i permet activar les funcions compatibles.

Automatitzeu les actualitzacions i les còpies de seguretat en ambdues versions per reduir la feina manual i fer les operacions coherents. Aquesta automatització estalvia temps i diners perquè redueix les intervencions manuals i ajuda a executar les tasques importants de manera coherent i eficient. Proveu les actualitzacions, les còpies i la restauració a la versió de destinació.

__________________________________________________________________________________

### Millores en rendiment i escalabilitat

Microsoft indica fins a 48 TB de memòria i 2.048 nuclis lògics amb maquinari compatible amb Server 2022. Són límits de l’amfitrió. Mesureu el cabal i la latència de la vostra càrrega abans de preveure una millora de rendiment.

Per a VM grans, Microsoft indica fins a 240 processadors virtuals per VM de segona generació a Hyper-V amb Server 2019 i fins a 1.024 a Server 2022. Tots dos permeten fins a 1.024 VM en execució per servidor. Consulteu els [límits d’Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/maximum-scale-limits) i del sistema convidat abans de dimensionar l’amfitrió.

__________________________________________________________________________________

## Comproveu la via d’actualització per rol i desplegament

Per a un servidor sense clúster, Microsoft indica actualitzacions directes in situ de 2019 a 2022 o 2025 amb un suport d’instal·lació. Comproveu el rol, l’edició, el tipus d’instal·lació i l’idioma a la [matriu d’actualització](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate).

En un clúster de commutació per error, l’actualització gradual del sistema operatiu avança una versió cada vegada, de 2019 a 2022 i després a 2025. Consulteu el procediment aplicable a la [matriu de rols i característiques](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features). Feu servir les actualitzacions graduals només en càrregues aptes com l’Hyper-V en clúster o el servidor de fitxers d’escalat horitzontal. Per als clústers de commutació per error de l’Azure Local, feu servir el Lifecycle Manager.

La matriu de rols indica que els servidors DNS, DHCP i web (IIS) admeten tant l’actualització in situ com la migració. Trieu la migració per traslladar el rol a un altre amfitrió.

Per a Active Directory Domain Services, Microsoft prefereix [afegir un controlador de domini i degradar l’anterior](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers). Per a una VM de l’Azure, seguiu el [procediment d’actualització de VM de l’Azure](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade) i comproveu el requisit de discos administrats.

## Conclusió

Server 2022 aporta opcions de seguretat, gestió i capacitat per a les càrregues que les necessiten. Comproveu el suport de les aplicacions i prepareu la recuperació.

Avalueu primer 2025 per a càrregues compatibles. Useu 2022 si la compatibilitat ho exigeix i poseu data de fi a cada excepció de 2019. Abans de programar el canvi, confirmeu la via, proveu una restauració i documenteu els criteris per tornar enrere.
