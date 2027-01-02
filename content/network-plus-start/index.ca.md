---
title: "Curs de CompTIA Network+ N10-009 i laboratoris de resolució de problemes"
date: 2023-07-28
toc: true
draft: false
description: "Practica la resolució d’avaries de l’N10-009 amb laboratoris progressius, una prova final amb tres avaries, transcripcions i un exercici de retorn IPv6."
lastmod: 2027-01-02
genre: ["CompTIA Network+", "N10-009", "Xarxes", "Curs de certificació"]
tags: ["CompTIA Network+", "N10-009", "laboratori de xarxa", "conceptes de xarxa", "implementació de xarxa", "operacions de xarxa", "seguretat de xarxa", "resolució de problemes de xarxa", "preparació de l'examen"]
course_landing: true
course_keywords: ["resolució de problemes de xarxa"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_holding_a_Network.webp"
coverAlt: "Una il·lustració de dibuixos animats d'una persona que sosté una insígnia de certificació Network+, envoltada de dispositius de xarxa i cables, que representa el curs de domini de Network+."
coverCaption: "Impulsa la teva carrera en xarxes"
---

**L'examen N10-009 té cinc dominis.** Consulta els objectius oficials per comprovar cada tema abans de programar l'examen. Aquest curs és una guia d'estudi, no substitueix la pràctica de configuració supervisada.

| Domini | Pes | Enfocament d'estudi |
|---|---:|---|
| **Conceptes de xarxa** | 23% | Protocols, adreçament, ports i arquitectura |
| **Implementació de xarxa** | 20% | Encaminament, commutació, sense fils i instal·lació física |
| **Operacions de xarxa** | 19% | Monitoratge, documentació, serveis i recuperació |
| **Seguretat de xarxa** | 14% | Accés, segmentació, enduriment i amenaces |
| **Resolució de problemes de xarxa** | 24% | Mètode, aïllament de fallades, eines i evidència |

## Recursos

Per als noms actuals dels temes, consulta els objectius del document [N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652). L’enllaç d’AzureEdge de sota correspon a la versió 4.0.

- [Consells per aprovar els exàmens CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [Prova de pràctica de Network+](/network-plus-practice-test/)
- [Objectius oficials de l'examen Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Vídeos de Network Plus de Professor Messer](https://www.youtube.com/watch?v=As6g6IXcVa4&list=PLG49S3nxzAnlCJiCrOYuRYb6cne864a7G/)
- [Recursos d'aprenentatge addicionals (en anglès)](https://simeononsecurity.com/recommendations/learning_resources/)

## Domini 1: Conceptes de xarxa (23%)

{{< figure src="networking-fundamentals-osi-model.webp" alt="Un gràfic informatiu que mostra nodes de xarxa interconnectats i il·lustra les capes del model OSI i les seves funcions. Cada capa té un codi de color i una etiqueta, cosa que crea una guia visual per entendre les capes i les seves interaccions." caption="Recórrer les capes de xarxa: una guia visual dels fonaments del model OSI." >}}

### [traça de paquets OSI i xarxes virtuals](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) {#introducció-als-fonaments-de-xarxes}

- Introducció a la importància dels fonaments de xarxes
- Visió general del model OSI i dels conceptes d'encapsulació
- Exploració de les topologies de xarxa i de les seves característiques
- Explicació detallada de les set capes del model OSI
- Funcions, protocols i exemples associats a cada capa
- Èmfasi en el paper de l'encapsulació en la transmissió de dades
- Exploració de diverses topologies de xarxa: bus, estrella, anell, malla i híbrida
- Avantatges, inconvenients i casos d'ús de cada topologia
- Debat sobre l'impacte de la topologia en el rendiment de la xarxa i en la tolerància a fallades
- Comparació de LAN, WAN, MAN, PAN i WLAN
- Comprensió de l'abast i dels casos d'ús típics de cada tipus de xarxa
- Diferència entre xarxes client-servidor i d'igual a igual
- Seguiment d’ICMP i HTTP per un encaminador, comprovació de la recuperació de l’enllaç i comparació de dissenys de xarxa

[Localitza una assignació de VLAN incorrecta](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#find-virtual-switch-vlan-mismatch)

[Comprova què protegeix un túnel GRE (objectius 1.4 i 1.8)](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#verify-gre-forwarding-and-ipsec-protection)

### [Cables, connectors i adreçament IP (en anglès)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) {#cables-connectors-i-adreçament-ip}

- Visió general dels diferents tipus de cable i del seu ús adequat
- Explicació dels connectors, dels estàndards de terminació i dels tipus de fibra
- Configuració de subxarxes i comprensió dels esquemes d'adreçament IP

### [Ports, protocols i serveis de xarxa (en anglès)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) {#ports-protocols-i-serveis-de-xarxa}

- Explicació dels ports i protocols habituals i de les seves aplicacions
- Introducció d'alternatives xifrades per a la comunicació segura
- Comprensió dels tipus de protocol IP i de l'orientació a connexió davant del mode sense connexió

### [Serveis de xarxa, DHCP, DNS i hora segura](/network-plus/network-services-connectivity-options-architecture/) {#serveis-de-xarxa-opcions-de-connectivitat-i-arquitectura}

- Exploració dels serveis DHCP, DNS i NTP i de les seves funcionalitats
- [Comparar proves del client, el relé i el servidor quan falla una concessió DHCP](/network-plus/network-services-connectivity-options-architecture/#locate-failed-dhcp-lease)
- [Comprova l’antiguitat, la desviació i l’autenticació d’una mostra horària](/network-plus/network-services-connectivity-options-architecture/#verify-authenticated-time-source)
- [Comprova DNSSEC amb una connexió xifrada](/network-plus/network-services-connectivity-options-architecture/#check-dnssec-over-encrypted-dns)
- [Diagnostica una resposta DNS negativa en memòria cau](/network-plus/network-services-connectivity-options-architecture/#diagnose-cached-negative-dns-answer)
- Comprensió de l'arquitectura bàsica de xarxa corporativa i de centre de dades
- Resum dels conceptes de núvol i de les opcions de connectivitat
- Explicació dels diferents tipus de connexió a les xarxes d'emmagatzematge
- Debat sobre les tecnologies Fibre Channel, FCoE i iSCSI

### [Conceptes de computació en núvol i d'infraestructura (en anglès)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) {#conceptes-de-computació-en-núvol-i-d}

- Comprensió dels models de desplegament: públic, privat, híbrid i comunitari
- Explicació dels models de servei: SaaS, IaaS, PaaS i DaaS
- Introducció a la infraestructura com a codi i a la seva importància en l'automatització
- Exploració de les implicacions de seguretat en la computació en núvol i en la multiocupació
- Comprensió dels conceptes d'elasticitat i d'escalabilitat a les xarxes
- Destacar la importància de les mesures de seguretat de xarxa


## Domini 2: Implementació de xarxa (20%)

{{< figure src="network-devices-management.webp" alt="Una imatge que mostra un tècnic de xarxa gestionant un panell de control amb diversos dispositius de xarxa, com encaminadors, commutadors i punts d'accés. El tècnic connecta cables, configura paràmetres i optimitza el rendiment de la xarxa. Els dispositius estan etiquetats i tenen codi de color per a més claredat." caption="Dominar la xarxa: gestió eficient dels dispositius de xarxa." >}}

### [Introducció als dispositius de xarxa (en anglès)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) {#introducció-als-dispositius-de-xarxa}

- Visió general dels dispositius de xarxa i del seu paper
- Explicació dels commutadors de capa 2, encaminadors, concentradors, punts d'accés, etc.
- Comparació de diversos dispositius de xarxa i de les seves característiques

### [Tecnologies i conceptes d'encaminament](/network-plus/routing-technologies-concepts/) {#tecnologies-i-conceptes-d}

- [Comprova el retard de la cua de sortida](/network-plus/routing-technologies-concepts/#verify-egress-queue-delay)

- Comprensió dels protocols d'encaminament dinàmic: RIP, OSPF, EIGRP, BGP
- Explicació dels protocols d'encaminament d'estat d'enllaç, de vector de distància i híbrids
- Configuració i ús de l'encaminament estàtic i de les rutes per defecte

### [Cues, condicionament i control de cabal amb QoS (en anglès)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) {#gestió-de-l}

- [Calcula la cua d’una ràfega i tria com limitar el cabal (en anglès)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

- Introducció a la gestió de l'amplada de banda i a la formació del trànsit
- Explicació dels principis i de les tècniques de qualitat de servei (QoS)
- Implementació de QoS per prioritzar el trànsit de xarxa

### [Característiques i configuracions de la commutació Ethernet (en anglès)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) {#característiques-i-configuracions-de-la-commutació-ethernet}

- Configuració i desplegament de VLAN i de VLAN de veu
- Explicació de les configuracions de port, de l'etiquetatge i de l'agregació
- Implementació de la seguretat de port, del mirall de ports i de les trames jumbo

### [Associacions ARP i detecció de conflictes IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) {#protocol-de-resolució-d}

- Comprensió d'ARP i del seu paper en la resolució d'adreces IP a adreces MAC
- Explicació del Protocol de descobriment de veïns (NDP) en xarxes IPv6
- Resolució de problemes habituals relacionats amb ARP i NDP

[Compara proves ARP de DHCP i d’adreces estàtiques](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#compare-dai-binding-evidence)

[Verifica la recuperació després d’un conflicte d’adreces IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#verify-ipv6-address-conflict)

### [Estàndards i tecnologies sense fils](/network-plus/network-plus-course-wireless-standards-technologies/) {#estàndards-i-tecnologies-sense-fils}

- Exploració dels diferents estàndards 802.11: a, b, g, n, ac, ax
- Freqüències, abast i agregació de canals en xarxes sense fils
- Visió general dels tipus d'antena, dels estàndards de xifratge i de les configuracions d'SSID

### [Tecnologies cel·lulars i comunicació sense fils (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) {#tecnologies-cellulars-i-comunicació-sense-fils}

- Comprensió de les tecnologies cel·lulars: CDMA, GSM, LTE, 3G, 4G, 5G
- Exploració dels conceptes de MIMO i MU-MIMO en la comunicació sense fils
- Anàlisi dels avenços i de les implicacions de les xarxes cel·lulars


## Domini 3: Operacions de xarxa (19%)

{{< figure src="network-performance-monitoring.webp" alt="Una imatge que mostra un centre d'operacions de xarxa (NOC) amb diverses pantalles que mostren mètriques de rendiment, registres i dades de sensors ambientals en temps real. Els tècnics supervisen i gestionen el rendiment de la xarxa i atenen qualsevol incidència. El NOC està ben organitzat i equipat amb eines de monitoratge avançades." caption="Optimitzar el rendiment de la xarxa: dins del centre d'operacions de xarxa (NOC)." >}}

### [Monitoratge i gestió del rendiment (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/) {#monitoratge-i-gestió-del-rendiment}
- Introducció a les mètriques de rendiment i als sensors
- Comprensió de les mètriques de rendiment del dispositiu i del xassís
- Monitoratge de la temperatura, de l'ús de la CPU i de la memòria
- Mètriques de xarxa: amplada de banda, latència i jitter
- Visió general d'SNMP (Protocol simple de gestió de xarxa)
- Ús de traps, OID i MIB per al monitoratge

### [Registres de xarxa i enregistrament (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/) {#registres-de-xarxa-i-enregistrament}
- Importància dels registres dels dispositius de xarxa
- Revisions dels registres i la seva importància
- Tipus de registres: registres de trànsit, registres d'auditoria, syslog
- Nivells de registre i nivells de gravetat
- Estadístiques i estat de les interfícies i la seva interpretació
- Monitoratge d'errors o d'alertes d'interfície

### [Factors ambientals i sensors (en anglès)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/) {#factors-ambientals-i-sensors}
- Monitoratge de factors ambientals: temperatura, humitat, electricitat
- Importància del monitoratge d'inundacions i del seu impacte a la xarxa
- Línies base i la seva importància en el monitoratge de xarxa
- Visió general de les dades de NetFlow per a l'anàlisi de xarxa
- Seguiment del temps de funcionament i d'inactivitat de la xarxa

### [Plans, procediments i polítiques (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/) {#plans-procediments-i-polítiques}
- Introducció als plans i als procediments en les operacions de xarxa
- Gestió de canvis i el seu paper en el manteniment de l'estabilitat de la xarxa
- Pla de resposta a incidents, pla de recuperació davant de desastres i pla de continuïtat del negoci
- Cicle de vida dels sistemes i el seu impacte en les operacions de xarxa
- Procediments operatius estàndard (SOP) per a la gestió de xarxa

### [Documentació i polítiques (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) {#documentació-i-polítiques}
- Importància dels documents i de les polítiques de l'organització
- Visió general de la documentació habitual: diagrames de xarxa, diagrames de cablejat
- Informes d'estudi del lloc i informes d'auditoria i d'avaluació
- Configuracions de línia base i el seu paper en la gestió de xarxa
- Comprensió dels acords habituals: NDA, SLA, MOU

### [Disponibilitat i resiliència de la xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/) {#disponibilitat-i-resiliència-de-la-xarxa}
- Explicació dels conceptes d'alta disponibilitat (HA) i de recuperació davant de desastres (DR)
- Equilibri de càrrega i el seu paper per garantir la disponibilitat de la xarxa
- Multicamí i agrupació de NIC per a la redundància
- Maquinari redundant i clústers per millorar la resiliència de la xarxa
- Suport d'instal·lacions i d'infraestructura per al temps de funcionament de la xarxa

### [Còpia de seguretat i restauració (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) {#còpia-de-seguretat-i-restauració}
- Importància de la còpia de seguretat i de la restauració dels dispositius de xarxa
- Còpia de seguretat i restauració de l'estat i de la configuració del dispositiu
- Comprensió dels diferents llocs de recuperació: fred, tebi, calent i núvol
- Implementació de mecanismes de redundància i d'alta disponibilitat (HA)
- MTTR, MTBF, RTO i RPO en les operacions de xarxa

## Domini 4: Seguretat de xarxa (14%)

{{< figure src="network-security-administration.webp" alt="Una imatge que il·lustra un administrador de xarxa configurant un tallafoc de xarxa, implementant llistes de control d'accés (ACL) i gestionant actualitzacions de pedaços i de firmware als dispositius de xarxa. L'administrador treballa amb diligència per millorar la seguretat de la xarxa i protegir-la de vulnerabilitats." caption="Reforçar la seguretat de la xarxa: la vigilància de l'administrador en acció." >}}

### [Tècniques d'enduriment de la xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) {#tècniques-d}
- Introducció a l'enduriment de la xarxa
- Bones pràctiques per a l'enduriment de la xarxa
- Protecció d'SNMP (Protocol simple de gestió de xarxa)
- Implementació de Router Advertisement (RA) Guard
- Configuració de la seguretat de port i de la inspecció dinàmica d'ARP
- Limitació del trànsit del pla de control i VLAN privades

### [Seguretat física i la seva importància (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) {#seguretat-física-i-la-seva-importància}
- Comprensió de la importància de la seguretat física
- Implementació de bones pràctiques per a la seguretat física
- Protecció dels ports de commutador i desactivació dels serveis innecessaris
- Canvi de les contrasenyes per defecte i aplicació de la complexitat de contrasenya
- Implementació de DHCP snooping i canvi de la VLAN per defecte

### [Actualitzacions i gestió del microprogramari (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) {#gestió-de-pedaços-i-de-firmware}
- Importància de la gestió de pedaços i de firmware en la seguretat de xarxa
- Bones pràctiques per gestionar pedaços i actualitzacions de firmware
- Configuració de llistes de control d'accés i d'accés basat en rols
- Comprensió de les regles de tallafoc i de la denegació implícita i explícita
- Consideracions i bones pràctiques de seguretat sense fils

### [Seguretat sense fils i accés IoT](/network-plus/network-plus-course-wireless-security-iot-access/) {#seguretat-sense-fils-i-accés-iot}
- Implementació del filtratge MAC i d'una ubicació adequada de les antenes
- Configuració de nivells de potència adequats per a les xarxes sense fils
- Configuració de l'aïllament de clients sense fils i de l'aïllament de la xarxa de convidats
- Comprensió de les claus precompartides (PSK) i d'EAP (Protocol d'autenticació extensible)
- Exploració del geofencing i del portal captiu per millorar la seguretat sense fils
- Consideracions per a l'accés IoT i per protegir els dispositius IoT

### [Mètodes de detecció i de prevenció (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) {#mètodes-de-detecció-i-de-prevenció}
- Exploració de diversos mètodes de detecció per a la seguretat de xarxa
- Implementació de detecció per càmera i de detecció de moviment
- Ús d'etiquetes d'actius i de mecanismes de detecció de manipulació
- Formació dels empleats i el seu paper en la prevenció
- Implementació de maquinari de control d'accés com lectors de targetes i biometria
- Importància de tancar amb clau els racks, els armaris i els vestíbuls de control d'accés

### [Eliminació i sanejament d'actius (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) {#eliminació-i-sanejament-d}
- Bones pràctiques per a l'eliminació d'actius en la seguretat de xarxa
- Restabliment de fàbrica i esborrat de configuracions
- Sanejament dels dispositius abans de l'eliminació per garantir la seguretat de les dades
- Mètodes adequats per eliminar els actius de xarxa de manera segura


## Domini 5: Resolució de problemes de xarxa (24%)

{{< figure src="network-troubleshooting-technician.webp" alt="Una imatge que mostra un tècnic de xarxa fent servir eines de diagnòstic, com un comprovador de cables i un portàtil amb eines de programari de xarxa, per diagnosticar i resoldre problemes de connectivitat de xarxa. El tècnic està envoltat d'un rack de xarxa i de cables." caption="Resolució de problemes de xarxa en acció: el tècnic resol problemes de connectivitat." >}}

### [Metodologia de resolució de problemes de xarxa](/network-plus/network-troubleshooting-methodology/) {#metodologia-de-resolució-de-problemes-de-xarxa}

- Introducció a la resolució de problemes de xarxa
- Identificar el problema: recollir informació, preguntar als usuaris i determinar els símptomes
- Establir una teoria de la causa probable: considerar diversos enfocaments i fer servir el model OSI
- Provar la teoria per determinar la causa: confirmar o restablir les teories
- Establir un pla d'acció: resoldre el problema i identificar els efectes potencials
- Implementar la solució o escalar: arreglar el problema o escalar-lo si cal
- Verificar la funcionalitat completa del sistema: assegurar que el problema està resolt i implementar mesures preventives
- Documentar les troballes, les accions, els resultats i les lliçons apreses. Verifica que l’usuari completa l’operació original abans de tancar la incidència.
- [Planifica una reparació amb una reversió clara](/network-plus/network-troubleshooting-methodology/#plan-a-scoped-repair)

### [Resolució de problemes de connectivitat de cables (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) {#resolució-de-problemes-de-connectivitat-de-cables}
- Consideracions habituals sobre cables: rendiment, velocitat i distància
- Comprensió dels cables blindats i no blindats, dels cables de ple num i dels de muntant vertical
- Exploració d'aplicacions de cable: cables rollover i de consola, cables creuats i Power over Ethernet
- Resolució de problemes habituals de cable: atenuació, interferència, pinout incorrecte, ports defectuosos, circuit obert o curt i més
- Eines essencials per diagnosticar cables: alicates de crimpar, eina de punxar, generador de to, comprovador de cables i més

### [Eines de xarxa, recuperació i veïns d’enllaç](/network-plus/network-plus-course-network-software-tools-commands/) {#eines-i-comandes-de-programari-de-xarxa}
- Exploració d'eines essencials de programari de xarxa: analitzador de Wi-Fi, analitzador de protocols, provador de velocitat d'amplada de banda i més
- Comprensió d'eines de línia de comandes: ping, ipconfig/ifconfig/ip, nslookup/dig, traceroute/tracert i més
- Comandes bàsiques de plataformes de xarxa per diagnosticar: `show interface`, `show config`, `show route` i més. Comprova la sintaxi del sistema operatiu del dispositiu abans d’executar l’ordre.
- Consideracions en fer servir eines i comandes de programari de xarxa: revisió de la configuració del dispositiu, taules d'encaminament i més
[Verifica quin commutador hi ha connectat a l’enllaç ascendent](/network-plus/network-plus-course-network-software-tools-commands/#verify-uplink-neighbor)

### [Resolució de problemes generals de xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) {#resolució-de-problemes-generals-de-xarxa}
- Problemes habituals de xarxa: col·lisions, tempestes de difusió, adreces MAC i IP duplicades, encaminament asimètric i més
- Tècniques de resolució per a problemes concrets: bucles de commutació, bucles d'encaminament, problemes del servidor DHCP i més
- Consideracions de rendiment de xarxa i línies base
- Tractament de problemes relacionats amb la seguretat: paràmetres del tallafoc, serveis, ports i adreces bloquejats i més
- Exploració dels reptes de DNS, NTP, BYOD i de les funcions amb llicència

## Laboratori progressiu N10-009

Fes servir **Cisco Packet Tracer**, l'última versió estable que no sigui beta i que s'ofereix a través de Cisco Networking Academy. La línia base només fa servir dispositius integrats de Packet Tracer. No cal descarregar cap imatge d'IOS. Mantén el projecte aïllat de les xarxes de producció.

**Requisits previs:** un ordinador compatible amb la versió actual de Packet Tracer, un compte gratuït de Cisco Networking Academy i permís per instal·lar programari i desar fitxers de projecte.

**Temps:** preveu de 20 a 30 hores per als 29 punts de control i 3 hores per a la prova final pràctica.

### Topologia

```text
Núvol d’Internet
     |
    R2
     |
    R1
     |
    SW1 ===== SW2 ---- SRV1
     |         | \
   PC-A      PC-B AP1 )) LAP1
                  AP2 )) IOT1
```

- **R1** encamina les VLAN del campus i es connecta amb R2 a través de `10.255.0.0/30`.
- **R2** representa la vora de la WAN. El seu loopback `198.51.100.1/32` representa un objectiu de prova extern.
- **SW1** i **SW2** fan servir dos enllaços per al treball posterior de VLAN, d'arbre d'expansió i d'agregació.
- **AP1** dona servei a l'SSID del personal a la VLAN 10. **AP2** dona servei a l'SSID d'IoT a la VLAN 40.
- **PC-A**, **PC-B**, **LAP1** i **IOT1** proporcionen els punts finals de prova.
- **SRV1** es connecta a SW2 a la VLAN 30 amb `10.10.30.10/24`. Proporciona els serveis compatibles de Packet Tracer a mesura que les lliçons els afegeixen.

### Pla d'adreçament

| Segment | Prefix IPv4 | Prefix de documentació IPv6 | Porta d'enllaç |
|---|---|---|---|
| **VLAN 10 Usuaris** | `10.10.10.0/24` | `2001:db8:10::/64` | `.1` i `::1` |
| **VLAN 20 Veu** | `10.10.20.0/24` | `2001:db8:20::/64` | `.1` i `::1` |
| **VLAN 30 Servidors** | `10.10.30.0/24` | `2001:db8:30::/64` | `.1` i `::1` |
| **VLAN 40 IoT** | `10.10.40.0/24` | `2001:db8:40::/64` | `.1` i `::1` |
| **VLAN 99 Gestió** | `10.10.99.0/24` | `2001:db8:99::/64` | `.1` i `::1` |
| **R1 a R2** | `10.255.0.0/30` | `2001:db8:255::/64` | R1 `.1`, R2 `.2` |

El bloc `2001:db8::/32` està reservat per a documentació. El laboratori el fa servir per evitar col·lisions amb assignacions IPv6 reals.

La configuració de partida verifica la connectivitat IPv4 fins a R2. Configura l’adreça IPv6 reservada per a l’enllaç de trànsit d’R2 a l’exercici opcional de [ruta de retorn IPv6 (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/#verify-an-ipv6-return-path-objectives-21-and-53), en una còpia separada del projecte.

### Obtenir Packet Tracer legalment

1. Crea un compte de Cisco Networking Academy o fes servir un de existent.
2. Inscriu-te al curs gratuït [Curs d’iniciació a Cisco Packet Tracer](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000) de Cisco.
3. Descarrega l'instal·lador estable més recent que no sigui beta des del curs. No facis servir cap mirall, instal·lador compartit ni imatge d'IOS de tercers.
4. Instal·la el paquet per al teu sistema operatiu, accepta la llicència de Cisco i inicia la sessió.
5. Obre **Help > About**. Registra la versió a `00-environment.md`.

### Inventari de dispositius

Afegeix aquests dispositius integrats:

| Nom al laboratori | Dispositiu de Packet Tracer | Quantitat |
|---|---|---:|
| **R1, R2** | Encaminador 2911 | 2 |
| **SW1, SW2** | Commutador 2960 | 2 |
| **SRV1** | Server-PT | 1 |
| **PC-A, PC-B** | PC-PT | 2 |
| **LAP1** | Laptop-PT | 1 |
| **AP1, AP2** | AccessPoint-PT | 2 |
| **IOT1** | Qualsevol dispositiu final IoT sense fils | 1 |

### Mapa exacte de ports

| Port del dispositiu | Port connectat | Funció |
|---|---|---|
| **R1 G0/0** | R2 G0/0 | Trànsit encaminat |
| **R1 G0/1** | SW1 G0/1 | Enllaç troncal 802.1Q del campus |
| **SW1 G0/2** | SW2 G0/1 | Enllaç troncal 802.1Q entre commutadors |
| **SW1 F0/1** | PC-A F0 | Accés a la VLAN 10 |
| **SW2 F0/1** | SRV1 F0 | Accés a la VLAN 30 |
| **SW2 F0/2** | PC-B F0 | Accés a la VLAN 10 |
| **SW2 F0/3** | AP1 Port 0 | Accés del personal a la VLAN 10 |
| **SW2 F0/4** | AP2 Port 0 | Accés d'IoT a la VLAN 40 |
| **LAP1 Wireless0** | Ràdio d'AP1 | Sense fils del personal |
| **IOT1 wireless** | Ràdio d'AP2 | Sense fils d'IoT |

Fes servir enllaços de coure directes per a totes les connexions per cable. Packet Tracer gestiona el creuament dependent del medi Ethernet en aquests models de dispositiu.

### Configuració base de l'encaminador

Introdueix aquesta configuració a R1:

```console
enable
configure terminal
hostname R1
no ip domain-lookup
ipv6 unicast-routing
interface g0/0
 description Transit_to_R2
 ip address 10.255.0.1 255.255.255.252
 ipv6 address 2001:db8:255::1/64
 no shutdown
interface g0/1
 no shutdown
interface g0/1.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
 ipv6 address 2001:db8:10::1/64
interface g0/1.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
 ipv6 address 2001:db8:20::1/64
interface g0/1.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ipv6 address 2001:db8:30::1/64
interface g0/1.40
 encapsulation dot1Q 40
 ip address 10.10.40.1 255.255.255.0
 ipv6 address 2001:db8:40::1/64
interface g0/1.99
 encapsulation dot1Q 99
 ip address 10.10.99.1 255.255.255.0
 ipv6 address 2001:db8:99::1/64
ip route 0.0.0.0 0.0.0.0 10.255.0.2
end
copy running-config startup-config
```

Introdueix aquesta configuració a R2:

```console
enable
configure terminal
hostname R2
no ip domain-lookup
interface g0/0
 description Transit_to_R1
 ip address 10.255.0.2 255.255.255.252
 no shutdown
interface loopback0
 ip address 198.51.100.1 255.255.255.255
ip route 10.10.0.0 255.255.0.0 10.255.0.1
end
copy running-config startup-config
```

### Configuració base del commutador

Introdueix aquest bloc compartit als dos commutadors:

```console
enable
configure terminal
vlan 10
 name USERS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name IOT
vlan 99
 name MANAGEMENT
end
```

A SW1, introdueix:

```console
configure terminal
hostname SW1
interface g0/1
 description Trunk_to_R1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface g0/2
 description Trunk_to_SW2
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description PC-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.11 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

A SW2, introdueix:

```console
configure terminal
hostname SW2
interface g0/1
 description Trunk_to_SW1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description SRV1
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
interface f0/2
 description PC-B
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/3
 description AP1_STAFF
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/4
 description AP2_IOT
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.12 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

### Configuració dels punts finals

Fes servir **Desktop > IP Configuration** a cada punt final:

| Punt final | Adreça IPv4 | Màscara | Porta d'enllaç | DNS |
|---|---|---|---|---|
| **PC-A** | `10.10.10.10` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **PC-B** | `10.10.10.20` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **SRV1** | `10.10.30.10` | `255.255.255.0` | `10.10.30.1` | `10.10.30.10` |

Obre la pestanya **Config** de cada punt d'accés. Dona a AP1 l'SSID `LAB-STAFF` i a AP2 l'SSID `LAB-IOT`. Selecciona WPA2-PSK quan estigui disponible. Crea una clau només per al laboratori i mantén-la fora de les captures de pantalla que lliuris. Uneix LAP1 a AP1 i IOT1 a AP2. Assigna a LAP1 `10.10.10.30/24` i a IOT1 `10.10.40.30/24` amb les portes d'enllaç de les seves VLAN.

### Verificació de la línia base

Executa:

```console
R1# show ip interface brief
R1# show ip route
SW1# show vlan brief
SW1# show interfaces trunk
SW2# show mac address-table dynamic
PC-A> ping 10.10.10.1
PC-A> ping 10.10.30.10
PC-A> tracert 198.51.100.1
```

Fets esperats:

- R1 G0/0 i G0/1 mostren `up/up`.
- R1 llista rutes connectades per a les cinc VLAN i per a `10.255.0.0/30`.
- SW1 i SW2 llisten les VLAN 10, 20, 30, 40 i 99.
- Els enllaços troncals permeten les cinc VLAN.
- PC-A arriba a la seva porta d'enllaç, a SRV1 i al loopback de R2.
- El traçat cap a `198.51.100.1` passa per `10.10.10.1` i `10.255.0.2`.

Desa el fitxer com a `network-plus-n10-009-baseline.pkt`. Després desa una segona còpia per a cada punt de control. No editís el fitxer de línia base.

### Límits de Packet Tracer i ruta d'evidència subministrada

Packet Tracer no reprodueix totes les tecnologies del N10-009. Fes servir el treball en directe amb Packet Tracer només quan el dispositiu triat admeti la comanda o el servei. Per a la resta, fes servir l'evidència de mostra ja emplenada de la lliçó corresponent.

| Tema | Ruta del curs |
|---|---|
| **Mapes de cables, nivells òptics, OTDR, pressupostos de PoE** | Analitza l'evidència de capa física subministrada. No afirmis haver fet cap mesura simulada. |
| **Temperatura, humitat, aigua, energia i NetFlow** | Analitza les mostres i els llindars subministrats en format CSV. |
| **LTE, 5G, estudis reals de RF** | Analitza les dades de ràdio i d'estudi del lloc subministrades. |
| **IAM al núvol, facturació, connectivitat directa** | Fes servir el disseny local en paper i el fitxer de política de rutes subministrat. No cal cap compte de núvol ni cap càrrec. |
| **SNMPv3, NTS, PTP, syslog TLS, RADIUS avançat** | Fes servir les transcripcions de comandes i les mostres d'esdeveniments subministrades quan Packet Tracer no inclogui la funció. |
| **VRRP, balancejadors de càrrega, clústers, energia, llocs de recuperació** | Fes servir el registre de dominis de fallada subministrat. Executa només la commutació per error d'enllaç i de ruta a Packet Tracer. |
| **Accés físic, càmeres, insígnies, eliminació, fallada de firmware** | Fes servir registres ficticis. No tractis l'eliminació d'un projecte com a control físic ni com a sanejament de suports. |

### Preparació de la línia base

1. Construeix l'inventari exacte de dispositius i el mapa de ports.
2. Aplica les configuracions dels encaminadors i dels commutadors.
3. Aplica els paràmetres dels punts finals i de la xarxa sense fils.
4. Executa totes les comandes de verificació de la línia base.
5. Corregeix qualsevol discrepància abans de començar el punt de control 1.
6. Desa la línia base de només lectura i exporta les configuracions dels dispositius.

**Evidència esperada de la línia base:** cada punt final arriba a la seva porta d'enllaç. PC-A arriba a SRV1. R1 arriba a R2 a `10.255.0.2`. La taula MAC del commutador llista cada punt final connectat al port d'accés esperat.

**Artefacte de la línia base:** desa `00-topology.png`, `00-address-plan.md`, `00-connectivity.txt` i les configuracions exportades. Registra el nom i la versió del simulador.

### Regles dels punts de control

Cada lliçó produeix un artefacte numerat. Cada artefacte ha d'incloure:

- **Registre de canvis** amb el propòsit, els dispositius afectats, el risc i el pas de reversió
- **Evidència prèvia** d'una comanda, una captura, un diagrama, un comptador o un registre
- **Evidència de la fallada** de la fallada controlada assignada
- **Evidència de recuperació** després de retirar la fallada
- **Declaració de neteja** que anomeni la instantània restaurada o el canvi aprovat que es conserva

Un punt de control es considera superat quan l'evidència esperada coincideix, la fallada es diagnostica a partir de l'evidència, el servei torna després de la neteja i existeix l'artefacte anomenat.

## Prova final pràctica

Parteix d'una còpia de `network-plus-n10-009-baseline.pkt`. Fes servir aquestes tres fallades fixes perquè l'alumne no necessiti cap company:

1. A SW2, introdueix `interface g0/1` i `switchport trunk allowed vlan 10,20,40,99`.
2. A PC-A, obre **Desktop > IP Configuration** i substitueix la porta d'enllaç per defecte per `10.10.10.254`.
3. A R2, elimina `ip route 10.10.0.0 255.255.0.0 10.255.0.1` i afegeix `ip route 10.10.0.0 255.255.0.0 Null0`.

Aplica una fallada alhora sense llegir els passos de reparació que hi ha a continuació. Desa cada còpia amb la fallada. Diagnostica-la i repara-la amb el mètode del curs.

1. Obre un tiquet i registra l'abast, els usuaris afectats, els límits de seguretat i l'hora d'inici.
2. Dibuixa el camí esperat dels paquets.
3. Recull evidència d'interfícies, VLAN, rutes, adreces, resolució de noms i serveis.
4. Ordena com a mínim dues teories. Prova primer la teoria menys invasiva.
5. Repara cada causa confirmada mitjançant un registre de canvis escrit.
6. Verifica el trànsit d'usuaris, el trànsit de gestió, els registres, l'hora i el monitoratge després de la reparació.
7. Restaura la instantània neta i repeteix les proves bàsiques de connectivitat.

**Lliura:** `final-ticket.md`, `final-topology.png`, `final-before.txt`, `final-captures.pcapng`, `final-changes.md`, `final-after.txt` i `final-configs/`.

**Diagnòstics esperats:** la fallada 1 aïlla SRV1 mentre el trànsit de la VLAN 10 encara creua l'enllaç troncal. La fallada 2 atura PC-A més enllà de la seva subxarxa local. La fallada 3 permet que el trànsit surti de R1 però trenca el camí de retorn des de R2.

**Comprovació de la reparació:** restaura la llista permesa de SW2 a `10,20,30,40,99`, la porta d'enllaç de PC-A a `10.10.10.1`, elimina la ruta Null0 de R2 i restaura `ip route 10.10.0.0 255.255.0.0 10.255.0.1`. Repeteix les comandes de la línia base i compara la sortida amb `00-connectivity.txt`.

**Criteri de superació:** identifica les tres fallades, evita canvis no relacionats, conserva l'evidència d'abans i de després, restaura tots els serveis requerits, explica el camí de cada paquet i torna a l'estat exacte de la línia base.

### Prova final pràctica amb evidències proporcionades

Tria aquesta **via d’anàlisi de registres** per a la prova de tres fallades si no disposes d’un simulador o d’una captura de paquets. Cada fila representa una prova independent que parteix de l’estat de referència sense errors. PC-A i PC-B fan servir la VLAN 10. SRV1 utilitza la VLAN 30 i la interfície de bucle local pertany a R2. Aplica els objectius 2.1, 2.2, 5.1, 5.3 i 5.5. Abans de consultar els diagnòstics esperats de més amunt, anota una fallada probable, una hipòtesi alternativa i una comprovació per a cada fila.

| Prova | Observacions durant la fallada |
|---|---|
| **A** | PC-A arriba a PC-B i a la seva porta d’enllaç, però no a SRV1. L’enllaç troncal de SW1 permet la VLAN 30. La llista de VLAN permeses de l’enllaç troncal de SW2 inclou les VLAN 10, 20, 40 i 99. El port d’accés de SRV1 està actiu a la VLAN 30. |
| **B** | PC-A arriba a PC-B i a la porta d’enllaç de referència per adreça. La porta d’enllaç configurada a PC-A difereix de la de referència. Al segment local hi ha sol·licituds ARP sense resposta per a la porta d’enllaç configurada. PC-A no arriba a SRV1 per adreça, però PC-B sí. |
| **C** | PC-A arriba a SRV1 i R1 arriba a la interfície de bucle local de R2. R2 registra una sol·licitud d’eco de PC-A. La ruta que R2 selecciona per a PC-A és la ruta agregada a través de `Null0`. PC-A no rep cap resposta. |

**Compara les evidències.** A apunta a una restricció de l’enllaç troncal, tot i que la VLAN 10 hi circula. B apunta a una porta d’enllaç incorrecta a PC-A, tot i que l’equip arriba a l’encaminador correcte dins del segment local. C demostra que la sol·licitud ha arribat a R2. La ruta de retorn seleccionada descarta la resposta, fet que exclou la manca de camí d’anada en aquesta prova.

**Verifica cada reparació.** A la prova A, espera trobar la VLAN 30 en totes dues llistes i obtenir resultats satisfactoris des de PC-A i PC-B fins a SRV1. A B, la porta d’enllaç configurada ha de coincidir amb la de referència i PC-A ha d’arribar a SRV1 per adreça. A C, R2 ha de triar la interfície de trànsit de R1 com a salt següent cap a PC-A i PC-A ha de rebre una resposta de la interfície de bucle local. L’èxit de la prova per adreça confirma que la destinació és accessible. Si l’accés al servei pel nom encara falla, comprova el DNS i el servei per separat.

**Lliura les evidències dels registres.** Si no exportes cap captura, utilitza **`final-packet-evidence.txt`** en lloc de **`final-captures.pcapng`**. Marca cada fragment amb `supplied` si te l’han proporcionat o amb `observed` si l’has observat directament. Anota el punt de recollida, la direcció, el resultat i els límits de les conclusions. Si només utilitzes les dades proporcionades, dibuixa la topologia i documenta els resultats i les configuracions que esperes després de la reparació. Per superar l’exercici, explica les tres fallades i escriu les comprovacions previstes per a cada reparació. Marca la restauració del servei i la neteja de les instantànies com a pendents de prova fins que les observis al simulador.

## Abast actual de l'examen

La llista oficial d'objectius del N10-009 inclou cinc dominis: Conceptes de xarxa amb un 23%, Implementació de xarxa amb un 20%, Operacions de xarxa amb un 19%, Seguretat de xarxa amb un 14% i Resolució de problemes de xarxa amb un 24%. Consulta el document de l'organització emissora abans de reservar un examen.

- [Objectius de l'examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectius vigents de CompTIA Network+ N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Prefix de documentació IPv6, RFC 3849](https://www.rfc-editor.org/rfc/rfc3849)

## Cobertura dels objectius numerats del N10-009

Consulta aquesta taula juntament amb el PDF de la versió 6.0 a «Abast actual de l'examen». Cada enllaç porta a una lliçó sobre el tema numerat. Revisa els subtemes al PDF i anota quins exemples queden fora de l’abast del simulador.

| Objectiu | Lliçons i continguts |
|---|---|
| 1.1 Model de referència OSI | [Introducció als fonaments de xarxes](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) |
| 1.2 Dispositius, aplicacions i funcions | [Introducció als dispositius de xarxa (en anglès)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/), [Serveis de xarxa, opcions de connectivitat i arquitectura](/network-plus/network-services-connectivity-options-architecture/), [Gestió de l'amplada de banda i QoS (en anglès)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) |
| 1.3 Conceptes i connectivitat al núvol | [Conceptes de computació en núvol i d'infraestructura (en anglès)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Serveis de xarxa, opcions de connectivitat i arquitectura](/network-plus/network-services-connectivity-options-architecture/) |
| 1.4 Ports, protocols, serveis i tipus de trànsit | [Ports, protocols i serveis de xarxa (en anglès)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) |
| 1.5 Mitjans de transmissió i transceptors | [Cables, connectors i adreçament IP (en anglès)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/), [Resolució de problemes de connectivitat de cables (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |
| 1.6 Topologies, arquitectures i tipus de xarxa | [Introducció als fonaments de xarxes](/network-plus/networking-fundamentals-osi-model-topologies-network-types/), [Serveis de xarxa, opcions de connectivitat i arquitectura](/network-plus/network-services-connectivity-options-architecture/) |
| 1.7 Adreçament de xarxa IPv4 | [Cables, connectors i adreçament IP (en anglès)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 1.8 Entorns de xarxa moderns | [Conceptes de computació en núvol i d'infraestructura (en anglès)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Serveis de xarxa, opcions de connectivitat i arquitectura](/network-plus/network-services-connectivity-options-architecture/), [Tècniques d'enduriment de la xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 2.1 Tecnologies d’encaminament | [Tecnologies i conceptes d'encaminament](/network-plus/routing-technologies-concepts/) |
| 2.2 Tecnologies i funcions de commutació | [Característiques i configuracions de la commutació Ethernet (en anglès)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) |
| 2.3 Dispositius i tecnologies sense fil | [Estàndards i tecnologies sense fils](/network-plus/network-plus-course-wireless-standards-technologies/), [Seguretat sense fils i accés IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 2.4 Instal·lacions físiques | [Factors ambientals i sensors (en anglès)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/), [Seguretat física i la seva importància (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 3.1 Processos i procediments de l’organització | [Plans, procediments i polítiques (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/), [Documentació i polítiques (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/), [Gestió de pedaços i de firmware (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) |
| 3.2 Tecnologies de monitoratge de xarxes | [Monitoratge i gestió del rendiment (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Registres de xarxa i enregistrament (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/), [Eines i comandes de programari de xarxa](/network-plus/network-plus-course-network-software-tools-commands/) |
| 3.3 Conceptes de recuperació davant de desastres | [Disponibilitat i resiliència de la xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/), [Còpia de seguretat i restauració (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) |
| 3.4 Serveis de xarxa IPv4 i IPv6 | [Serveis de xarxa, opcions de connectivitat i arquitectura](/network-plus/network-services-connectivity-options-architecture/), [Protocol de resolució d'adreces (ARP) i Protocol de descobriment de veïns](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/), [Cables, connectors i adreçament IP (en anglès)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 3.5 Mètodes d’accés i gestió de xarxes | [Tècniques d'enduriment de la xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Seguretat sense fils i accés IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Eines i comandes de programari de xarxa](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Conceptes bàsics de seguretat de xarxa | [Tècniques d'enduriment de la xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Seguretat física i la seva importància (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 4.2 Atacs de xarxa i impacte | [Seguretat sense fils i accés IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Tècniques d'enduriment de la xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Resolució de problemes generals de xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 4.3 Funcions de seguretat i defenses de xarxa | [Tècniques d'enduriment de la xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Gestió de pedaços i de firmware (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/), [Seguretat sense fils i accés IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 5.1 Metodologia de resolució de problemes | [Metodologia de resolució de problemes de xarxa](/network-plus/network-troubleshooting-methodology/) |
| 5.2 Problemes de cablejat i interfícies físiques | [Resolució de problemes de connectivitat de cables (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/), [Eines i comandes de programari de xarxa](/network-plus/network-plus-course-network-software-tools-commands/) |
| 5.3 Problemes de serveis de xarxa | [Serveis de xarxa, opcions de connectivitat i arquitectura](/network-plus/network-services-connectivity-options-architecture/), [Resolució de problemes generals de xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.4 Problemes de rendiment | [Monitoratge i gestió del rendiment (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Resolució de problemes generals de xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.5 Eines o protocols adequats | [Eines i comandes de programari de xarxa](/network-plus/network-plus-course-network-software-tools-commands/), [Metodologia de resolució de problemes de xarxa](/network-plus/network-troubleshooting-methodology/) |

### Correspondències addicionals dels subtemes de la versió 6.0

Consulta també aquestes lliçons quan revisis els punts indicats al document oficial de la versió 6.0.

| Punt de l’objectiu | Lliçons de referència |
|---|---|
| 3.2 Duplicació de ports i versions de SNMP | [Característiques i configuracions de la commutació Ethernet (en anglès)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/), [Tècniques d'enduriment de la xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 3.5 VPN sense client, de túnel dividit i de túnel complet, servidors de salt i gestió dins o fora de banda | [Serveis de xarxa, opcions de connectivitat i arquitectura](/network-plus/network-services-connectivity-options-architecture/), [Eines i comandes de programari de xarxa](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Sistemes esquer i ubicació de les dades | [Mètodes de detecció i de prevenció (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Documentació i polítiques (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) |
| 4.2 Salt entre VLAN, cerca d’informació a les escombraries i observació per damunt de l’espatlla | [Mètodes de detecció i de prevenció (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Seguretat física i la seva importància (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 5.4 Itinerància sense fil | [Estàndards i tecnologies sense fils](/network-plus/network-plus-course-wireless-standards-technologies/) |
| 5.5 Generador de tons i localitzador visual d’avaries | [Resolució de problemes de connectivitat de cables (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |

## Abast de l’examen de pràctica

El banc de Network+ enllaçat conté 68 preguntes. Les lliçons i les taules d’aquesta pàgina tracten més temes. El banc tot sol no demostra la cobertura de tots els objectius del N10-009. Fes servir els objectius oficials com a llista de control i anota un exemple resolt o una decisió de diagnòstic per cada tema que marquis com a estudiat.
