---
title: "RayScout a l’Orbic RC400L: monitoratge de Wi-Fi i xarxes mòbils"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Descobreix com RayScout combina observacions de Wi-Fi i xarxes mòbils de l’Orbic RC400L amb alertes d’EFF Rayhunter."
genre: ["Seguretat sense fil", "Privadesa", "Diagnòstic de xarxa"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "monitoratge de Wi-Fi", "seguretat mòbil"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "Il·lustració editorial d’un punt d’accés compacte al costat de patrons separats de senyal Wi-Fi i mòbil."
coverCaption: ""
---
RayScout converteix l’Orbic RC400L en un tauler local per observar Wi-Fi i xarxes mòbils. El projecte independent en Go d’AnubisDarkwatch funciona al costat d’EFF Rayhunter i importa alertes seleccionades de Rayhunter. El benefici principal és el context. Veus l’entorn sense fil proper i les troballes de Rayhunter en un sol lloc, i després obres Rayhunter per revisar el registre mòbil original. [Projecte RayScout](https://github.com/anubisdarkwatch/RayScout)

Si investigues només la vigilància mòbil, comença amb Rayhunter. Afegeix RayScout quan les observacions de Wi-Fi, les exportacions amb ubicació o els sensors Bluetooth opcionals ajudin a respondre una pregunta concreta. Aquest resum tracta la versió 1.0.1 de RayScout, publicada el 2 de desembre de 2026. Les funcions descrites provenen del codi font etiquetat i de la documentació del projecte. [RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Què observa RayScout

| Entrada | RC400L de sèrie | Què pots esperar |
| --- | --- | --- |
| Wi-Fi | Sí | Observacions de punts d’accés de 2,4 i 5 GHz, amb indicis del fabricant basats en els prefixos de les adreces MAC. |
| Xarxa mòbil | Sí | Informació de cel·la del mòdem i un resum separat de les alertes de Rayhunter. |
| Bluetooth Low Energy | Afegeix un sensor | El dispositiu complementari XIAO ESP32-S3 documentat envia observacions Bluetooth al concentrador. |
| GPS | Afegeix una font d’ubicació | Un telèfon o dispositiu compatible aporta la posició per al registre geogràfic. |
| LoRa | Afegeix maquinari compatible | El relé Wio-SX1262 opcional envia alertes per ràdio. |

RayScout fa servir les eines d’escaneig Wi-Fi del punt d’accés i consulta el mòdem periòdicament per obtenir informació de cel·la. L’escaneig Wi-Fi pot enviar trànsit normal de sondatge. El relé LoRa transmet quan l’utilitzes per a les alertes. L’RC400L és un punt d’accés LTE. La capacitat de RayScout per interpretar camps mòbils més recents no afegeix una ràdio 5G a l’Orbic. [Documentació de RayScout per a aquesta versió](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Manual de l’Orbic Speed 4G](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## Per què convé mantenir Rayhunter instal·lat

**Rayhunter analitza la senyalització mòbil pròpia del punt d’accés** per buscar patrons associats amb simuladors de cel·les mòbils. **RayScout resumeix troballes seleccionades de Rayhunter** i les posa al costat de les observacions pròpies. Obre el registre original a Rayhunter quan necessitis el nom de l’heurística, l’hora o la captura. Un canvi de cel·la a RayScout i una alerta de Rayhunter són proves diferents. Cap de les dues identifica qui opera un transmissor proper. [Introducció d’EFF a Rayhunter](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [Troballes d’EFF en les primeres implementacions](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

Suposa que el teu punt d’accés apareix amb una segona adreça de ràdio després d’afegir un node mesh. RayScout et permet comparar observacions. Consulta l’inventari de ràdios del router abans de considerar inesperada la nova entrada. Si Rayhunter marca un esdeveniment mòbil al mateix moment, examina’l i registra’l per separat. La coincidència horària no és una base suficient per relacionar els dos fets.

## Consultar el tauler i gestionar les exportacions

A la xarxa Wi-Fi privada de l’Orbic, obre **`http://192.168.1.1:8090`** per a RayScout i **`http://192.168.1.1:8080`** per a Rayhunter. Tots dos fan servir HTTP. Considera el Wi-Fi del punt d’accés com el límit d’accés i no exposis les interfícies en xarxes compartides o públiques. El servidor de RayScout també ofereix configuració i accions d’exportació. [Documentació del tauler de RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Guia de la interfície web de Rayhunter](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScout ofereix exportacions **WiGLE CSV, GeoJSON i KML**, amb pujades opcionals a serveis de tercers. Comença amb una exportació local. Revisa les coordenades i els identificadors de ràdio abans de compartir-los. Un registre recollit a prop del teu equipament encara pot incloure xarxes properes o relacionar les observacions amb casa teva o amb una ruta de viatge. [Documentació de RayScout per a aquesta versió](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

Per treballar **només en local**, deixa buides les credencials de pujada i bloqueja l’accés a Internet abans d’obrir **Live Map & Radar (mapa en directe i radar)**. La pestanya obre Street Map (mapa de carrers) per defecte i demana mosaics cartogràfics externs quan hi ha una ubicació. La vista de radar RSSI funciona sense connexió. [Codi font del mapa i del radar de RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## Tria el pas següent

Comença amb la [guia de configuració de RayScout](/articles/install-rayscout-orbic-rc400l/) per executar un tauler simulat o afegir el concentrador a un RC400L que ja administris. Consulta el [laboratori de privadesa Orbic amb tres taulers](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) per conèixer la funció de DagShell i l’ordre per verificar cada servei. La [comparació de dispositius Rayhunter](/articles/rayhunter-device-comparison-2026-complete-review/) tracta les opcions de maquinari. La [guia d’anàlisi de seguretat de Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) explica com revisar els registres.

**Informació de la botiga.** Per comprar un Orbic preparat, consulta l’[anunci de STS Collective amb firmware seleccionable](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Busca RayScout en anuncis amb l’opció DagShell i confirma el firmware abans de fer la comanda. Fes servir **SIMEONONSECURITY** per obtenir fins a un 20 % de descompte en articles elegibles.
