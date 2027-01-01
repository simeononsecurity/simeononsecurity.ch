---
title: "CompTIA Network+ N10-009: ARP, NDP i conflictes d’adreces IPv6"
date: 2023-07-10
toc: true
draft: false
description: "Compara les associacions ARP de DHCP i estàtiques. Comprova la recuperació IPv6 amb la captura i l’estat de la interfície."
genre:
- Tecnologia
- Xarxes
- Protocols
- Certificació Network+
- Resolució de Problemes
- Seguretat de Xarxa
- IPv4
- IPv6
- Comunicació de Xarxa
- Resolució d'Adreces
tags:
- ARP
- Protocol de Resolució d'Adreces
- Protocol de Descobriment de Veïns
- NDP
- adreça IP
- adreça MAC
- comunicació de xarxa
- resolució de problemes
- optimització de xarxa
- seguretat de xarxa
- IPv4
- IPv6
- protocols de xarxa
- resolució d'adreces
- administradors de xarxa
- certificació CompTIA Network+
- dispositius de xarxa
- caché ARP
- suplantació ARP
- missatges NDP
- Anunci de Router
- Soliticud de Veí
- Anunci de Veí
- Soliticud de Router
- anàlisi de trànsit de xarxa
- actualitzacions de firmware
- rendiment de xarxa
- connectivitat de xarxa
- Resolució d'adreces IP a adreces MAC
- Explicació del Protocol de Descobriment de Veïns
- Resolució de problemes d'ARP i NDP
- Protocols de comunicació de xarxa
- Optimització del rendiment de xarxa
- Millora de la seguretat de xarxa
- Configuració de xarxa IPv6
- Neteja del caché ARP
- Detecció de suplantació ARP
- Anàlisi del trànsit de xarxa
cover: /img/cover/A_symbolic_illustration_depicting_the_seamless.webp
coverAlt: Una il·lustració simbòlica que mostra la connexió fluida entre els protocols ARP i NDP.
coverCaption: 'Desbloqueja el Poder d''ARP i NDP: Construint una Comunicació de Xarxa Fiable.'
lastmod: 2027-01-01
---

{{< section-alias "feu-clic-aquí-per-tornar-a-la-pàgina-del-curs-network-plus" >}}

[Feu clic aquí per tornar a la pàgina del curs Network Plus](/network-plus-start)

## Introducció

En les xarxes informàtiques, el Protocol de Resolució d'Adreces (ARP) i el Protocol de Descobriment de Veïns (NDP) tenen un paper crucial en la resolució d'adreces IP a adreces MAC i en la gestió de la comunicació de xarxa. Entendre aquests protocols és essencial per als administradors de xarxa i per a les persones que preparen l'examen de certificació CompTIA Network+. Aquest article ofereix una visió completa d'ARP i NDP, les seves funcionalitats i tècniques comunes de resolució de problemes.

### Com funciona ARP: Entenent el Protocol de Resolució d'Adreces

El **Protocol de Resolució d'Adreces (ARP)** té un paper vital en la comunicació local de xarxa, permetent als dispositius determinar l'adreça MAC associada a una adreça IP específica. Exploreu com funciona ARP i la seva importància en la connectivitat de xarxa.

#### Procés de Resolució d'Adreces

Quan un dispositiu necessita enviar dades a un altre dispositiu a la xarxa local, primer comprova el seu **caché ARP** per trobar l'adreça MAC corresponent a l'adreça IP de destinació. Si l'adreça MAC no està present al caché, el dispositiu inicia una **sol·licitud ARP**.

El paquet de sol·licitud ARP conté l'adreça IP de la destinació prevista. Aquest paquet es difon a tots els dispositius de la xarxa, demanant l'adreça MAC associada amb l'adreça IP especificada.

Quan el dispositiu amb l'adreça IP sol·licitada rep la sol·licitud ARP, respon amb un paquet de **resposta ARP**. Aquest paquet de resposta conté l'adreça MAC del dispositiu que respon. El dispositiu original actualitza llavors el seu caché ARP amb la nova adreça MAC obtinguda.

#### Caché ARP

El caché ARP, també conegut com la taula ARP, és una base de dades local emmagatzemada en un dispositiu. Manté un registre de les correspondències d'adreces IP a MAC descobertes a través de sol·licituds i respostes ARP. El caché ARP ajuda a optimitzar el rendiment de la xarxa reduint la necessitat de sol·licituds ARP freqüents.

Tanmateix, les entrades del caché ARP tenen una vida limitada i poden invalidar-se si el dispositiu corresponent canvia la seva adreça MAC o es torna inabastable. Els processos regulars de sol·licitud i actualització ARP asseguren que el caché es mantingui actualitzat.

#### Suplantació ARP

**La suplantació ARP** és una tècnica maliciosa utilitzada per atacants per manipular les taules ARP i interceptar el trànsit de xarxa. En la suplantació ARP, els atacants envien respostes ARP falses amb la seva pròpia adreça MAC, enganyant els dispositius perquè associïn la seva adreça MAC amb una adreça IP específica.

Redirigint el trànsit de xarxa als seus propis dispositius, els atacants poden escoltar o modificar la comunicació. Això pot conduir a diverses amenaces de seguretat, incloent robatori de dades i accés no autoritzat.

Fes servir la **inspecció dinàmica d’ARP (DAI)** per verificar les associacions IPv4–MAC als ports inspeccionats. Una **llista d’adreces MAC permeses** admet adreces concretes. La comprovació de l’associació també verifica l’adreça IPv4 declarada.

Per a informació més detallada i exemples, podeu consultar la [documentació del Protocol de Resolució d'Adreces (ARP)](https://www.rfc-editor.org/rfc/rfc826) proporcionada per l'Internet Engineering Task Force (IETF).

Entendre com funciona ARP és essencial per als administradors i enginyers de xarxa, permetent-los resoldre problemes de connectivitat i implementar mesures de seguretat adequades.

## Explicació del NDP en Xarxes IPv6

En les xarxes IPv6, el Protocol de Descobriment de Veïns (NDP) s'utilitza per realitzar funcions similars a ARP en xarxes IPv4. NDP proporciona resolució d'adreces, descobriment de routers, detecció d'inaccessibilitat de veïns i detecció d'adreces duplicades en xarxes IPv6.

### Com funciona NDP {#com-funciona-arp-entenent-les-funcions-de-ndp}

El Protocol de Descobriment de Veïns (NDP) és un component crucial de les xarxes IPv6, que realitza funcions similars al Protocol de Resolució d'Adreces (ARP) en xarxes IPv4. En aquest article, aprofundirem en el funcionament intern de NDP i les seves funcions clau, proporcionant explicacions clares i exemples.

#### Resolució d'Adreces

La primera funció de NDP és la Resolució d'Adreces, que implica resoldre adreces IPv6 a les seves adreces de capa d'enllaç corresponents (per exemple, adreces MAC) a la xarxa local. Aquest procés és essencial perquè els dispositius es comuniquin entre si dins de la xarxa. Igual que ARP en IPv4, NDP permet als dispositius trobar l'adreça MAC associada a una adreça IPv6 específica.

#### Descobriment de Routers

NDP facilita el descobriment de routers a la xarxa, permetent als dispositius obtenir les adreces IPv6 i les capacitats d'encaminament dels routers. En descobrir els routers, els dispositius poden dirigir eficaçment el trànsit IPv6 i assegurar una connectivitat adequada. Els routers tenen un paper crucial en el reenviament de paquets entre xarxes, i NDP ajuda a identificar-los i comunicar-s'hi.

#### Detecció d'Inaccessibilitat de Veïns (NUD)

La detecció de veïns inaccessibles (NUD) verifica que el salt següent IPv6 segueix accessible mentre hi circula trànsit. El progrés d’un protocol superior o un anunci de veí sol·licitat en confirma l’abast. Si no hi ha confirmació, l’emissor fa sol·licituds de veí unicast. Si s’esgoten els intents, convé suprimir l’entrada de la memòria cau. Amb un altre paquet es pot tornar a triar el salt següent, inclòs un altre encaminador predeterminat apte. [RFC 4861, secció 7.3.3](https://www.rfc-editor.org/rfc/rfc4861#section-7.3.3)

**Comprova el veí abans de la ruta.** PC-A té una ruta IPv6 predeterminada vàlida i l’entrada de la passarel·la està en estat `STALE`. Ha caducat la confirmació anterior. Envia un paquet de prova i cerca progrés a la capa superior o sol·licituds i respostes. Si la passarel·la no respon a les comprovacions, revisa l’enllaç i les entrades d’encaminadors predeterminats autoritzats abans de canviar les rutes.

#### Detecció d'Adreces Duplicades (DAD)

Per evitar conflictes d'adreces, NDP utilitza la Detecció d'Adreces Duplicades (DAD). Abans d'assignar una adreça IPv6 a un dispositiu, DAD verifica si l'adreça ja està en ús a la xarxa. El dispositiu envia un missatge de Sol·licitud de Veí per comprovar si hi ha adreces duplicades. Si es detecta un conflicte, el dispositiu haurà de seleccionar una adreça IPv6 diferent per garantir la unicitat i evitar interrupcions a la xarxa.

Aquestes funcions contribueixen conjuntament al funcionament fluid de les xarxes IPv6, assegurant una comunicació eficient i un encaminament correcte. Entendre com funciona NDP i la seva importància en els protocols de xarxa és fonamental per als administradors i enginyers de xarxa.

Per a informació més detallada i exemples, podeu consultar la [Especificació del Protocol de Descobriment de Veïns IPv6](https://www.rfc-editor.org/rfc/rfc4861) proporcionada per l'Internet Engineering Task Force (IETF).

### Missatges NDP i SLAAC {#com-funciona-arp-entenent-els-missatges-ndp-i-slaac}

Per entendre com funciona el Protocol de Resolució d'Adreces (ARP) en xarxes IPv4, és important explorar les funcions del Protocol de Descobriment de Veïns (NDP) en xarxes IPv6. NDP utilitza diferents tipus de missatges per dur a terme les seves funcions, proporcionant una comunicació eficient a la xarxa. Anem a aprofundir en els detalls dels missatges NDP i la seva importància.

#### Missatges NDP

NDP utilitza diversos tipus de missatges per aconseguir les seves funcions:

- **Sol·licitud de Veí (NS):** Quan un dispositiu necessita trobar l'adreça de capa d'enllaç d'un veí, envia un missatge NS com a sol·licitud. Aquest missatge incita el veí a proporcionar la seva adreça de capa d'enllaç.

- **Anunci de Veí (NA):** En resposta a un missatge NS, un dispositiu envia un missatge NA, que conté la seva adreça de capa d'enllaç. El missatge NA ajuda a completar el procés de resolució d'adreces, permetent que els dispositius es comuniquin entre si.

- **Sol·licitud de Router (RS):** Per descobrir routers a la xarxa, un dispositiu envia un missatge RS. Aquest missatge ajuda a identificar la presència de routers i permet una comunicació posterior amb ells.

- **Anunci de Router (RA):** Els routers envien periòdicament missatges RA per anunciar la seva presència i proporcionar informació de configuració de xarxa. Aquests missatges són crucials perquè els dispositius obtinguin detalls necessaris sobre la xarxa, com ara prefixos de xarxa i altres paràmetres de configuració.

#### NDP i l'Autoconfiguració d'Adreces Sense Estat (SLAAC)

NDP juga un paper vital en el procés d'Autoconfiguració d'Adreces Sense Estat (SLAAC) en xarxes IPv6. SLAAC permet als dispositius generar les seves pròpies adreces IPv6 basant-se en la informació del prefix de xarxa obtinguda dels missatges d'Anunci de Router. Mitjançant els missatges d'Anunci de Router de NDP, els dispositius poden configurar automàticament les seves interfícies de xarxa amb adreces IPv6 adequades.

Per a informació més detallada sobre el Protocol de Descobriment de Veïns i el seu paper en les xarxes IPv6, podeu consultar la [Especificació del Protocol de Descobriment de Veïns IPv6](https://www.rfc-editor.org/rfc/rfc4861) proporcionada per l'Internet Engineering Task Force (IETF).

Entendre els mecanismes de NDP i la seva relació amb ARP en xarxes IPv4 és essencial per als administradors i enginyers de xarxa, permetent-los assegurar una comunicació de xarxa eficient i segura.

## Resolució de Problemes amb ARP i NDP

Quan es treballa amb **ARP** i **NDP**, els administradors de xarxa poden trobar diversos problemes que poden afectar la connectivitat de la xarxa. Aquí teniu algunes tècniques comunes per resoldre aquests problemes:

1. **Neteja de la memòria cau ARP:** Si hi ha entrades incorrectes o obsoletes a la memòria cau ARP, netejar-la pot resoldre problemes de connectivitat. Això es pot fer utilitzant la comanda `arp` a [Windows](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/arp) o la comanda `arp -d` a [Linux](https://man7.org/linux/man-pages/man8/arp.8.html).

2. **Verificació de les entrades de la taula ARP:** Els administradors haurien de verificar que les entrades d'adreces MAC a la taula ARP corresponen a les adreces IP correctes. Les entrades desajustades es poden corregir manualment utilitzant la comanda `arp`.

3. **Detecció d'usurpació ARP:** Per detectar l'usurpació ARP, els administradors de xarxa poden utilitzar eines com **Arpwatch** o **Wireshark** per monitoritzar el trànsit ARP i identificar qualsevol inconsistència o canvi inesperat en les associacions d'adreces MAC.

4. **Resolució de problemes de configuració NDP:** En xarxes IPv6, si els dispositius no obtenen la informació de configuració de xarxa correcta dels missatges d'Anunci de Router, els administradors haurien de comprovar la configuració NDP del router i assegurar-se que l'interval d'anunci de router i els paràmetres de configuració siguin adequats.

5. **Anàlisi del trànsit de xarxa:** Quan es resolen problemes amb ARP i NDP, analitzar el trànsit de xarxa amb eines de captura de paquets com **Wireshark** pot proporcionar informació valuosa sobre la comunicació entre dispositius. Això pot ajudar a identificar anomalies o errors en els missatges ARP o NDP.

6. **Actualitzacions de firmware dels dispositius de xarxa:** Mantenir els dispositius de xarxa actualitzats amb el firmware més recent pot ajudar a solucionar problemes o vulnerabilitats conegudes relacionades amb ARP i NDP. Comproveu el lloc web del fabricant per a actualitzacions de firmware i seguiu el procés d'actualització recomanat.

Recordeu que la resolució de problemes de xarxa requereix un enfocament sistemàtic, que inclou recopilar informació, aïllar el problema i aplicar solucions adequades basades en l'anàlisi del problema.

Per a més informació sobre la resolució de problemes amb ARP i NDP, consulteu la documentació i els recursos proporcionats pel sistema operatiu o els fabricants dels equips de xarxa corresponents.

## Comprovacions del veïnat i controls de xarxa

Confirma interfície, VLAN, prefix i passarel·la abans de mirar la memòria cau. Anota l’estat i el MAC abans de buidar-la.

Windows

```powershell
arp -a
Get-NetNeighbor -AddressFamily IPv4
Get-NetNeighbor -AddressFamily IPv6
```

Linux

```shell
ip neigh show
ip -6 neigh show
ip -s neigh show
```

Seguiu aquest ordre abans de buidar la memòria cau:

1. Confirmeu la interfície, la VLAN, l’adreça IP, el prefix i la passarel·la predeterminada.
2. Comproveu l’estat de la memòria cau. `REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE` indiquen fases diferents de la resolució de veïns.
3. Captureu trànsit a l’enllaç afectat. Busqueu una sol·licitud ARP sense resposta, una resposta imprevista o anuncis IPv6 d’un encaminador sense autorització.
4. Compareu l’adreça MAC observada amb la taula de reenviament del commutador i amb l’inventari previst de dispositius.
5. Anoteu l’entrada obsoleta abans de suprimir-la i repetiu la prova. Si buideu la memòria cau primer, perdreu la prova.

`REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE`

Compara cada MAC amb l’inventari i la taula del commutador. Si la resolució falla, cerca una petició sense resposta a l’enllaç afectat.

DAI avalua respostes ARP d’acord amb les vinculacions aplicables [Guia de Cisco sobre la inspecció dinàmica d’ARP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf). RA Guard filtra anuncis de router en ports definits segons les capacitats del commutador. Verifica cada control. [RFC 6105](https://www.rfc-editor.org/rfc/rfc6105.html) [RFC 826](https://www.rfc-editor.org/rfc/rfc826) defineix la resolució d’adreces IPv4. Consulta les consideracions de seguretat a [Descoberta de veïns a RFC 4861](https://www.rfc-editor.org/rfc/rfc4861). Superar aquestes proves no acredita per si sol la confiança en el dispositiu.

## Conclusió: Entenent ARP i NDP en la Comunicació de Xarxa

En conclusió, el **Protocol de Resolució d'Adreces (ARP)** i el **Protocol de Descobriment de Veïns (NDP)** tenen un paper crucial en la comunicació de xarxa i la resolució d'adreces. Entenent com funciona ARP, podeu resoldre problemes i optimitzar la connectivitat de la xarxa.

ARP és responsable de resoldre adreces IP a adreces MAC en xarxes locals. Funciona enviant **paquets de sol·licitud i resposta ARP** per **obtenir l'adreça MAC associada** a una adreça IP específica. La **memòria cau ARP**, o **taula ARP**, emmagatzema aquestes associacions per **optimitzar el rendiment de la xarxa**.

De manera similar, **NDP realitza funcions similars en xarxes IPv6**. Resol adreces IPv6 a adreces de capa d'enllaç i facilita el descobriment de routers, la detecció d'inaccessibilitat de veïns i la detecció d'adreces duplicades.

Implementant mesures de seguretat com la inspecció ARP i el filtratge d'adreces MAC, podeu mitigar els riscos associats amb l'usurpació ARP, una tècnica maliciosa utilitzada per interceptar el trànsit de xarxa.

Entendre aquests protocols és essencial per als administradors de xarxa i les persones que es preparen per a exàmens de certificació de xarxa. Aplicant els coneixements adquirits en aquest article, pots resoldre de manera efectiva problemes comuns de xarxa i assegurar un rendiment i seguretat òptims.

Per a informació més detallada i exemples, pots consultar la [documentació del Protocol de Resolució d’Adreces (ARP)](https://www.rfc-editor.org/rfc/rfc826) proporcionada per l’Internet Engineering Task Force (IETF) i l’especificació del [Protocol de Descobriment de Veïns IPv6](https://www.rfc-editor.org/rfc/rfc4861).

## Referències

- [Protocol de Resolució d’Adreces (ARP)](https://www.rfc-editor.org/rfc/rfc826)
- [Descobriment de Veïns per a IP Versió 6 (IPv6)](https://www.rfc-editor.org/rfc/rfc4861)
- [Autoconfiguració d’Adreça Sense Estat IPv6](https://www.rfc-editor.org/rfc/rfc4862)
- [Arpwatch](https://github.com/Arpwatch/arpwatch)
- [Wireshark](https://www.wireshark.org/)
- [Examen de Certificació CompTIA Network+](https://www.comptia.org/certifications/network)
- [Objectius vigents de CompTIA Network+ N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Passos següents {#next-steps}

Continueu amb [Estàndards i tecnologies sense fils](/network-plus/network-plus-course-wireless-standards-technologies/) i torneu al [curs Network+](/network-plus-start/).

## Laboratori progressiu, etapa 08: ARP i NDP

Obre la [topologia compartida](/network-plus-start/#laboratori-progressiu-n10-009) en una còpia aïllada del simulador. Desa `08-before`.

**Objectiu i tasques.** Buida les memòries cau. Captura petició i resposta ARP, sol·licituds i anuncis dels encaminadors i veïns i DAD. Anota els estats dels veïns. Documenta el requisit de DHCP snooping per a DAI i els rols de port i els límits de RA Guard.

### Evidència esperada

Desa la sortida de la memòria cau de veïns i la captura abans de l’avaria i després de la recuperació. Compara la interfície i les adreces IP i MAC de l’entrada amb la resposta capturada. Si el simulador omet un esdeveniment, registra el comportament esperat per separat del que has observat.

### Verifica les proves ARP d’un host DHCP i d’un host estàtic {#compare-dai-binding-evidence}

En una VLAN de Catalyst amb `DAI`, dos dispositius envien ARP des de ports d’accés inspeccionats. Les adreces IPv4 i MAC del portàtil coincideixen amb l’associació registrada per la inspecció DHCP. La impressora amb IP estàtica no té cap associació DHCP ni cap `ACL` d’ARP aplicable. El registre mostra que el portàtil passa la comprovació i que el commutador descarta l’ARP de la impressora.

Compara la impressora amb el registre d’inventari aprovat i amb l’associació estàtica de l’`ACL` d’ARP aplicada. Després d’un canvi aprovat, torna a comprovar tots dos dispositius i confirma que una adreça que no coincideix es continua rebutjant. Anota la font de l’associació i la decisió de cada prova. [Guia de Cisco sobre la inspecció dinàmica d’ARP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf)

### Avaria i recuperació

Assigna una adreça IPv6 duplicada. Desa la prova DAD, retira el duplicat i buida les entrades obsoletes. Comprova que la comunicació s’ha restablert.

### Verifica un conflicte d’adreces IPv6 amb dos registres {#verify-ipv6-address-conflict}

Fes servir els registres facilitats. Al principi, l’adreça de l’equip és provisional. Després, la captura mostra un anunci de veí d’un segon equip per a la mateixa adreça de destinació. El primer equip registra un duplicat i deixa l’adreça inutilitzable.

El registre de recuperació mostra que l’equip usa l’adreça autoritzada un cop completada la detecció d’adreces duplicades (DAD). Un ping des d’aquesta adreça fins a un altre equip de la mateixa VLAN té èxit. L’absència d’una resposta a la captura, per si sola, deixa la recuperació sense verificar. Indica a l’informe l’adreça de destinació coincident, el resultat per a l’adreça local i la nova prova dins de la mateixa VLAN. [Procediment DAD a la secció 5.4 de l’RFC 4862](https://www.rfc-editor.org/rfc/rfc4862#section-5.4)

### Lliurament i criteri de superació

Lliura **`08-arp-ndp-capture.md`** amb l’objectiu, els nodes, el risc, la reversió, les proves abans, durant i després de l’avaria i la confirmació de neteja.

**Superat:** Distingeix resolució d’adreces, accessibilitat dels veïns, detecció d’encaminadors i selecció de rutes.

[Etapa anterior (en anglès)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) | [Etapa següent](/network-plus/network-plus-course-wireless-standards-technologies/)

### Procediment repetible

Al **mode de simulació**, filtra ARP i ICMPv6 a l’enllaç PC-A–SW1. Executa `arp -d` i `ping 10.10.10.1` a PC-A. Anota la petició de difusió i la resposta unicast. Comprova `show ipv6 neighbors` a R1. Assigna `2001:db8:10::10/64` a PC-A i `2001:db8:10::1/64` a R1. Si el simulador no mostra DAD, anota a part la seqüència esperada: origen `::`, multidifusió del node sol·licitat, sol·licitud de veí i cap anunci per a una adreça lliure.

### Referències principals

- [Objectius de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectius vigents del N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861)
