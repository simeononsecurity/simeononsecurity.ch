---
title: "Laboratori de privadesa Orbic RC400L amb Rayhunter, DagShell i RayScout"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Configura un laboratori de privadesa amb Orbic RC400L i prova els taulers locals de Rayhunter, DagShell i RayScout."
genre: ["Seguretat sense fil", "Privadesa", "Diagnòstic de xarxa"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "laboratori de privadesa"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "Il·lustració editorial d'un punt d'accés compacte al centre de tres panells de tauler diferenciats."
coverCaption: ""
---

Un Orbic RC400L reuneix tres funcions en un punt d'accés LTE de butxaca. **EFF Rayhunter** detecta senyalització mòbil inusual. **DagShell** mostra les interfícies, les rutes i l'estat de connexió del punt d'accés. **RayScout** afegeix observacions de Wi-Fi i de la cel·la que dona servei, i resumeix les alertes de Rayhunter. En un banc privat de proves de penetració, les tres vistes t'ajuden a documentar el teu equip i a entendre quina capa ha produït una troballa.

Comença amb una unitat preparada o amb accés autoritzat existent. Comprova un servei cada vegada i anota què funciona després de reiniciar. El responsable de RayScout documenta el funcionament conjunt amb Rayhunter i, opcionalment, DagShell. La configuració de tres eines descrita aquí s'ha contrastat amb la documentació i el codi font dels projectes. El rendiment i l'estabilitat en una sola unitat encara necessiten una prova de maquinari. [Documentació de RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## Tres eines i tres taulers locals

Connecta't a la xarxa Wi-Fi privada de l'Orbic i introdueix l'adreça completa, amb l'esquema i el port. Les adreces següents pressuposen la passarel·la predeterminada del punt d'accés i el port d'escolta predeterminat de cada servei.

| Eina | Tauler | Ús |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | Inicia o revisa una gravació mòbil, inspecciona heurístiques i baixa una captura. |
| DagShell | `https://192.168.1.1:8443/` | Comprova el temps d'activitat, les interfícies del punt d'accés, les rutes i les connexions actives. |
| RayScout | `http://192.168.1.1:8090` | Consulta observacions de Wi-Fi i de la cel·la, l'estat de Rayhunter i exporta una sessió local. |

Rayhunter i RayScout serveixen els taulers per HTTP. DagShell utilitza HTTPS amb un certificat local. Un avís del navegador indica que aquest no ha establert confiança en el certificat. Comprova el certificat o l'autoritat de certificació signant a les notes de desplegament abans de confiar en el tauler. Mantén les interfícies d'administració en un enllaç privat de gestió. [Documentació d'EFF de la interfície web](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Accés al tauler de DagShell](https://github.com/dagnazty/DagShell#accessing) · [Accés al tauler de RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Inicia un servei cada vegada

1. **Comença amb Rayhunter.** Comprova que l'etiqueta del maquinari indiqui RC400L. Insereix una SIM compatible per a la monitorització mòbil. EFF diu que Rayhunter no necessita un pla de servei de pagament. L'ús habitual del punt d'accés per a Internet té requisits separats de l'operador. Obre Rayhunter i comprova si hi ha una gravació amb una marca de temps plausible. Desa una captura de referència petita. [Preguntes freqüents d'EFF sobre Rayhunter](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [Assistència de Verizon per a Orbic](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **Verifica DagShell en una unitat preparada o ja administrada.** Obre el tauler HTTPS, comprova el temps d'activitat i compara les vistes d'IP i encaminament amb la configuració coneguda del banc. Consulta les notes de desplegament sobre la compilació instal·lada i el certificat. Limita l'exercici al diagnòstic de només lectura. [Documentació del projecte DagShell](https://dagnazty.github.io/DagShell/) · [Guia de DagShell i Rayhunter](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#capacitats-complementàries)
3. **Afegeix RayScout amb l'accés d'administració USB autoritzat que ja tens.** Utilitza la [guia d'instal·lació de RayScout](/articles/install-rayscout-orbic-rc400l/) per al concentrador ARMv7 i un tauler només per USB. Aquesta configuració s'obre a `http://127.0.0.1:8090` a l'ordinador connectat. Un servei RayScout estàndard vinculat a Wi-Fi utilitza l'adreça de la taula. Llegeix [la visió general de RayScout](/articles/rayscout-orbic-rc400l-rf-monitoring/) abans d'afegir un sensor Bluetooth o una font GPS.
4. **Reinicia i repeteix les comprovacions.** Comprova la pàgina d'administració original, la gravació de Rayhunter i l'estat de DagShell. Reinicia RayScout manualment si has seguit la guia només per USB. Un tauler accessible demostra que el servei web respon. Una marca de temps més recent, l'estat de xarxa actualitzat i observacions noves comproven les tres vies de dades.

**Deixa clar l'abast de la instal·lació.** Els procediments documentats dels projectes utilitzen vies d'accés privilegiat a Orbic. Una unitat preconfigurada amb Rayhunter i DagShell ofereix una referència per als dos primers taulers. El procediment USB de RayScout parteix d'un accés administratiu USB ja disponible. Si la unitat no té aquest accés, comença amb la demostració simulada.

## Comprova els serveis amb poca càrrega

Utilitza el teu punt d'accés i una disposició de xarxa coneguda. A RayScout, busca una observació recent d'aquest punt. A DagShell, comprova la ruta i l'estat del punt d'accés. A Rayhunter, anota l'hora de la gravació activa i les alertes heurístiques identificades. Compara els resultats amb la configuració coneguda sense canviar paràmetres durant la prova.

**Ports diferents no aïllen les ràdios.** RayScout consulta les interfícies AT del mòdem i llegeix Rayhunter per la seva interfície HTTP local. Algunes interfícies del mòdem se superposen amb les de DagShell. Si els resultats s'aturen o es tornen inconsistents, atura les consultes addicionals al mòdem i torna a comprovar Rayhunter tot sol. Compara després de cada canvi i anota versions i símptomes. [Col·lector mòbil de RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [Configuració del dispositiu DagShell](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

Si fallen els tres taulers, torna a obrir la pàgina d'administració original d'Orbic a `http://192.168.1.1` i comprova el Wi-Fi i la passarel·la. Si només en falla un, verifica l'esquema i el port, i després comprova si el servei funciona. [Instruccions d'administració estàndard de Verizon](https://www.verizon.com/support/knowledge-base-232789/)

Utilitza les [preguntes freqüents de compatibilitat de dispositius Rayhunter](/articles/how-to-flash-rayhunter-devices-complete-guide/#preguntes-sobre-dispositius-i-compatibilitat) per identificar un punt d'accés, la [guia de resolució de problemes de Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) per als errors de gravació i la [guia d'anàlisi de seguretat de Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) per interpretar les troballes. Una alerta és una pista per investigar. Una sessió sense avisos no descarta vigilància. [Troballes d'EFF dels primers desplegaments](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## Demana una configuració base preparada si cal

STS Collective ofereix tres opcions útils per demanar un Orbic. Tria RayScout quan hi hagi una opció DagShell i confirma el firmware, l'etiqueta del maquinari i els accessoris inclosos abans de fer la comanda. Utilitza **SIMEONONSECURITY** per obtenir fins a un 20 % de descompte en articles elegibles.

- [Orbic RC400L preparat amb Rayhunter i DagShell](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [Orbic amb selecció d'estat i firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [Orbic RC400L de caixa oberta amb opcions de firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

Construeix una configuració de referència al voltant de la primera pregunta que vulguis respondre. Utilitza Rayhunter per a la senyalització mòbil, DagShell per a la configuració del punt d'accés i RayScout per observar xarxes sense fil properes. Desa les gravacions i les dades d'ubicació en local fins que n'hagis revisat el contingut.
