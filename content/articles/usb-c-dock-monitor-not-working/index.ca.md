---
title: "La base USB-C carrega el portàtil, però el monitor continua negre"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Comprova la càrrega, les dades USB i el vídeo per separat si la base USB-C carrega el portàtil i el monitor continua negre."
genre: ["Maquinari informàtic"]
tags: ["USB-C", "Bases de connexió", "Monitors externs", "DisplayPort Alt Mode"]
cover: "/img/cover/usb-c-dock-monitor-not-working.webp"
coverAlt: "Il·lustració d’un portàtil connectat a una base USB-C i a un monitor extern negre"
coverCaption: ""
---

La Maya connecta el portàtil amb Windows a una base USB-C alimentada amb un cable de recanvi. La icona de bateria indica càrrega. El teclat funciona. El monitor HDMI mostra **Sense senyal**. El cable encaixa i fa dues funcions. S’ha espatllat la base? Comença pel cable original. Si la imatge torna amb l’original, desapareix amb el recanvi i torna en reconnectar l’original, la fallada segueix el recanvi en aquest muntatge.

L’escriptori de la Maya és un exemple fictici. La taula mostra els resultats d’un model de programari sense connexió. Segueix la mateixa seqüència per distingir una fallada del cable d’un problema del monitor, el port o el mode de pantalla.

## Comprova el recorregut del senyal abans de canviar el cable

La Maya deixa un sol monitor. Identifica el port USB-C del portàtil, el port de la base destinat a l’ordinador, la sortida HDMI de la base i l’entrada HDMI 1 del monitor. El manual del portàtil indica que el port admet el **mode alternatiu DisplayPort**. El de la base indica que la sortida HDMI prové de DisplayPort natiu per USB-C. La font d’alimentació de la base queda connectada.

El recorregut és **port de vídeo USB-C del portàtil → cable a la base → sortida HDMI de la base → cable HDMI → entrada HDMI 1 del monitor**. Només canvia el cable al portàtil. Un altre port USB-C de la base pot servir per a accessoris o alimentació. Un altre port del portàtil pot oferir funcions diferents. Confirma quins ports has de fer servir als manuals. Microsoft cita el mode alternatiu del port i les capacitats del cable quan explica una connexió de pantalla limitada. [Guia de Microsoft per als problemes d’USB-C](https://support.microsoft.com/en-us/windows/fix-usb-c-problems-in-windows-f4e0e529-74f5-cdae-3194-43743f30eed2)

Abans d’atribuir la fallada al cable, la Maya tria HDMI 1. Amb el mateix cable HDMI i la mateixa entrada, prova una font HDMI que funciona i busca una imatge estable. Si la pantalla continua negra, prova un altre cable HDMI o una altra entrada. Una imatge amb la font independent valida aquest tram per al mode provat. Queden per comprovar la conversió de la base i la connexió al portàtil. [Comprovacions de Microsoft amb un sol monitor](https://support.microsoft.com/en-us/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows)

## Comprova tres funcions de la mateixa connexió

La Maya separa les comprovacions perquè tres mecanismes comparteixen el connector. **USB Power Delivery (USB PD)** regula la potència que ofereix la base i que demana el portàtil. La icona de bateria només indica si en aquell moment el portàtil es carrega. La Maya desconnecta el carregador separat i comença per sota del límit de càrrega configurat. El teclat verifica la comunicació USB bàsica. Si detecta les tecles, això no demostra una connexió SuperSpeed.

En aquest muntatge, la imatge necessita el mode alternatiu DisplayPort. El mode envia vídeo natiu per línies d’alta velocitat que un cable limitat a dades USB 2.0 i càrrega no té. La potència indicada no acredita aquestes línies. [Informació d’USB-IF sobre Power Delivery](https://www.usb.org/usb-charger-pd) · [Preguntes de VESA sobre DisplayPort per USB-C](https://www.displayport.org/faq/) · [Especificació d’USB-IF de cables i connectors Type-C, versió 2.5](https://www.usb.org/document-library/usb-type-cr-cable-and-connector-specification-release-24)

La Maya comprova al manual si la base admet USB 2.0 a la connexió amb l’ordinador. Aleshores etiqueta els cables:

- **A:** El cable original amb totes les funcions, que dona imatge a la prova de referència.
- **B:** El recanvi especificat només per a dades USB 2.0 i càrrega, sense vídeo.

1. **Comença amb A.** Deixa un monitor connectat. Prem **Windows + P** i tria **Amplia**. Si el monitor està disponible, tria una resolució i una freqüència compatibles amb la base i el monitor, com ara 1920 × 1080 a 60 Hz. Confirma que hi ha imatge. Si A no en dona mai, ves a les branques de fallada.
2. **Anota tres resultats.** Mira l’indicador de càrrega. Escriu una línia en un editor de text amb el teclat amb cable connectat a la base. Mou una finestra al monitor extern i comprova la imatge.
3. **Canvia només el cable al portàtil.** Canvia A per B i repeteix les tres proves. Mantén l’entrada del monitor i el cable HDMI. Reconnecta A i repeteix. Si Windows canvia el mode de projecció quan reconnectes, torna a triar **Amplia** i anota el canvi.

## Interpreta el resultat A/B/A

**Simulació per programari.** La base del model ofereix 65 W i el portàtil indica càrrega a partir de 45 W. A té un límit de 100 W, dades USB i línies DisplayPort. B té un límit de 60 W i dades USB 2.0, sense aquestes línies. La potència disponible és la menor entre l’oferta de la base i el límit del cable. Les tres passades donen 65 W, 60 W i 65 W. Són límits calculats del model. La prova s’ha fet només amb programari, sense portàtil, base ni monitor connectats.

| Cable al portàtil | Càrrega | Dades USB | Vídeo |
| --- | --- | --- | --- |
| A, de la base | Sí | Detecta tecles | Imatge |
| B, USB 2.0 | Sí | Detecta tecles | Sense senyal |
| A, reconnectat | Sí | Detecta tecles | Imatge |

**Prova de control.** Quan es limita B a 15 W al model, la càrrega passa a No. El teclat continua funcionant i el monitor segueix sense senyal. Només varia la potència disponible. En un equip real, registra per separat què passa amb la càrrega a baixa potència. La negociació, l’estat de la bateria i la càrrega de feina hi influeixen.

L’última A és important. La primera fixa la referència. Si amb B funciona el teclat però no hi ha imatge, la prova assenyala el camí del vídeo. L’última A recupera la imatge sense cap altre canvi de maquinari. El recanvi és inadequat per a aquest muntatge. La seva especificació de només USB 2.0 explica per què. Si un cable desconegut dona el mateix resultat, comprova’n les especificacions i l’estat per distingir un cable sense vídeo d’un cable avariat.

Si l’última A falla, recupera una referència estable abans d’atribuir la fallada a B. Reconnecta A, confirma l’entrada i el mode de projecció i repeteix la prova. Si B també perd el teclat, comprova que la base admeti l’enllaç USB 2.0 amb el portàtil i que el mateix teclat continuï funcionant amb A. Si totes dues fallades segueixen B, el canvi aïlla la connexió que falla. Les especificacions del cable i la base permeten atribuir la pèrdua de vídeo a la manca de línies DisplayPort.

## Segueix la branca que indiquen els resultats

### A no dona imatge mai

Torna a provar la font HDMI independent. Si funciona, reconnecta la base amb A i comprova els ports. Obre **Configuració → Sistema → Pantalla → Diverses pantalles → Detecta**. Si Windows mostra el monitor, tria **Amplia** i un mode de referència compatible. Si no hi és, prova directament una sortida de vídeo del portàtil que funcioni o prova la base amb un altre ordinador amb suport documentat per al mode de vídeo. Canvia un sol element per intent. Si el muntatge funcionava abans, consulta després les indicacions del fabricant per als gràfics i la base. [Passos de Microsoft per detectar una pantalla](https://support.microsoft.com/en-us/windows/how-to-use-multiple-monitors-in-windows-329c6962-5a4d-b481-7baa-bec9671f728a)

Abans de tocar el programari, comprova què requereix la base. La de la Maya fa servir el **mode alternatiu DisplayPort natiu**. Una sortida **DisplayLink** fa servir gràfics per USB i depèn de programari compatible a l’ordinador. Busca el controlador i els sistemes compatibles amb el model. Algunes bases segueixen camins de vídeo diferents segons el port. Una base **Thunderbolt o USB4** pot transportar vídeo per túnel. Comprova el port, el cable i la base, i si hi ha un mode alternatiu documentat per a un port USB-C normal. Identifica la sortida per interpretar bé el resultat A/B/A. [Gràfics DisplayLink de Synaptics](https://www.synaptics.com/products/displaylink-graphics) · [Informació d’USB-IF sobre USB4](https://www.usb.org/usb4) · [Introducció d’Intel a Thunderbolt 4](https://www.intel.com/content/www/us/en/architecture-and-technology/thunderbolt/thunderbolt-4-vs-usb-c.html)

### Hi ha imatge en el mode de referència, però falla en el que necessites

Mantén el cable que funciona i un sol monitor. Canvia resolució i freqüència d’una en una. A Windows, tria el monitor a **Configuració → Sistema → Pantalla → Pantalla avançada** abans d’ajustar la freqüència. Si desapareix la imatge o falta un mode, torna a l’últim ajust estable. Comprova els límits de la base per al mode de vídeo del portàtil i la sortida HDMI concreta. Després verifica l’entrada del monitor i la categoria del cable.

La certificació Premium High Speed HDMI cobreix funcions com 4K a 60 Hz. Per a 4K a 120 Hz, comprova cada tram, inclòs si el segment HDMI demana un cable Ultra High Speed HDMI. Si la cadena funciona a 1080p i falla només en modes superiors, investiga la capacitat i l’estabilitat de l’enllaç. [Passos de Microsoft per ajustar la freqüència](https://support.microsoft.com/en-us/windows/change-the-refresh-rate-on-your-monitor-in-windows-c8ea729e-0678-015c-c415-f806f04aae5a) · [Certificació de cables HDMI](https://www.hdmi.org/spec/premiumcable) · [Cable Ultra High Speed HDMI](https://www.hdmi.org/spec21sub/ultrahighspeedcable)

## Confirma la solució abans d’afegir accessoris

En l’exemple, la Maya conserva A. Si li cal un recanvi, tria un cable amb suport explícit de vídeo i la potència que requereixen el portàtil i la base. Comprova que Windows mostri el monitor, mou-hi una finestra amb la resolució i la freqüència desitjades i repeteix en reconnectar la base. Llavors afegeix els perifèrics d’un en un. La seqüència A/B/A li diu quin cable ha de retirar per a vídeo i li dona una referència si la fallada torna.

[Consulta les diferències entre estàndards i ports USB](/articles/usb-standards-and-ports_-a-users-guide/).
