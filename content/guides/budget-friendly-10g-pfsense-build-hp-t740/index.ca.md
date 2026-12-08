---
title: "Construcció assequible d'un pfSense de 10g amb l'HP t740 per a..."
date: 2023-11-21
lastmod: 2026-12-08
toc: true
draft: false
description: "Descobriu com construir fàcilment un encaminador i tallafocs pfSense de 10 gigabits amb pressupost ajustat gràcies a l'HP t740, per aconseguir una xarxa d'alt rendiment segons les vostres necessitats."
genre: ["Xarxes", "Ciberseguretat", "Maquinari", "Bricolatge", "Codi obert", "Petita empresa", "Xarxa domèstica", "Tecnologia", "Solucions informàtiques", "Seguretat de xarxa"]
tags: ["pfSense", "HP t740", "Encaminador de 10g", "Seguretat de xarxa", "Assequible", "Xarxes fetes per tu", "Encaminador de codi obert", "Ciberseguretat", "Configuració de xarxa domèstica", "Solucions informàtiques", "Xarxes per a petites empreses", "Xarxes senzilles", "Configuració d'encaminador", "Programari de tallafocs", "Configuració de maquinari", "Rendiment de xarxa", "Configuració de VPN", "Optimització de xarxa", "Instal·lació de pfSense", "Monitoratge de xarxa", "Normatives governamentals", "Encaminador d'alt rendiment", "Ethernet de 10 gigabits", "Personalització de xarxa", "Detecció d'intrusions", "Filtratge de contingut", "Millores de xarxa", "Accés remot segur", "Manteniment de xarxa", "Funcions de pfSense"]
cover: "/img/cover/budget-friendly-10g-pfsense-build-hp-t740.webp"
coverAlt: "Il·lustració d'un client lleuger HP t740 amb ports de xarxa i formes abstractes que representen el flux de dades, sobre un fons blau marí profund amb colors vius."
coverCaption: "Simplifiqueu la vostra xarxa amb l'HP t740 i pfSense"
ref: ["/guides/installing-pfsense-on-hp-t740-thin-client"]
---
**Construcció assequible d'un pfSense de 10 gigabits amb l'HP t740**

En l'era digital actual, disposar d'una xarxa sòlida i segura és essencial tant per a persones com per a empreses. **pfSense**, un potent programari de tallafocs i encaminador de codi obert, ofereix una solució rendible per aconseguir una xarxa d'alt rendiment. Si voleu construir un encaminador pfSense de 10g amb pressupost ajustat, el **client lleuger HP t740** és una excel·lent opció de maquinari. En aquesta guia us acompanyem pels passos per crear un encaminador pfSense potent amb l'HP t740, amb la velocitat i la seguretat que necessiteu sense gastar massa.

______

## Per què triar pfSense i l'HP t740?

### **pfSense: una opció fiable per a la seguretat de la xarxa**

[**pfSense**](https://www.pfsense.org/) és una plataforma de tallafocs i encaminador de codi obert ben consolidada que ofereix funcions avançades, seguretat sòlida i molta personalització. S'utilitza àmpliament en entorns domèstics i empresarials per protegir xarxes i garantir un flux de dades fluid. Amb pfSense podeu gaudir de funcions com el suport de VPN, la detecció i prevenció d'intrusions, el filtratge de contingut i molt més.

### **HP t740 Thin Client: una opció assequible**

{{< figure src="t740.webp" alt="Client lleuger HP t740" link="https://amzn.to/3Td6xJE" >}}

El [**HP t740 Thin Client**](https://support.hp.com/us-en/document/c06433828) és un maquinari sovint oblidat que es pot reutilitzar com a encaminador pfSense potent. Té una bona relació qualitat-preu i es pot trobar per 400 dòlars o menys, és eficient energèticament amb un consum de 50 W o menys i és petit, amb uns 1 L de volum, cosa que el fa ideal per a ús domèstic i en petites oficines. L'HP t740 s'ofereix amb diverses opcions de maquinari, com un processador AMD Ryzen i suport per a diverses interfícies de xarxa mitjançant la seva ranura d'expansió PCI.

______

## Com construir el vostre encaminador pfSense de 10g

### **Requisits de maquinari**

Abans de començar, comproveu que teniu tots els components de maquinari necessaris per a la vostra construcció pfSense de 10g amb l'HP t740:

- [**Client lleuger HP t740**](https://amzn.to/3Td6xJE) amb un processador AMD Ryzen R1505G
- [**Targetes d'interfície de xarxa (NIC)**](https://amzn.to/48tAHhi) amb suport per a Ethernet de 10 gigabits
  - Opcionalment, deixeu la targeta de 10g per més endavant i comenceu amb una targeta [1gbe](https://amzn.to/48siP6u) o [2.5gbe](https://amzn.to/46jbRPu) més barata.
- **RAM** suficient
  - Com a mínim 8g de RAM, però és recomanable [16g](https://amzn.to/3PwZTea) si fareu molt de filtratge DNS o inspecció de paquets
- [**Emmagatzematge suficient**](https://amzn.to/3Px0kFk)
  - Recomanem com a mínim 256g d'emmagatzematge.
  - Cal tenir en compte que la targeta eMMC que ve amb el t740 no és acceptable.
- [**Unitat USB**](https://amzn.to/3PwzDRe) per a la instal·lació de pfSense
  - Qualsevol de 8g o més serveix.

#### Instal·lació del maquinari

Haureu d'obrir l'HP t740 i instal·lar el nou SSD, la RAM i la targeta de xarxa.

Aquest vídeo us ajudarà.

{{< youtube id="i7bvaglumBQ" >}}

### **Com afegir targetes NIC de 10g**

{{< figure src="internal.webp" alt="Ranura PCI interna de l'HP t740" link="https://amzn.to/3Td6xJE" >}}

Per aconseguir capacitats d'Ethernet de 10 gigabits, haureu d'afegir targetes NIC de 10g a l'HP t740. Consulteu la [llista de compatibilitat de maquinari de pfSense](https://docs.netgate.com/pfsense/en/latest/hardware/index.html) per assegurar la compatibilitat. Instal·leu les targetes NIC i configureu-les a pfSense.

### **Instal·lació de pfSense**

1. Comenceu [descarregant la darrera versió de pfSense](https://www.pfsense.org/download/).

2. Creeu una unitat USB d'arrencada amb l'instal·lador de pfSense amb eines com **Rufus** (Windows) o **dd** (Linux).

3. Inseriu la unitat USB a l'HP t740 i seguiu les instruccions de la nostra guia sobre [instal·lar pfSense a l'HP t740](https://simeononsecurity.com/guides/installing-pfsense-on-hp-t740-thin-client/).
   1. És una mica diferent de la instal·lació estàndard. **Llegiu la guia**.

### **Configuració de pfSense**

{{< youtube id="bjr0rm93uVA" >}}

Un cop instal·lat pfSense, l'haureu de configurar segons les necessitats de la vostra xarxa. Aquestes són algunes configuracions essencials:

- **Interfícies LAN i WAN**: configureu les interfícies LAN i WAN i ajusteu les adreces IP i la configuració DHCP.

- **Regles del tallafocs**: creeu regles per permetre o bloquejar el trànsit segons els vostres requisits.

- **Configuració de VPN**: configureu serveis VPN com OpenVPN o IPsec per a un accés remot segur.

______


## Optimitzar l'encaminador pfSense

### **Ajustar el rendiment**

Per maximitzar el rendiment de l'encaminador, tingueu en compte aquestes optimitzacions:

- [Activeu la descàrrega de maquinari](https://docs.netgate.com/pfsense/en/latest/hardware/tune.html) a les targetes NIC compatibles per reduir l'ús de CPU.
- Ajusteu les regles del tallafocs i la configuració NAT per a un processament de paquets eficient.
- [Actualitzeu pfSense regularment per beneficiar-vos de les correccions de seguretat i les millores de rendiment.](https://docs.netgate.com/pfsense/en/latest/install/upgrade-guide.html)

### **Monitoratge i manteniment**

Utilitzeu les eines de monitoratge i els registres integrats de pfSense per vigilar l'activitat de la xarxa i resoldre problemes ràpidament. Feu còpies de seguretat de la configuració de pfSense regularment per evitar la pèrdua de dades.


______

______

## Conclusió

Construir un encaminador pfSense de 10g amb pressupost ajustat i l'HP t740 és una excel·lent opció per a qui busca velocitat i seguretat. Amb les capacitats riques en funcions de pfSense i el preu assequible de l'HP t740, podeu crear una solució de xarxa fiable sense gastar massa. Tingueu present que la seguretat de la xarxa és fonamental i que mantenir-vos al dia amb les darreres normatives governamentals és essencial per al compliment.

Si voleu millorar les capacitats de la vostra xarxa dins de límits pressupostaris, considereu aquesta configuració pfSense assequible amb l'HP t740.

______

## Referències

- [Lloc web oficial de pfSense](https://www.pfsense.org/)
- [Llista de compatibilitat de maquinari de pfSense](https://docs.netgate.com/pfsense/en/latest/hardware/index.html)
- [Baixar pfSense](https://www.pfsense.org/download/)
