---
title: "CompTIA Network+ N10-009: traça de paquets OSI i verificació de túnels"
date: 2023-07-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Segueix paquets per VLAN i xarxes virtuals. Comprova la transmissió GRE i la protecció IPsec per al N10-009."
genre: ["CompTIA Network+", "N10-009", "Xarxes informàtiques", "Curs de certificació"]
tags: ["CompTIA Network+", "N10-009", "Seguiment de paquets OSI i disseny de xarxa", "Laboratori de xarxa", "Diagnòstic de xarxes", "Preparació de l’examen"]
cover: "/img/cover/A_symbolic_illustration_of_interconnected_nodes.webp"
coverAlt: "Il·lustració d’un conjunt de nodes connectats."
coverCaption: "Nodes interconnectats en una xarxa."
---

[Torna al curs de Network+](/network-plus-start)

Els **fonaments de xarxa** expliquen com arriba una pàgina al navegador. Segueix les dades amb el **model OSI** i l’**encapsulació**. Compara després diferents **topologies de xarxa** i l’efecte d’una avaria.

## Model OSI i encapsulació

El **model OSI (interconnexió de sistemes oberts)** organitza les funcions de la comunicació en set capes. Cada capa ofereix serveis a la superior i aprofita els de la inferior. Fes servir el model per decidir quina prova cal buscar en cada fase.

### Capes del model OSI

{{< youtube id="G7aVKgGUe9c" >}}

1. **Capa 1: física**. Transmet bits amb senyals per cables de coure, fibra òptica o enllaços sense fil.

2. **Capa 2: enllaç de dades**. Transporta trames entre interfícies d’un mateix enllaç. Un receptor Ethernet comprova la seqüència FCS i descarta les trames que fallen la comprovació.

3. **Capa 3: xarxa**. Encamina paquets entre xarxes. Treballa amb l’**adreçament IP**, l’**encaminament de paquets** i el **control de la congestió**.

4. **Capa 4: transport**. Porta dades entre extrems d’aplicacions. TCP empra confirmacions i retransmissions per lliurar les dades en ordre. UDP envia datagrames sense garantir-ne el lliurament. [RFC 768](https://www.rfc-editor.org/rfc/rfc768)

5. **Capa 5: sessió**. Estableix, manté i tanca les sessions. Inclou el **control del diàleg** i la **sincronització**.

6. **Capa 6: presentació**. Tracta la **sintaxi** i la **semàntica** de les dades. Inclou **xifratge**, **compressió** i **formatació** per facilitar-ne la interpretació.

7. **Capa 7: aplicació**. Ofereix serveis de comunicació per a **correu electrònic**, **transferència de fitxers**, **navegació web** i **accés remot**.

### Encapsulació i desencapsulació en el model OSI

{{< youtube id="_fPzeQ9PHhA" >}}

L’encapsulació afegeix capçaleres i, quan correspon, camps al final de les dades. La desencapsulació llegeix aquests camps i extreu el contingut per lliurar-lo a la capa següent.

Fixa’t en els elements de cada unitat de dades:

- **Capçalera Ethernet**. Conté les adreces MAC d’origen i destinació i un camp de tipus o llargada. La seqüència de comprovació es troba al final de la trama.

- **Capçalera del protocol d’Internet (IP)**. Conté les adreces IP d’origen i destinació. En IPv4, hi ha camps d’identificació i temps de vida (TTL).

- **Capçaleres TCP i UDP**. Totes dues inclouen ports i suma de verificació. TCP conté un número de seqüència. UDP conté la llargada.

- **Indicadors TCP**. Identifiquen accions com l’inici d’una connexió, la confirmació de dades i el tancament.

- **Càrrega útil**. És el contingut transportat, com ara un fragment d’una pàgina web, un correu o un fitxer multimèdia.

- **Unitat màxima de transmissió (MTU)**. Limita la mida del paquet que es pot transmetre per un enllaç sense fragmentació.

## Topologies de xarxa i característiques

{{< youtube id="zbqrNg4C98U" >}}

La topologia descriu com s’ordenen els dispositius i com s’interconnecten físicament o lògicament. Compara costos, tolerància a avaries i capacitat de creixement.

### Malla

En una **malla completa**, cada node té un enllaç directe amb tots els altres. En una **malla parcial**, només alguns parells tenen enllaços directes. Les rutes redundants milloren la disponibilitat i comporten més configuració. Dibuixa els enllaços per comprovar què passa quan en falla un.

### Estrella i estructura radial

En una **estrella**, els dispositius es connecten a un punt central, com ara un commutador. La gestió és senzilla, però l’avaria del punt central afecta tots els enllaços que en depenen.

### Bus

En una **topologia de bus**, els dispositius comparteixen un únic medi. Els nodes reben el senyal i processen les trames adreçades a cadascun. Té un cost baix i presenta límits de càrrega i creixement.

### Anell

En un **anell**, cada node es connecta als seus veïns i l’últim es torna a connectar amb el primer. En un anell simple, el trànsit pot circular en un sentit. La fallada d’un dispositiu interromp el camí si manca una alternativa.

### Topologia híbrida

Una **topologia híbrida** combina més d’un disseny. Per exemple, un anell uneix els commutadors d’accés i els equips finals formen estrelles al seu voltant.

## Tipus de xarxa i característiques

{{< youtube id="6a-roIeJ_a4" >}}

Classifica una xarxa segons l’abast, la funció i la manera com es comparteixen els recursos.

### Xarxa d’igual a igual (P2P)

En una **xarxa d’igual a igual (P2P)**, els dispositius es comuniquen entre ells sense dependre d’un servidor central. Aquest model s’aplica a alguns sistemes distribuïts i usos compartits de fitxers.

### Xarxa client-servidor

En una **xarxa client-servidor**, els clients demanen recursos i els servidors els proporcionen. El model ajuda a centralitzar serveis i controlar-ne l’accés.

### Xarxa d’àrea local (LAN)

Una **xarxa d’àrea local (LAN)** connecta equips en un espai limitat, com un habitatge o un edifici. Permet compartir fitxers i impressores.

### Xarxa d’àrea metropolitana (MAN)

Una **xarxa d’àrea metropolitana (MAN)** interconnecta xarxes locals dins d’una ciutat o una regió metropolitana, per exemple les de diverses seus.

### Xarxa d’àrea extensa (WAN)

Una **xarxa d’àrea extensa (WAN)** interconnecta xarxes allunyades en diferents regions o països. Pot emprar línies llogades, satèl·lits o enllaços òptics.

### Xarxa d’àrea local sense fil (WLAN)

Una **xarxa local sense fil (WLAN)** connecta dispositius per ràdio dins d’una àrea limitada. Les xarxes Wi-Fi d’habitatges i oficines en són exemples.

### Xarxa d’àrea personal (PAN)

Una **xarxa d’àrea personal (PAN)** cobreix l’entorn d’una persona, per exemple per connectar el mòbil amb accessoris o dispositius de vestir.

### Xarxa de campus (CAN)

Una **xarxa de campus (CAN)** interconnecta els edificis i espais d’una universitat o d’un recinte empresarial.

### Xarxa d’àrea d’emmagatzematge (SAN)

Una **xarxa d’àrea d’emmagatzematge (SAN)** enllaça servidors amb sistemes d’emmagatzematge compartits, com grups de discos.

### Xarxa d’àrea extensa definida per programari (SD-WAN)

Una **SD-WAN** facilita la gestió d’enllaços de llarga distància. Les polítiques centralitzades separen la selecció de camins dels medis que els transporten.

### Commutació d’etiquetes multiprotocol (MPLS)

La **commutació d’etiquetes multiprotocol (MPLS)** encamina trànsit mitjançant etiquetes. Els operadors la fan servir per dirigir paquets i oferir serveis. Protegeix la confidencialitat i la integritat amb una capa de xifratge quan calgui.

### Encapsulació d’encaminament genèrica multipunt (mGRE)

L’**mGRE** encapsula paquets i permet que una interfície de túnel serveixi diversos punts remots. Afegeix protecció criptogràfica quan la xarxa privada ho requereixi.

### Comprova què protegeix un túnel GRE (objectius 1.4 i 1.8) {#verify-gre-forwarding-and-ipsec-protection}

En un registre del laboratori, la seu arriba al concentrador per la xarxa subjacent. El concentrador desencapsula un paquet GRE de prova i el reenvia a la subxarxa de proves. Les dues passarel·les indiquen que el trànsit no té cap associació de seguretat IPsec, tot i que la política exigeix xifratge.

Registra el reenviament correcte del paquet de prova. El requisit de xifratge queda pendent. Després del canvi aprovat, comprova que l’associació corresponent aplica xifratge, revisa els selectors de trànsit i compara els comptadors de paquets protegits amb la mateixa prova. GRE aporta encapsulació. El xifratge requereix un mecanisme separat.

[Capçalera GRE i càrrega útil](https://www.rfc-editor.org/rfc/rfc2784.html#section-2) · [Associacions de seguretat IPsec](https://www.rfc-editor.org/rfc/rfc4301.html#section-4.1)

## Conceptes de xarxa virtual

{{< youtube id="A29g5-Os-u8" >}}

La virtualització implementa en programari funcions i equips de xarxa.

### Commutador virtual (vSwitch)

Un **commutador virtual (vSwitch)** commuta trames dins d’un entorn virtual. Pot connectar màquines virtuals entre elles o amb la xarxa física.

### Interfície de xarxa virtual (vNIC)

Una **interfície de xarxa virtual (vNIC)** és l’adaptador que veu la màquina virtual. Normalment l’enllaça amb un commutador virtual.

### Virtualització de funcions de xarxa (NFV)

La **virtualització de funcions de xarxa (NFV)** executa encaminadors, tallafocs o equilibradors de càrrega com a programari en servidors d’ús general. Compara requisits operatius i de rendiment amb els dels equips dedicats.

### Hipervisor

Un **hipervisor** assigna recursos i administra màquines virtuals. L’abstracció del maquinari permet que diverses màquines comparteixin un servidor físic.

### Localitza una assignació de VLAN incorrecta en un commutador virtual {#find-virtual-switch-vlan-mismatch}

Resol aquest cas amb els registres facilitats, sense simulador. El commutador virtual del laboratori no té enllaç físic de pujada. Dues màquines virtuals a `VLAN 20` es comuniquen. Una tercera, a la mateixa subxarxa IPv4, es connecta a `VLAN 30` i no les pot contactar. El laboratori no encamina trànsit entre aquestes VLAN.

Compara la connexió de la interfície virtual de la tercera màquina amb l’assignació aprovada a `VLAN 20`. Després d’una correcció aprovada, comprova la comunicació entre les màquines previstes. Confirma que una altra màquina a `VLAN 30` continua aïllada. En aquest laboratori, el camí dins del mateix amfitrió funciona sense enllaç físic. [Guia del NIST sobre segmentació de xarxes virtuals](https://csrc.nist.gov/pubs/sp/800/125/b/final)

## Connexions dels operadors

{{< youtube id="M2cJtZXJrpE" >}}

Compara les tecnologies amb què els operadors proporcionen accés. Revisa la cobertura i les condicions del servei al lloc d’instal·lació.

### Satèl·lit

Els **enllaços per satèl·lit** transmeten dades a grans distàncies. Són una alternativa en zones amb poques connexions terrestres.

### Línia digital d’abonat (DSL)

La **línia digital d’abonat (DSL)** dóna accés a Internet pel parell telefònic. La velocitat depèn del perfil i de l’estat de la línia.

### Cable coaxial

L’**accés per cable** aprofita la xarxa de televisió amb cable coaxial. La velocitat i la capacitat compartida depenen de l’oferta i del segment.

### Línia llogada

Una **línia llogada** proporciona un servei punt a punt entre ubicacions. Ofereix capacitat previsible. Xifra les dades sensibles abans d’enviar-les.

### Xarxa òptica metropolitana

Una **xarxa òptica metropolitana** connecta seus d’una àrea urbana mitjançant fibra. Ofereix capacitat alta i retard baix.

______

El **model OSI** ajuda a identificar funcions i proves. Les **topologies** permeten preveure l’efecte de les avaries. Els **tipus de xarxa**, les **funcions virtuals** i les **connexions d’operador** determinen quins serveis admet el disseny.

Referències
- [Model OSI, Cisco](https://learningnetwork.cisco.com/s/article/osi-model-reference-chart)
- [Com funciona Internet, Universitat de Stanford](https://web.stanford.edu/class/msande91si/www-spr04/readings/week1/InternetWhitepaper.htm)
- [Objectius vigents del N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)


## Objectius d’examen sobre topologia i direcció del trànsit

En un campus de tres capes, l’accés connecta els dispositius, la distribució agrega els enllaços i aplica polítiques, i el nucli ofereix trànsit ràpid. Un nucli col·lapsat agrupa distribució i nucli. En un disseny spine-leaf, cada leaf es connecta a tots els spines per fer previsibles els camins est-oest entre servidors. El trànsit nord-sud travessa el límit del centre de dades. Un esquema radial porta les sucursals a un punt central. Compara rutes, dominis de fallada i expansió.

### Segueix una petició pel model (objectius 1.1 i 1.6)

PC-A demana una pàgina a SRV1 a través de R1. Els dispositius formen una **estrella** al voltant de cada commutador d’accés. L’enllaç separat entre R1 i R2 és **punt a punt**. La petició al servidor local no necessita R2.

| Capa | Evidència que cal localitzar |
|---|---|
| Física i enllaç | Els senyals porten una trama Ethernet a la MAC de la passarel·la. La FCS és al **final de la trama**. R1 crea una trama nova per a l’altra xarxa. |
| Xarxa i transport | La IP de destinació continua sent la de SRV1. TCP té ports i números de seqüència. La capçalera UDP conté ports, llargada i suma de verificació. |
| Sessió, presentació i aplicació | La continuïtat d’una sessió, la codificació de text i una resposta HTTP són funcions diferents. Verifica cada funció més enllà de la connexió TCP. |

**Comprova el diagnòstic.** El navegador rep una resposta HTTP satisfactòria i mostra caràcters il·legibles. Compara la codificació declarada amb la real. El model ho situa a la capa de presentació encara que el programa faci la descodificació.

**Distingeix dues observacions (1.1).** Un commutador registra vuit errors FCS nous en recepció. Compara els comptadors dels dos extrems i revisa l’enllaç abans d’atribuir la causa. L’absència de número de seqüència és normal a la capçalera UDP. Si cal verificar l’ordre, revisa les dades de seqüència de l’aplicació.

## Passos següents

Continua amb [Cables, connectors i adreçament IP (en anglès)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) o torna al [curs de Network+](/network-plus-start/).

## Laboratori progressiu, etapa 02: OSI i xarxes modernes

Amplia la [topologia compartida del curs](/network-plus-start/#laboratori-progressiu-n10-009) en una còpia aïllada del simulador. Desa l’estat inicial com a `02-before`.

**Munta i comprova.** Prepara un diagrama, una configuració, una captura, un registre, una incidència o una prova sobre PDU, adreces MAC i IP, encapsulació, SD-WAN, VXLAN, aprovisionament automàtic, confiança zero, SASE, SSE, pila doble, túnels i NAT64. Associa cada decisió a un equip de la topologia i anota el resultat esperat i l’observat.

### Provoca una avaria i recupera el servei

Desactiva la connexió de SW1 a R1. Compara l’avaria en una estrella i en malles completa i parcial. Restableix l’enllaç.

### Lliurament i criteri de superació

Lliura **`02-networking-fundamentals-osi-model-topologies-network-types.md`** amb l’objectiu, els nodes afectats, el risc, la reversió, les proves abans i durant l’avaria i després de recuperar el servei, i la confirmació de neteja.

**Superat.** El document cobreix els temes, aporta proves del diagnòstic i confirma la recuperació i la neteja.

[Etapa anterior (en anglès)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) | [Etapa següent (en anglès)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/)

### Procediment repetible i exemple

Entra al **mode de simulació**. Envia una PDU simple de PC-A a SRV1 per generar una petició d’eco ICMP. Si falta resoldre l’adreça, pot aparèixer ARP primer. Repassa els esdeveniments d’entrada i sortida a R1. Les adreces MAC canvien mentre `10.10.10.10` i `10.10.30.10` continuen als extrems IPv4. El TTL disminueix quan R1 encamina el paquet.

En una prova a part, activa HTTP a SRV1 i obre `http://10.10.30.10/` al navegador de PC-A. Inclou TCP i HTTP al filtre. Registra l’obertura de TCP, la petició HTTP i la pàgina rebuda. L’eco verifica l’abast IP en la política del laboratori. La pàgina rebuda demostra que el servei web torna a funcionar. [Laboratori Cisco de PDU simple](https://contenthub.netacad.com/legacy/I2PT/1.1/en/course/files/3.1.1.3%20Packet%20Tracer%20-%20Explore%20Network%20Functionality%20Using%20PDUs.pdf) · [Laboratori Cisco de simulació HTTP](https://www.netacad.com/authoring-resources/courses/ff9e491c-49be-4734-803e-a79e6e83dab1/81e2c0bd-a702-5664-a945-dd7059cb0735/en-US/assets/3.5.5-packet-tracer---investigate-the-tcp-ip-and-osi-models-in-action.pdf_en-US_fc8920d4-7025-4939-b4b8-fcb9039dda8b.pdf)

Estudia SD-WAN, VXLAN, aprovisionament automàtic, confiança zero, SASE, SSE i NAT64 amb els requisits de disseny següents. El Packet Tracer de l’exercici no implementa aquests serveis.

### Compara l’avaria en diferents topologies (objectiu 1.6)

Marca la ruta de PC-A a SRV1 per SW1 i R1. Desactiva només l’enllaç SW1–R1 a la còpia del simulador. El client de VLAN 10 perd aquella ruta. El segon enllaç de SW1 a SW2 compleix una altra funció i no ofereix una passarel·la independent. Comprova l’accés IP i la càrrega de la pàgina abans, durant i després de l’avaria.

Dibuixa una malla parcial amb un altre camí a la passarel·la i una malla completa amb enllaços directes entre tots els nodes dibuixats. Ratlla un enllaç en cada dibuix i traça un camí que sobrevisqui. Retira després l’únic encaminador i repeteix. Els camins redundants depenen de les decisions d’encaminament. Una sola passarel·la encara és un punt de fallada.

### Tria un disseny de xarxa modern (objectiu 1.8)

Tracta els requisits donats com a exercicis sobre paper. Associa cada requisit a un element de la topologia i indica quina prova acceptaries.

| Requisit donat | Decisió de disseny | Evidència d’acceptació |
|---|---|---|
| R2 disposa de fibra i línia mòbil. El trànsit de veu té un límit de pèrdues. | SD-WAN tria el camí segons l’aplicació i els mesuraments. | El trànsit de veu passa a l’altre camí quan el preferit supera el límit. |
| Dues seus volen estendre el segment Ethernet d’un llogater per una interconnexió encaminada. | VXLAN encapsula les trames en la xarxa IP subjacent. | Els extrems concorden en l’identificador del llogater. La resta de llogaters queden aïllats. |
| El commutador de substitució de SW2 s’ha de registrar amb la fitxa aprovada. | L’aprovisionament automàtic assigna la configuració després d’autenticar el dispositiu. | L’inventari i el registre coincideixen en equip, seu i revisió. |
| Un operador remot ha de consultar el tauler d’administració. | La confiança zero avalua identitat, equip i acció amb una política explícita. | La consulta autoritzada funciona i es denega el canvi de configuració. |
| Els usuaris remots necessiten filtre web i accés controlat. La sucursal també necessita selecció de camí WAN. | SSE aporta els serveis de seguretat. SASE els combina amb connectivitat WAN. | La política s’aplica als dos casos. La sucursal també registra el camí WAN seleccionat. |
| PC-A i SRV1 han de mantenir dues famílies durant la migració. | La pila doble fa funcionar IPv4 i IPv6 en paral·lel. | El servei funciona per cada família en proves independents. |
| IPv6 ha de travessar un tram només IPv4 entre encaminadors compatibles. | Un túnel IPv6 sobre IPv4 travessa el tram. | La captura presenta una capçalera externa IPv4 i el paquet intern IPv6. |
| Un client només IPv6 necessita un servei només IPv4 pel nom. | DNS64 sintetitza una adreça IPv6 i NAT64 tradueix el flux a IPv4. | Comprova la resposta DNS, el flux IPv4 traduït i la resposta del servei. |

Per veure un cas més complet, llegeix les [decisions de xarxa al núvol (en anglès)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/#choose-a-policy-for-a-new-branch-objective-18).

### Referències principals

- [Objectius de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectius vigents del N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
