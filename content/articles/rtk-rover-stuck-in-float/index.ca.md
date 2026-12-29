---
title: "Per què el receptor mòbil RTK es queda en mode flotant"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Diagnostica el mode flotant amb l’antiguitat de les correccions, els missatges RTCM i l’estat de l’UM980."
genre: ["Navegació per satèl·lit"]
tags: ["RTK", "GNSS", "UM980", "RTCM", "NTRIP", "Diagnòstic de GNSS"]
cover: "/img/cover/rtk-rover-stuck-in-float.webp"
coverAlt: "Il·lustració d’un receptor mòbil GNSS, una estació de referència i el flux de correccions entre tots dos."
coverCaption: ""
---

Ahir, un equip de topografia va obtenir **RTK fix** amb el seu UM980 en un punt de control conegut. Avui, al mateix punt i amb el mateix servei, el receptor es queda en **mode flotant**. El client indica que està connectat. Cal revisar l’enllaç de correccions o moure l’antena?

**Comença pel receptor i alinea tres registres.** Compara missatges entrants, antiguitat de les correccions que el receptor indica que fa servir i estat de la solució. Si les trames s’aturen abans de la pèrdua del fix, revisa el transport. Si arriben observacions compatibles i el receptor fa servir dades recents, revisa el seguiment i si la referència és adequada per al lloc. L’equip és fictici. La simulació mostra com llegir les dades abans de canviar el muntatge.

## Per què el mateix punt ja no dona una solució fixa

**El mode flotant descriu l’estimació de les ambigüitats de fase.** El receptor mesura la fase d’una ona, però inicialment desconeix el nombre enter de longituds d’ona entre el satèl·lit i l’antena. La solució flotant estima nombres reals. La fixa resol enters. Hi influeixen el seguiment continu, les mesures compartides i la geometria dels satèl·lits disponibles. El lloc és el mateix, però la geometria i la recepció varien. [Fonaments de l’RTK de l’ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Connexió, ús de correccions i resolució d’ambigüitats són comprovacions diferents.** La sessió es pot mantenir oberta encara que el pont deixi d’escriure al receptor. Una trama íntegra pot contenir dades antigues. El receptor pot fer servir dades recents i necessitar més mesures de fase contínues. El recompte de satèl·lits no indica quins satèl·lits i freqüències comparteixen els dos extrems. Compara els tres registres.

## Segueix una observació de la base al receptor

**RTCM és el format de les dades. NTRIP és una manera de transportar-les.** La base o la xarxa entrega el flux a un servidor de distribució. El client tria el flux pel punt de muntatge i reenvia bytes a l’entrada de correccions. La ràdio també pot portar RTCM directament sense servidor ni punt de muntatge. Mira primer què arriba al receptor. [Visió general de NTRIP del BKG](https://igs.bkg.bund.de/ntrip/about)

Comprova si el punt ofereix una **estació de referència virtual (VRS)**. Necessita la posició del receptor, normalment en missatges NMEA GGA actualitzats que envia el client. Verifica que arribin al servei quan els exigeixi. El GGA de sortida ajuda a seleccionar o generar la referència. El registre local de GGA també indica la qualitat. Per ràdio directa, revisa la sortida de la base i l’enllaç local. [Instruccions de connexió i GGA d’Unicore](https://en.unicore.com/faq/)

**Observa l’entrada abans de tocar el muntatge.** Captura passivament al receptor o registra exactament els bytes reenviats i indica que la captura és al pont. Comprova a part port, configuració sèrie i cablejat. Un registre al servidor no demostra l’entrega. Al pont tampoc no demostra l’acceptació del receptor.

Fes servir un **descodificador RTCM 3 que comprovi la suma de cada trama**. Registra hora i tipus de les trames vàlides. Afegeix l’identificador d’estació i l’època d’observació quan hi siguin.

| Què arriba | Què cal revisar |
| --- | --- |
| **Coordenades de referència** | `1005` conté les coordenades de l’antena. `1006` hi afegeix l’altura. Espera l’interval previst dels missatges menys freqüents. |
| **Observacions de fase** | Els missatges multisenyal (MSM) agrupen observacions per constel·lació. `1074` és GPS MSM4 i `1094` Galileo MSM4. Confirma la recepció regular d’observacions compatibles per a senyals comuns. |
| **Trames vàlides amb èpoques repetides** | L’hora de l’ordinador mostra l’arribada. Les èpoques internes mostren si les observacions avancen o si el pont entrega dades endarrerides. |

**Parteix del conjunt de missatges configurat.** Consulta la llista del proveïdor i comprova formats i senyals compatibles. Compara identificadors entre trames de coordenades i d’observació d’una mateixa referència. Després de reconnectar, anota canvis d’estació o coordenades i contrasta’ls amb el comportament del servei o la VRS. Consulta l’apèndix 2 del [manual d’ordres N4 d’Unicore, revisió 1.14](https://en.unicore.com/uploads/file/Unicore%20Reference%20Commands%20Manual%20For%20N4%20High%20Precision%20Products_V2_EN_R1.14.pdf), i la [descripció de la interfície RTCM d’u-blox](https://content.u-blox.com/sites/default/files/documents/u-blox-F9-HPS-1.30_InterfaceDescription_UBX-22010984.pdf), que distingeix una trama validada d’una trama utilitzada.

## Compara la sortida del receptor amb el registre d’entrada

**Fes servir un sol rellotge.** Marca quan l’ordinador veu les trames i les sortides. Usa un sol col·lector o sincronitza els registres. Separa època, arribada i antiguitat diferencial. Compara èpoques dins la mateixa família per comprovar la cadència. Per estimar un retard absolut, tingues en compte els rellotges i les escales de temps.

Anota **microprogramari, flux, paràmetres dels ports i muntatge de l’antena**. Fes servir els registres existents o sol·licita els que falten des del terminal. Anota la configuració anterior per recuperar-la.

**Identifica el recorregut sèrie.** UPrecise mostra missatges a la finestra del flux i rep correccions amb l’eina RTCM. Si els programes no comparteixen port, assigna-hi un sol programa o fes servir un port de registre separat. Conserva la configuració desada. [Instruccions d’Unicore per a UPrecise](https://en.unicore.com/faq/)

1. **Qualitat de la solució.** `GPGGA 1` sol·licita GGA a 1 Hz al port actual. L’ordre comença amb GP i l’exemple amb `$GNGGA`. Identifica el tipus GGA independentment del prefix. Separa per comes i conserva els camps buits. `qual` és el sisè valor després de la capçalera i l’element 7 si la comptes. `4` indica fix, `5` flotant i `1` posicionament autònom.
2. **Antiguitat indicada.** `BESTNAVA 1` sol·licita el registre ASCII `BESTNAV` a 1 Hz. Després del delimitador (`;`), `diff_age` de posició és el dotzè valor, just després de l’identificador d’estació. El manual l’anomena element 13 perquè compta la capçalera. Usa el primer camp, diferent del de velocitat. El zero de posició significa que no es fa servir cap correcció diferencial. Consulta les seccions 7.2.3 i 7.5.22.

**Compara els tres registres mostra a mostra.** Anota si ha arribat una observació vàlida des de la mostra anterior i conserva les hores de les trames. Si arriba després d’una mostra, compara-la amb la següent. Així situes correctament les interrupcions breus.

## Assaja una interrupció amb l’antena immòbil

Per obtenir una referència de comparació, posa l’antena a cel obert i mantén-la immòbil. Comença amb una font que doni una solució fixa estable. Si avui el flux es queda en **flotant**, fes la prova amb una font verificada. Tria un moment en què la feina no depengui del receptor.

1. **Registra la referència.** Desa un interval estable amb qualitat GGA `4`, observacions recurrents i antiguitat habitual. Espera l’interval previst per als missatges de referència.
2. **Interromp només les correccions al receptor.** Pausa el client o el pont i marca l’última observació vàlida. Mantén engegats el receptor i el registre, amb antena i base immòbils. Defineix una durada màxima segura i reprèn al límit. Si la qualitat es manté a `4`, anota-ho.
3. **Restableix el mateix flux en directe.** Descarta les trames antigues en cua. Marca la primera observació recent i el primer retorn sostingut a `4`, si es produeix. Repeteix amb el mateix muntatge. Pot tornar directament a fix, passar per flotant, continuar flotant o no canviar.

**Simulació per programari.** S’introdueixen esdeveniments sintètics amb tipus RTCM. No s’hi introdueixen trames d’un enllaç físic, dades de l’UM980 ni captures de camp. El model registra `1005` i `1074` als segons 0 i 9, només `1074` als altres segons actius i res del 4 al 8. Cada observació arriba 0.4 segons després de la seva època.

El model passa a **flotant** amb 3 segons d’antiguitat i a **posicionament autònom** amb 5. Tres observacions consecutives després de reprendre el flux restitueixen el **fix**. Els paràmetres només són del simulador. A l’UM980 influeixen microprogramari, configuració i condicions. La secció 4.44 documenta l’antiguitat màxima configurable de les dades RTK. Comprova l’aplicabilitat de la versió, registra el paràmetre si està disponible i mantén-lo durant la prova.

| Temps (s) | Esdeveniments per tipus RTCM | Antiguitat (s) | Qualitat GGA |
| --- | --- | --- | --- |
| 3 | `1074` | 0.4 | `4` |
| 6 | Cap | 3.4 | `5` |
| 8 | Cap | 0 | `1` |
| 9 | `1005`, `1074` | 0.4 | `5` |
| 11 | `1074` | 0.4 | `4` |

Al segon 6, sense trames i amb més antiguitat, hi ha **manca de correccions noves**. Al segon 8, zero indica que el model no en fa servir. Al segon 9, l’antiguitat baixa mentre la solució continua flotant. GGA per si sola no mostra la diferència entre interrupció i represa.

## Tria què canviar i verifica el resultat

**En el cas fictici, el client continua connectat.** L’entrada del pont rep èpoques que avancen i trames vàlides. A l’entrada de l’UM980 no arriben observacions noves, l’antiguitat augmenta i la solució continua flotant. L’equip veu que el pont ha reconnectat amb un altre port sèrie. Tria el port previst. Al receptor, les èpoques tornen a avançar, l’antiguitat indicada torna a l’interval comprovat i la qualitat GGA es manté a `4`. L’antena no es mou.

- **No arriben trames vàlides noves.** Compara entrada i sortida del pont amb l’entrada del receptor. Si les observacions arriben al pont, revisa port, velocitat i connexions. Si no hi arriben, revisa client, servidor, punt de muntatge o ràdio. Amb VRS, comprova el GGA actualitzat si cal.
- **Arriben trames però l’antiguitat és alta o zero sense fix.** Comprova l’evolució de les èpoques, l’estació, les coordenades, els tipus admesos i els senyals comuns. Prova un punt conegut per al lloc amb la mateixa antena i configuració. Canvia un sol factor cada vegada.
- **El receptor utilitza correccions recents i continua flotant.** Compara satèl·lits i senyals comuns. Prova a cel obert lluny de superfícies reflectores. Revisa muntatge, cable i bandes de l’antena. Considera cobertura i distància a la base real. L’atmosfera és menys semblant com més lluny són els extrems. Els reflexos alteren la fase fins i tot a prop de la base. [Errors d’RTK segons l’ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Acaba al punt conegut.** Després d’aïllar un canvi, torna al punt i torna a recollir els tres registres. Compara la posició en el sistema de referència del projecte i comprova altura d’antena i tolerància. Per a feina important, repeteix després d’una inicialització independent en un moment adequat. L’estat fix indica una solució entera. El punt verifica si la posició és adequada. Al projecte fictici, els límits són 3 cm horitzontals i 5 cm verticals. Després d’una nova inicialització, la qualitat GGA es manté de nou a `4` i la comparació al punt compleix tots dos límits. Registra el port correcte, la represa de les observacions recents i la comparació al punt. [Guia de camp de NOAA NGS per a GNSS amb una sola base](https://www.ngs.noaa.gov/PUBS_LIB/NGSRealTimeUserGuidelines.v2.1.pdf)

Si l’origen de la interrupció és a la teva pròpia estació, consulta la [guia de la base ESP32 i UM980 (en anglès)](https://simeononsecurity.com/guides/budget-diy-gps-gnss-base-station-setup-esp32-um980/) per comprovar la sortida de correccions i l’enllaç al servidor.
