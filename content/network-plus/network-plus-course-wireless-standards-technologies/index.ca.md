---
title: "CompTIA Network+ N10-009: estàndards Wi-Fi i planificació de canals"
date: 2023-07-11
toc: true
draft: false
description: "Compara els estàndards Wi-Fi, les velocitats PHY, les bandes, els canals i la itinerància en una pràctica de planificació de radiofreqüència per a N10-009."
lastmod: 2027-01-01
genre: ["CompTIA Network+", "N10-009", "Xarxes informàtiques", "Curs de certificació"]
tags: ["CompTIA Network+", "N10-009", "Estàndards Wi-Fi", "Pràctiques de xarxa", "Diagnòstic de xarxes", "Preparació d’exàmens"]
cover: "/img/cover/A_cartoon_illustration_showcasing_different_wi.webp"
coverAlt: "Il·lustració d’aparells de xarxa sense fils i els seus senyals."
coverCaption: "Estàndards, canals i cobertura de les xarxes Wi-Fi"
---

[Torna al curs de Network+](/network-plus-start)

Si has de triar un canal per a una oficina o investigar per què un portàtil perd la connexió, compara els estàndards, les bandes i les mesures de la xarxa. Aquestes decisions formen part de la **certificació CompTIA Network+**. El tema inclou els **estàndards 802.11**, l’abast, l’agrupació de canals, les antenes, el xifratge i els noms de xarxa.

______

## Compara els estàndards 802.11

La família 802.11 estableix les especificacions de les xarxes locals sense fil (WLAN), conegudes com a Wi-Fi. La taula relaciona cada variant amb les bandes habituals i la velocitat física màxima.

| Estàndard | Any | Banda de freqüència | Velocitat física màxima (PHY) |
|---|---|---|---|
| 802.11a | 1999 | 5 GHz | 54 Mbit/s |
| 802.11b | 1999 | 2,4 GHz | 11 Mbit/s |
| 802.11g | 2003 | 2,4 GHz | 54 Mbit/s |
| 802.11n | 2009 | 2,4 GHz / 5 GHz | Fins a 600 Mbit/s |
| 802.11ac | 2013 | 5 GHz | Fins a 6,93 Gbit/s |
| 802.11ax (Wi-Fi 6) | 2019 (certificació) | 2,4 GHz / 5 GHz | Fins a 9,6 Gbit/s |
| 802.11ax (Wi-Fi 6E) | 2021 (certificació) | 6 GHz (extensió) | Fins a 9,6 Gbit/s |

IEEE va publicar [802.11ac el 2013](https://ieeexplore.ieee.org/document/7797535/) i [802.11ax el 2021](https://standards.ieee.org/ieee/802.11ax/7180/). Les dues darreres dates de la taula corresponen a l’inici de les certificacions [Wi-Fi 6](https://www.wi-fi.org/news-events/newsroom/wi-fi-certified-6-delivers-new-wi-fi-era) i [Wi-Fi 6E](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-delivers-wi-fi-6e-certification-program). Wi-Fi 6E estén 802.11ax a 6 GHz. Abans d’activar la banda, comprova la normativa local i si l’equip és compatible. Les xifres són límits de la capa física. En un canal de 80 MHz, un client 802.11ac amb un flux espacial arriba a uns 433 Mbit/s en condicions ideals, fins i tot si el punt d’accés admet vuit fluxos. El màxim teòric de 6,93 Gbit/s requereix 160 MHz i vuit fluxos. Compara la velocitat negociada amb el cabal d’aplicació mesurat i anota l’amplada, els fluxos, les interferències i la càrrega. [Taula de velocitats 802.11ac](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Research_IEEE802.11ac_The_Next_Evolution_of_Wi_Fi.v2.20120511.pdf)

______

## Freqüències, abast i agrupació de canals

La tria de banda afecta l’abast, les interferències i l’amplada disponible. Comprova les condicions del lloc per a cada banda.

### Freqüències i abast

- **2,4 GHz**: Sol arribar més lluny i rep interferències de dispositius com forns de microones i telèfons sense fil.

- **5 GHz**: Sovint ofereix més amplada de canal i menys interferències que 2,4 GHz. El senyal sol atenuar-se més amb la distància i els obstacles.

- **6 GHz**: Wi-Fi 6E afegeix espectre i canals allà on es permet. El punt d’accés i els clients han d’admetre la banda. A igual potència i en condicions comparables, el senyal de 6 GHz sol travessar pitjor les parets que 2,4 GHz. Tria l’emplaçament a partir d’un estudi de cobertura.

### Canals

La normativa del territori determina els canals i les condicions d’ús.

**Normativa.** Als Estats Units, la Federal Communications Commission (FCC) regula els dispositius sense fil a la part 15 de les seves normes.

**Agrupació de canals.** Combinar canals dona més amplada i permet velocitats més altes. Comprova l’ocupació i la reutilització abans d’eixamplar un canal.

______

## Antenes, modes de seguretat i configuració de l’SSID

L’antena afecta la cobertura. Les opcions de xifratge i autenticació determinen com es connecta cada grup de dispositius.

### Tipus d’antena

Els punts d’accés utilitzen patrons de radiació diferents segons la zona que han de cobrir.

- **Omnidireccional**: Distribueix el senyal en moltes direccions. Sol ser adequada per donar servei a l’espai al voltant del punt d’accés.

- **Direccional**: Concentra el senyal en una direcció. És útil si cal arribar més lluny en aquella direcció.

### Modes de xifratge

Tria conjuntament l’autenticació i el xifratge. Prioritza WPA3 si l’equip és compatible. Per als clients que necessiten WPA2, fes servir CCMP basat en AES. WPA i TKIP són opcions obsoletes.

| Mode | Autenticació habitual | Ús |
|---|---|---|
| WPA2-Personal | Frase de pas compartida (PSK) | Xarxa petita amb clients compatibles |
| WPA3-Personal | Autenticació simultània d’iguals (SAE) | Xarxa personal amb clients WPA3 |
| WPA2-Enterprise | 802.1X i EAP amb un servidor d’autenticació | Usuaris gestionats amb credencials individuals |
| WPA3-Enterprise | 802.1X i EAP amb proteccions WPA3 | Usuaris i infraestructura compatibles |

Mantén aquests controls encara que amaguis l’SSID o apliquis un filtre MAC. Els [objectius de CompTIA N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4) inclouen 6 GHz, WPA2, WPA3 i l’autenticació personal i empresarial.
- [Objectius vigents de N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Configuracions d’SSID

L’identificador del conjunt de serveis (SSID) és el nom que els dispositius veuen a la llista de xarxes. Les configuracions habituals inclouen:

- **Conjunt de serveis bàsic (BSS)**: En una xarxa d’infraestructura, agrupa un punt d’accés (AP) i els clients associats.

- **Conjunt de serveis ampliat (ESS)**: Diversos punts d’accés connectats formen una xarxa lògica.

- **Conjunt de serveis bàsic independent (ad hoc)**: Els dispositius s’enllacen directament sense punt d’accés.

- **Itinerància**: El client passa d’un punt d’accés a un altre dins l’ESS. Comprova la continuïtat durant el canvi.

______

Per preparar la **certificació CompTIA Network+**, practica la tria de banda, amplada, antena i autenticació segons els dispositius i el lloc.

Revisa la normativa i la compatibilitat de l’equip quan es modifiqui la configuració. L’estudi de cobertura permet comprovar el resultat.

Quan comparis plans de canals, estudia la mateixa zona de la planta i la mateixa franja de màxima càrrega. Inclou els punts d’accés veïns a l’estudi i tingues en compte el temps d’ús del medi compartit. [Guia de Cisco Meraki per a Wi-Fi d’alta densitat](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

## Referències

- [Comissió Federal de Comunicacions dels Estats Units (FCC)](https://www.fcc.gov/)
- [Certificacions de Wi-Fi Alliance](https://www.wi-fi.org/)

## Identifica la xarxa sense fil i el punt d’accés (objectiu 2.3)

Un ESS pot compartir el mateix SSID en diversos punts d’accés. El BSSID distingeix cada interfície de ràdio. Una xarxa veïna també pot fer servir el mateix SSID. Confirma la identitat del punt d’accés amb el BSSID, el canal i l’inventari del controlador.

### Planifica un segon punt d’accés i comprova la itinerància (objectius 2.3 i 5.4)

Dibuixa un segon AP per al personal. Mantén separat el punt d’accés IoT del laboratori comú. En una xarxa d’**infraestructura**, els clients s’associen amb un punt d’accés. En una xarxa **ad hoc**, els dispositius es connecten directament. Una xarxa de **malla** enllaça nodes per al trànsit de transport intern. Un pont **punt a punt** uneix dos llocs fixos, sovint amb antenes direccionals.

Un **AP autònom** manté la seva configuració. Un **AP lleuger** rep la política d’un controlador. Usa el mateix nom de xarxa del personal, anomenat també identificador del conjunt de serveis ampliat (ESSID), i polítiques de seguretat compatibles en els dos AP. Anota un BSSID diferent per a cada ràdio.

- **Pla de canals.** Als Estats Units, amb canals de 20 MHz a 2,4 GHz, tria entre 1, 6 i 11 després de consultar l’ocupació. En un estudi fictici amb ús alt al canal 1, moderat al 6 i nul a l’11, prova 20 MHz al canal 11 en un AP i repeteix les mesures. Els canals més amples ocupen més espectre. Mesura l’ús de cada canal a més de la potència rebuda.
- **Comprovació normativa.** IEEE 802.11h inclou la selecció dinàmica de freqüència (DFS) i el control de potència. Als canals de 5 GHz afectats, detectar radar obliga a canviar de canal. Compara els canvis amb els moments de desconnexió.
- **Orientació de banda.** Un AP incentiva els dispositius compatibles a utilitzar una altra banda, com ara 5 GHz. El client decideix on s’associa. Comprova la compatibilitat de 6 GHz al client i a l’AP abans de comptar amb aquella capacitat.

**Cas d’itinerància.** Un portàtil passa d’un despatx a un altre. El senyal continua fort, el BSSID canvia i l’autenticació falla. Compara el perfil de seguretat del segon AP amb els registres d’autenticació. Si el client s’autentica però ja no arriba a la passarel·la, compara les VLAN assignades. Resta el soroll en dBm de la potència rebuda en dBm per obtenir la relació senyal-soroll (SNR) en dB. Al magatzem, el resultat és `−74 − (−89) = 15 dB`.

## Passos següents

Continua amb [Tecnologies cel·lulars i comunicació sense fil (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) o torna al [curs de Network+](/network-plus-start/).

## Laboratori progressiu, etapa 09: estàndards sense fils

Amplia la [topologia compartida del curs](/network-plus-start/#laboratori-progressiu-n10-009) en una còpia aïllada del simulador. Desa l’estat inicial amb el nom `09-before`.

**Objectiu i tasques:** Situa AP1 i un segon AP proposat en un plànol. Anota l’SSID, el BSSID, la banda, el canal, l’amplada, la seguretat, l’antena i el tipus de client. Analitza sis valors d’RSSI, soroll i SNR. Explica 802.11h, l’orientació de banda, la itinerància i la diferència entre AP autònoms i lleugers. Distingeix la velocitat de la capa física del rendiment mesurat.

### Evidència esperada

Desa sortides de comandes, dades de paquets, comptadors, diagrames o registres que demostrin cada resultat. Compara les observacions amb la topologia i el pla d’adreces. Explica cada discrepància abans de modificar l’estat.

### Introducció d’una fallada i recuperació

Posa els dos AP al mateix canal ample. Anota el risc de contenció, revisa el pla i desa la distribució corregida.

### Lliurament i criteri de superació

Lliura **`09-wireless-channel-plan.md`** amb la finalitat, els nodes afectats, el risc, la reversió, les proves d’abans, durant la fallada i després de recuperar el servei, i la confirmació de neteja.

**Superat:** El pla relaciona amplada, solapament, senyal, soroll, antenes, itinerància i seguretat amb les mesures.

[Etapa anterior](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) | [Etapa següent](/network-plus/network-plus-course-wireless-security-iot-access/)

### Procediment reproduïble i exemple emplenat

Packet Tracer mostra l’associació a la xarxa. Per al càlcul de radiofreqüència, utilitza les mostres subministrades del plànol: `Lobby -55/-92/37 dB, Office -62/-91/29 dB, Conference -67/-90/23 dB, Storage -74/-89/15 dB, Hall -59/-92/33 dB, Exterior -78/-88/10 dB`. Cada tríada correspon a RSSI, soroll i SNR. Tria amplades i canals a partir de les dades necessàries i identifica les mostres com a subministrades.

**Quin canal convé?** Les sis mostres descriuen la recepció. Fes un estudi d’espectre i consulta l’inventari dels AP per conèixer l’ocupació i els canals de les ràdios veïnes. En un altre exemple fictici, quatre AP propers comparteixen quatre canals adjacents permesos de 20 MHz dins un bloc de 80 MHz. Si cada AP rep el bloc sencer, els quatre reutilitzen el mateix canal. Comença amb un canal de 20 MHz per AP i compara el rendiment, les retransmissions i el temps d’ús del canal durant l’hora de màxima càrrega. [Guia de Cisco Meraki per a Wi-Fi d’alta densitat](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

### Referències principals

- [Objectius de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Norma IEEE 802.11](https://standards.ieee.org/ieee/802.11/10548/)
