---
title: "CompTIA Network+ N10-009: selecció de rutes i redundància de passarel·les · QoS"
date: 2023-07-07
lastmod: 2027-01-01
toc: true
draft: false
description: "Compara la preferència de rutes, el prefix més llarg i la commutació de passarel·la. Verifica OSPF al laboratori de N10-009. Comprova les cues de QoS."
genre: ["CompTIA Network+", "N10-009", "Xarxes informàtiques", "Curs de certificació"]
tags: ["CompTIA Network+", "N10-009", "Encaminament", "Pràctiques de xarxa", "Diagnòstic de xarxes", "Preparació d’exàmens"]
cover: "/img/cover/An_illustration_of_interconnected_network_devi.webp"
coverAlt: "Il·lustració d’aparells de xarxa interconnectats que intercanvien dades."
coverCaption: "Selecció de rutes i reenviament a la xarxa"
---

[Torna al curs de Network+](/network-plus-start)

## Introducció

Quan un paquet ha de travessar diverses xarxes, l’encaminador necessita una ruta vàlida cap a la destinació. Aquest tema presenta RIP, OSPF, EIGRP i BGP, els protocols d’estat d’enllaç i vector de distància, les rutes estàtiques i per defecte, i el paper de cada equip.

{{< youtube id="YRzr56cwgCg" >}}

## Protocols d’encaminament dinàmic

Aquests protocols intercanvien informació de rutes entre encaminadors. Quan canvia la topologia o cau un enllaç, recalculen quines destinacions són accessibles i actualitzen les rutes.

### Protocol d’informació d’encaminament (RIP) {#routing-internet-protocol-rip}

RIP és un protocol de vector de distància que fa servir el nombre de salts com a mètrica per defecte. El valor 16 marca una destinació inabastable. RIPv2 anuncia rutes IPv4 i RIPng és el protocol separat per a IPv6. [Especificació de RIPv2](https://www.rfc-editor.org/rfc/rfc2453) · [Especificació de RIPng](https://www.rfc-editor.org/rfc/rfc2080)

### Primer camí més curt (OSPF)

OSPF és un protocol d’estat d’enllaç que calcula els camins amb l’algorisme de Dijkstra. El cost s’assigna a la sortida de cada interfície i se suma al llarg del camí. OSPF prefereix el cost total més baix. Alguns equips deriven el cost per defecte de l’amplada de banda. L’estàndard no combina amplada, retard i fiabilitat en una única mètrica. Revisa l’amplada de banda de referència i els costos de les interfícies. [RFC 2328, secció 16](https://www.rfc-editor.org/rfc/rfc2328#section-16)

### Protocol d’encaminament interior millorat (EIGRP)

Cisco va desenvolupar EIGRP, un protocol avançat de vector de distància. Alguns materials l’anomenen híbrid. Fa servir l’algorisme d’actualització difusa (DUAL), admet el repartiment de càrrega entre rutes de cost desigual i permet resumir rutes.

### Protocol de passarel·la de frontera (BGP)

BGP intercanvia rutes entre sistemes autònoms (AS). Els sistemes autònoms defineixen polítiques segons els atributs de camí, com ara la seqüència d’AS que ha recorregut l’anunci. La política pot prioritzar un camí encara que un altre sembli més curt.

## Estat d’enllaç, vector de distància i protocols anomenats híbrids

Els protocols es distingeixen pel tipus d’informació que intercanvien i per com troben els camins.

### Protocols d’estat d’enllaç

OSPF intercanvia informació d’enllaços. Dins una àrea, els encaminadors sincronitzen la base de dades de l’estat dels enllaços i calculen els camins amb el cost. Els encaminadors de frontera d’àrea anuncien prefixos accessibles entre àrees.

### Protocols de vector de distància

RIP intercanvia rutes amb els veïns i compara el nombre de salts. Els anuncis dels veïns donen una visió indirecta de la xarxa. La informació desactualitzada pot causar bucles mentre es restableix la convergència.

### Protocols anomenats híbrids

Alguns materials agrupen EIGRP en aquesta categoria. EIGRP manté una taula de topologia amb les destinacions i les rutes anunciades pels veïns. DUAL calcula quins camins es poden utilitzar. Aquesta taula és diferent del mapa d’estat d’enllaç d’OSPF.

## Encaminament estàtic i rutes per defecte

Una ruta estàtica es configura manualment cap a una xarxa determinada. És útil si el camí ha de ser fix, hi ha poques xarxes o cal controlar un segment concret.

La ruta per defecte proporciona un camí quan no hi ha cap prefix instal·lat més específic que coincideixi amb la destinació. Sovint es configura cap a l’encaminador de sortida.

## Distància administrativa, encaminament interior i exterior, i temps de vida

{{< youtube id="HR59xk4umWY" >}}

### Distància administrativa

La distància administrativa (AD) ordena les fonts que ofereixen rutes utilitzables cap al mateix prefix. El valor de Cisco IOS per defecte és 110 per a OSPF i 120 per a RIP. Per al mateix prefix, es prefereix el candidat OSPF. L’AD és local i configurable. Compara les mètriques dins del seu protocol. [Referència de Cisco sobre distància administrativa](https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/15986-admin-distance.html)

### Encaminament exterior i interior

BGP intercanvia rutes entre sistemes autònoms, com ara xarxes de proveïdors i d’organitzacions. RIP, OSPF i EIGRP s’utilitzen dins d’un sistema autònom.

### Temps de vida (TTL)

El camp TTL d’IPv4 limita el temps d’un paquet en trànsit. Cada encaminador que el reenvia redueix el TTL almenys una unitat. IPv6 utilitza el límit de salts (Hop Limit), que minva una unitat per node de reenviament. Els paquets amb el valor a zero es descarten per limitar els efectes d’un bucle. [Requisits de reenviament IPv4](https://www.rfc-editor.org/rfc/rfc1812#section-5.2.4.3) · [Especificació de la capçalera IPv6](https://www.rfc-editor.org/rfc/rfc8200#section-3)

L’encaminament tria el camí. Les polítiques de qualitat de servei (QoS) classifiquen, marquen, regulen o programen el trànsit. L’ordre depèn del dispositiu i la política. Consulta [Gestió de l’amplada de banda i QoS (en anglès)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst) per estudiar la regulació i el condicionament del trànsit, el marcatge i les cues.

## Gestió de l’amplada de banda

### Conformació del trànsit

La conformació retarda els paquets que superen la taxa configurada en una cua finita. Quan la cua s’omple, es descarten els paquets nous. Abans d’avaluar la configuració, anota el sentit del trànsit i la taxa admesa a l’enllaç.

### Qualitat de servei (QoS)

La política classifica el trànsit i decideix com s’atenen les cues quan competeixen per la capacitat. Defineix límits per mantenir el progrés de les altres classes.

### Comprova el retard de la cua de sortida {#verify-egress-queue-delay}

Durant la còpia de seguretat, augmenta el retard de les trucades i s’omple la cua de sortida de l’enllaç de la sucursal. Els registres previs i simultanis mostren el mateix salt següent.

Compara el retard i les pèrdues de cada classe entre els dos intervals. Prova al laboratori la política que prioritza les trucades aprovades amb la còpia activa. Anota el retard de trucada, el cabal de la còpia, els descartaments de la cua i el salt següent.

## Comparació i ubicació d’equips

Cada aparell té una funció. Situa’l segons el trànsit que ha d’atendre.

- **Encaminadors**: Reenvien paquets entre xarxes a la capa 3. Seleccionen la ruta a partir de la destinació IP.
- **Commutadors**: En una LAN, els commutadors de capa 2 reenvien trames segons les adreces MAC.
- **Tallafocs**: Inspeccionen el trànsit i apliquen normes per permetre o bloquejar connexions.
- **Equilibradors de càrrega**: Distribueixen sol·licituds entre diversos servidors i ajuden a mantenir el servei disponible.
- **Punts d’accés**: Connecten clients sense fils amb la xarxa cablejada.

La ubicació depèn del disseny i l’abast. Els **encaminadors** connecten xarxes i sovint es col·loquen al perímetre. Els **commutadors** connecten dispositius dins la LAN. Els **tallafocs** marquen límits entre xarxes. Els **equilibradors de càrrega** es posen davant de diversos servidors d’un servei. Els **punts d’accés** es col·loquen d’acord amb les mesures de cobertura.

______

## Repàs

Les **tecnologies d’encaminament** relacionen rutes, destinacions i equips. Els **protocols dinàmics** com **RIP, OSPF, EIGRP i BGP** propaguen informació sobre la xarxa. Els **protocols d’estat d’enllaç, vector de distància i els anomenats híbrids** calculen les rutes de formes diferents. Les **rutes estàtiques i per defecte** es configuren segons el disseny. La **gestió de l’amplada de banda** i les tècniques com el **condicionament de trànsit i la QoS** tracten les cues i la prioritat. Col·loca cada equip segons la seva funció.

Practica la **selecció de rutes** i comprova quins **camins i serveis es recuperen** després d’una fallada.

## Objectius de l’examen sobre selecció de rutes i redundància

La instal·lació de rutes i el reenviament de paquets són decisions diferents. El protocol aplica la seva mètrica i política per seleccionar candidats per a un prefix. L’encaminador compara les fonts amb rutes vàlides per al mateix prefix mitjançant la preferència o la distància administrativa. En reenviar un paquet, busca la coincidència més llarga a la base de dades de reenviament (FIB). La ruta per defecte s’utilitza quan no hi ha cap coincidència més específica.

N10-009 esmenta BGP, EIGRP i OSPF com a exemples de protocols dinàmics. EIGRP és un vector de distància avançat, encara que alguns materials l’anomenin híbrid. RIP i RIPng serveixen per comparar. RIPv2 anuncia IPv4 i RIPng, IPv6.

La traducció d’adreces (NAT) canvia adreces en travessar un límit. La traducció d’adreces i ports (PAT) també empra els ports de transport perquè diversos equips comparteixin una adreça externa. Un protocol de redundància de primer salt (FHRP) fa que diverses passarel·les presentin una adreça virtual (VIP) comuna als clients. Les subinterfícies permeten transportar diverses xarxes etiquetades per una interfície física. Anota quin aparell executa cada funció, la direcció de la traducció, la passarel·la del client i què passa si cau una passarel·la. La topologia bàsica de Packet Tracer només té una passarel·la de la xarxa interna. Fes servir el registre proporcionat per analitzar la commutació.

Els [objectius oficials de N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4) separen els punts examinats dels exemples de context.
- [Objectius vigents de N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

______

### Interpreta registres de reenviament i commutació (objectiu 2.1)

Hi ha una ruta per defecte i una ruta instal·lada a `192.0.2.0/24`. Un paquet cap a `192.0.2.40` segueix la /24 perquè la **longitud del prefix** determina la millor coincidència entre rutes instal·lades. La distància administrativa es fa servir durant la instal·lació si diverses fonts ofereixen el mateix prefix. Una distància menor de la ruta per defecte no desplaça la /24.

**Comprovació de traducció.** Dos clients interns contacten amb un servei remot des del mateix número de port d’origen. En un registre PAT apareixen amb la mateixa adreça externa però amb ports d’origen traduïts diferents. Les assignacions permeten retornar cada resposta al client correcte. Una assignació NAT estàtica d’un a un reserva una adreça traduïda per a una adreça interna. La topologia bàsica no té un servei extern separat més enllà de R2. Analitza els registres com a exercici sobre paper.

Fes servir el registre **FHRP** fictici en aquesta etapa. Les dues passarel·les només existeixen al cas sobre paper.

| Observació | Abans del manteniment | Durant el manteniment |
|---|---|---|
| Passarel·la A | Activa | Fora de servei |
| Passarel·la B | En espera | Activa |
| Passarel·la del client | VIP compartida | La mateixa VIP |
| Sol·licitud del client a un servei remot | Èxit | Temps d’espera esgotat |

**Decisió.** El canvi de rol s’ha produït, però el servei continua sense respondre. Comprova la ruta de sortida de la passarel·la B i el camí de retorn. Mantén la VIP al client i repeteix la sol·licitud després de reparar la connexió.

### Decideix quina ruta s’instal·la i quina reenvia (objectiu 2.1)

Utilitza aquests registres d’un encaminador amb els valors per defecte de Cisco. Per a `192.0.2.0/24`, OSPF proporciona cost 30 amb AD 110 i RIP proporciona dos salts amb AD 120. Tots dos salts següents són accessibles. S’instal·la OSPF perquè tots dos candidats coincideixen en el prefix i 110 és inferior a 120. Salts de RIP i cost d’OSPF són mesures diferents.

També hi ha una ruta estàtica per defecte seleccionada amb AD 1. El trànsit cap a `192.0.2.40` segueix la /24 instal·lada. En aquest cas, el trànsit cap a `203.0.113.7` segueix la ruta per defecte. Si desapareix la ruta OSPF i la de RIP continua essent vàlida, s’instal·la la /24 de RIP i `192.0.2.40` continua coincidint amb la /24. Documenta el prefix, la font de ruta, el salt següent i una prova del servei després del canvi. La ruta triada només estableix la decisió de reenviament.

## Passos següents

Continua amb [Gestió de l’amplada de banda i QoS (en anglès)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) o torna al [curs de Network+](/network-plus-start/).

## Laboratori progressiu, etapa 06: encaminament

Amplia la [topologia compartida del curs](/network-plus-start/#laboratori-progressiu-n10-009) en una còpia aïllada del simulador. Desa l’estat inicial com a `06-before`.

**Munta i comprova.** Crea un diagrama, una configuració, una captura, un registre, una incidència o un informe de prova que tracti el prefix més llarg, la font de la ruta, les mètriques, les rutes estàtiques i per defecte, el cost OSPF, NAT, PAT, FHRP, VIP i subinterfícies. Vincula cada decisió a R1, R2, SW1, SW2, AP1, SRV1 o un dispositiu final. Anota el resultat esperat i el resultat observat.

### Introducció de la fallada i recuperació

Afegeix una ruta més específica a un salt següent incorrecte. Desa les proves de la ruta i el rastreig i elimina la ruta.

### Lliurament i criteri de superació

Lliura **`06-routing-technologies-concepts.md`** amb la finalitat, els nodes afectats, el risc i la reversió, les proves anteriors a la fallada, de la fallada i de la recuperació, i la confirmació de neteja.

**Superat.** El registre cobreix tots els punts, aporta proves del diagnòstic, confirma que el servei torna a funcionar i demostra la neteja.

[Etapa anterior](/network-plus/network-services-connectivity-options-architecture/) | [Etapa següent (en anglès)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/)

### Procediment reproduïble i exemple emplenat

Fes servir les subinterfícies i rutes del curs. Afegeix OSPF a R1 amb `router ospf 1`, `network 10.10.0.0 0.0.255.255 area 0` i `network 10.255.0.0 0.0.0.3 area 0`. A R2, afegeix `network 10.255.0.0 0.0.0.3 area 0` i `network 198.51.100.1 0.0.0.0 area 0`. Comprova l’OSPF amb `show ip ospf neighbor` i `show ip route ospf`. El veí ha de mostrar `FULL` i R1 ha d’aprendre `198.51.100.1/32` mitjançant OSPF. Per provar el prefix més llarg, usa `show ip route <destination>`. Afegeix NAT/PAT a R2 després de definir les interfícies interna i externa. Empra el registre FHRP subministrat, perquè la topologia bàsica només té una passarel·la de campus.

### Referència principal

- [Objectius vigents de N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
