---
title: "CompTIA Network+ N10-009: DHCP, diagnòstic DNS i temps segur"
date: 2023-07-04
lastmod: 2027-01-02
toc: true
draft: false
description: "Diagnostica fallades DHCP i respostes DNS negatives en memòria cau. Verifica DNSSEC i les fonts de temps amb NTS."
genre: ["CompTIA Network+", "N10-009", "Xarxes informàtiques", "Curs de certificació"]
tags: ["CompTIA Network+", "N10-009", "Serveis de xarxa", "Pràctiques de xarxa", "Diagnòstic de xarxes", "Preparació d’exàmens"]
cover: "/img/cover/A_cartoon_illustration_showcasing_various_networks.webp"
coverAlt: "Il·lustració d’elements d’una xarxa i opcions de connexió al núvol."
coverCaption: "Serveis de xarxa i opcions de connexió al núvol"
---

[Torna al curs de Network+](/network-plus-start)

## Introducció

Per donar servei als clients, una xarxa assigna adreces, resol noms i manté els rellotges sincronitzats. Aprèn com funcionen DHCP, DNS i NTP, i com s’integren en xarxes d’empresa, centres de dades i connexions al núvol.

## DHCP i la configuració de xarxa

{{< youtube id="e6-TaH5bkjo" >}}

El **protocol de configuració dinàmica d’ordinadors (DHCP)** assigna adreces IP i opcions de xarxa als equips. L’assignació automàtica redueix la configuració manual, especialment en xarxes grans.

### Àmbit i intervals exclosos

Un àmbit DHCP estableix quines adreces es poden assignar dins d’una subxarxa. Una exclusió en treu adreces perquè no es lliurin de manera dinàmica.

### Reserves i assignació dinàmica

Una reserva DHCP vincula una adreça amb la identitat d’un client, com una impressora que demana una concessió. Una exclusió deixa una adreça fora del conjunt dinàmic per a un aparell configurat a part. Comprova que la concessió coincideix amb la reserva.

En l’assignació dinàmica, el servidor tria una adreça disponible de l’àmbit quan un equip en demana una. Serveix per a equips que no necessiten una adreça fixa.

### Durada de la concessió i opcions de l’àmbit

El servidor assigna l’adreça durant un període anomenat concessió. Adapta-ne la durada a la xarxa. Les opcions de l’àmbit inclouen les adreces de servidors DNS i de passarel·les per defecte.

### Relé DHCP, adreça auxiliar i reenviament UDP

Un relé DHCP reenvia missatges entre clients i servidors de diferents subxarxes. En un disseny IPv4 bàsic, el servidor utilitza l’adreça de passarel·la del relé, `giaddr`, per identificar la subxarxa i triar el conjunt d’adreces. Comprova l’adreça de relé rebuda i l’àmbit triat per separar un relé o àmbit erroni d’un servidor sense adreces lliures. [RFC 2131, secció 4.3.1](https://www.rfc-editor.org/rfc/rfc2131#section-4.3.1)

## DNS i resolució de noms a adreces IP

{{< youtube id="mpQZVYPuDGU" >}}

El **sistema de noms de domini (DNS)** permet trobar serveis a partir de noms fàcils de llegir i obtenir les adreces corresponents a Internet i en xarxes internes.

### Tipus de registres i jerarquia global

Cada tipus de registre representa una dada diferent.

- **Adreça (A)**: Associa un nom de domini amb una adreça IPv4.
- **AAAA**: Associa un nom de domini amb una adreça IPv6.
- **Nom canònic (CNAME)**: Declara un àlies d’un altre nom.
- **Intercanvi de correu (MX)**: Identifica el servidor que accepta correu per al domini.
- **Inici d’autoritat (SOA)**: Conté dades administratives d’una zona DNS.
- **Punter (PTR)**: Associa una adreça a un nom en una consulta inversa.
- **Text (TXT)**: Desa dades de text associades a un nom.
- **Servei (SRV)**: Descriu la ubicació d’un servei determinat.
- **Servidor de noms (NS)**: Identifica els servidors autoritatius del domini.

Els servidors arrel tenen autoritat sobre la zona arrel i remeten els resolutors als servidors dels dominis de primer nivell, com .com i .org. Els servidors de primer nivell remeten els resolutors als dominis delegats.

### DNS intern i extern i transferències de zona

El DNS intern resol noms dins una xarxa privada. El DNS extern publica respostes per a dominis accessibles públicament.

Les transferències de zona repliquen registres entre servidors autoritatius. Això permet que diversos servidors publiquin dades coherents i actualitzades.

### Memòria cau DNS i temps de vida (TTL)

La memòria cau DNS desa respostes recents per evitar consultes repetides. El TTL estableix quant de temps es pot reutilitzar una resposta en condicions normals. Després d’un canvi, els clients poden continuar rebent la resposta antiga fins que caduqui el TTL. Comprova les respostes autoritatives separadament de la memòria cau recursiva.

### DNS invers i resolució recursiva

El DNS invers cerca un nom a partir d’una adreça IP. En la resolució recursiva, el client demana una resposta completa al resolutor. El resolutor consulta la memòria cau o segueix les referències de la jerarquia DNS.

## NTP i la sincronització dels rellotges

El **protocol de temps de xarxa (NTP)** sincronitza els rellotges dels equips. Les marques de temps precises són importants per a l’autenticació, els registres i la coordinació de serveis.

### Estrats i fonts horàries

L’estrat NTP descriu la distància dins la jerarquia de sincronització. Un servidor primari d’estrat 1 es connecta a un rellotge de referència, com un receptor GNSS. Un servidor sincronitzat per NTP anuncia un estrat una unitat més alt que la font anterior. Revisa també el desfasament, el retard i l’estat de la font. L’estrat no mesura l’error actual del rellotge. [Especificació de NTPv4](https://www.rfc-editor.org/rfc/rfc5905)

### Clients i servidors

Els clients consulten servidors NTP per comparar l’hora. Els servidors mantenen una referència de temps i permeten als clients ajustar els rellotges.

### Verifica una font horària autenticada {#verify-authenticated-time-source}

Fes servir els registres facilitats. La política del lloc exigeix una mostra autenticada amb Network Time Security (NTS) i una desviació absoluta del rellotge de 10 ms com a màxim. La font A mostra 2 ms de desviació. L’establiment de claus NTS ha acabat correctament, però l’última mostra no té autenticació NTS verificada. La font B mostra 8 ms de desviació i una mostra horària autenticada vàlida.

Tria la font B. Les dues desviacions són dins del límit, però només B compleix tots dos requisits. L’intercanvi de claus prepara el client per a NTS. El client encara ha de verificar l’autenticació de la mostra NTP que fa servir.

Anota la font triada, la desviació observada i el resultat d’autenticació de la mateixa mostra. Si falta un registre, deixa la font horària sense verificar. [Especificació de Network Time Security](https://www.rfc-editor.org/rfc/rfc8915)

Després d’una interrupció de l’enllaç, l’última mostra autenticada de B és anterior a l’avaria. La mostra més recent té una desviació de 4 ms i li falta un resultat d’autenticació verificat. Deixa B sense verificar fins que una mostra nova i autenticada compleixi el límit de 10 ms. Anota l’hora de la mostra, la desviació i el resultat d’autenticació.

## Arquitectura de xarxa d’empresa i de centre de dades

{{< youtube id="23H0nA-_4YE" >}}

Les organitzacions organitzen equips i enllaços perquè la xarxa pugui créixer i suportar errors. Dos dissenys comuns són l’arquitectura de tres nivells i la de fulles i espina dorsal.

### Arquitectura de tres nivells

L’arquitectura divideix funcions en tres nivells.

1. **Nucli**: Connecta les parts de la xarxa amb enllaços ràpids i serveix de xarxa troncal.
2. **Distribució o agregació**: Agrega connexions dels commutadors d’accés i aplica polítiques, filtres i mesures de seguretat.
3. **Accés o vora**: Connecta els dispositius finals, com ordinadors i telèfons IP.

Aquesta separació ajuda a ampliar la xarxa, limitar l’abast de les avaries i segmentar serveis.

### Xarxes definides per programari

Una xarxa definida per programari (SDN) distingeix el pla de control, que pren decisions, del pla de dades, que reenvia paquets. Els components habituals són:

1. **Aplicació**: Els serveis i aplicacions de xarxa intercanvien informació amb el controlador SDN.
2. **Control**: El controlador gestiona la política i la configuració de xarxa.
3. **Infraestructura**: Commutadors i encaminadors reenvien paquets segons les instruccions.
4. **Gestió**: El pla de gestió cobreix monitoratge, aprovisionament i seguretat.

L’SDN permet programar i gestionar polítiques de forma centralitzada quan canvien els requisits.

### Fulles i espina dorsal

El disseny de fulles i espina dorsal proporciona múltiples camins de gran capacitat en un centre de dades.

- **Control definit per programari**: Es pot usar un controlador central per aplicar polítiques. La topologia descriu com s’enllacen els commutadors.
- **Commutació a la part superior del bastidor**: Un commutador de fulla sol connectar els servidors i altres aparells del bastidor.
- **Espina dorsal**: Els commutadors de l’espina connecten les fulles.
- **Flux de trànsit**: El trànsit nord-sud va entre el centre i les xarxes externes. El trànsit est-oest circula entre els servidors interns.

L’estructura facilita l’ampliació del centre i permet disposar de diversos camins en cas de fallada.

## Conceptes de núvol i opcions de connexió

Els serveis de núvol permeten executar aplicacions i desar dades fora dels equips locals. Tria la connexió segons l’origen del trànsit i les necessitats de rendiment i seguretat.

### Sucursal, centre propi i col·locació en un centre extern

{{< youtube id="-V2NJCS6qSE" >}}

Tria la connexió al núvol segons on funcionen les aplicacions i qui opera l’equip.

- **Sucursal**: Pot usar un servei d’operador o una VPN sobre una connexió disponible. Tria el transport i el xifratge separadament.
- **Centre de dades propi**: Un enllaç directe al proveïdor ofereix un camí privat. Verifica explícitament el xifratge. Per exemple, AWS Direct Connect no xifra per defecte el trànsit en trànsit. [Xifratge d’AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)
- **Col·locació**: Quan l’organització allotja equips en un centre extern, pot fer servir la connexió del recinte, com l’encreuament de circuits amb un proveïdor.

Compara el disseny, la seguretat i el rendiment de cada opció.

### Xarxes d’àrea d’emmagatzematge

{{< youtube id="prkPpAPm4lA" >}}

Les xarxes d’àrea d’emmagatzematge (SAN) connecten servidors i dispositius d’emmagatzematge. Alguns transports habituals són:

- **Fibre Channel sobre Ethernet (FCoE)**: Transporta trames Fibre Channel sobre una xarxa Ethernet preparada per a emmagatzematge.
- **Fibre Channel**: Proporciona un transport especialitzat d’alta velocitat entre servidors i emmagatzematge.
- **Interfície SCSI per Internet (iSCSI)**: Permet accedir a blocs d’emmagatzematge sobre una xarxa IP.

Una SAN facilita l’accés a dades de bloc amb l’ample de banda i la latència que requereix l’aplicació.

## Repàs

DHCP assigna la configuració, DNS resol noms i NTP sincronitza rellotges. Compara l’arquitectura de tres nivells amb la de fulles i espina dorsal segons l’escala, l’aïllament i la direcció del trànsit. Quan connectis una xarxa al núvol, verifica el camí i la protecció que requereixen les dades.

## Referències

- [DHCPv4 (RFC 2131)](https://www.ietf.org/rfc/rfc2131.txt)
- [DNS (RFC 1035)](https://www.ietf.org/rfc/rfc1035.txt)
- [NTPv4 (RFC 5905)](https://www.rfc-editor.org/rfc/rfc5905)
- [Seguretat de temps de xarxa (RFC 8915)](https://www.rfc-editor.org/rfc/rfc8915)
- [Conceptes de núvol d’AWS](https://aws.amazon.com/what-is-cloud-computing/)
- [Objectiu 3.4 de N10-009, configuració de serveis de xarxa (versió 6.0, PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Objectius de l’examen sobre serveis IPv6 i vies d’administració

Els equips IPv6 formen adreces amb els anuncis d’encaminador i l’autoconfiguració sense estat (SLAAC). Un servidor DHCPv6 també proporciona opcions o adreces segons el disseny. DNSSEC comprova l’origen i la integritat de les dades DNS. DNS sobre HTTPS i DNS sobre TLS xifren el trànsit entre client i resolutor, mentre la validació DNSSEC comprova les dades signades. NTP sincronitza rellotges. El protocol de temps de precisió (PTP) permet més precisió en xarxes compatibles i la seguretat de temps de xarxa (NTS) autentica intercanvis NTP. Tria la font i la protecció segons el nivell de precisió i confiança que necessites.

Una VPN entre seus enllaça xarxes. Una VPN de client a seu connecta un usuari remot. Un portal sense client proporciona accés des d’un navegador. Amb túnel dividit, algunes destinacions passen per la VPN i d’altres per la connexió local. Amb túnel complet, el trànsit encarat del client passa per la passarel·la VPN. Anota rutes, DNS i controls de cada disseny.

Es pot administrar un equip per SSH, una interfície gràfica, una API o una consola. Un servidor de salt proporciona una via administrativa controlada. La gestió dins de banda usa la xarxa de producció. La gestió fora de banda fa servir un camí separat amb els seus controls d’accés i monitoratge. Registra usuaris autoritzats i on s’emmagatzemen els registres d’accés.

## Diferencia les entrades locals de les respostes DNS (objectiu 3.4)

Un equip obre una còpia antiga d’un lloc i un altre arriba al servidor nou. Tots dos obtenen la resposta esperada quan consulten directament el mateix resolutor. **Compara l’adreça usada per cada aplicació amb la resposta del resolutor.**

El fitxer de hosts associa localment un nom a una adreça. Segons el sistema i l’aplicació, l’entrada local pot prevaldre sobre DNS. Revisa el fitxer, l’ordre de resolució i la memòria cau de l’aplicació. Una consulta directa a DNS evita alguns d’aquests passos.

En un exercici sobre paper, posa una entrada antiga per a `app.lab.example` al fitxer de PC-A i el registre actual al DNS de SRV1. Explica per què canviar el registre compartit afecta altres clients. Després d’una correcció autoritzada de l’entrada local, comprova l’adreça resolta i el contingut del lloc.

### Resol una resposta DNS antiga (objectiu 3.4)

Treballa amb aquest exercici després d’un trasllat planejat de servidor. El **primari** conserva la zona actualitzada. El **secundari** n’obté una còpia transferida. Tots dos responen amb autoritat. Un **resolutor recursiu** segueix referències o torna una resposta desada en nom del client.

| Origen de la consulta | Número de sèrie de la zona | Resposta del servei |
|---|---|---|
| Primari | 42 | Adreça nova |
| Secundari | 41 | Adreça antiga |
| Resolutor recursiu, resposta no autoritativa | No es mostra | Adreça antiga, queden 90 segons de TTL |

**Primera comprovació.** Revisa la replicació al servidor secundari. Refrescar la cau del client encara deixa una resposta antiga en un servidor autoritatiu. Quan els números de sèrie coincideixin, comprova les dues respostes autoritatives i torna a consultar el resolutor quan caduqui el TTL. Comprova per separat el registre A o AAAA de la zona directa i el PTR de la zona inversa. Actualitzar una zona no modifica l’altra automàticament.

### Diagnostica una resposta DNS negativa en memòria cau {#diagnose-cached-negative-dns-answer}

**Compara la resposta autoritativa amb la memòria cau del resolutor recursiu.** A les 10:00:00, el resolutor va desar `NXDOMAIN` per a `app.lab.example` durant 120 segons. A les 10:00:40, els dos servidors autoritatius ja tenien el registre `A` nou. A les 10:01:00, el resolutor encara retornava `NXDOMAIN`, amb 60 segons pendents a la resposta negativa.

**Mantén el registre nou.** Anota el resolutor, el codi de resposta i el TTL restant. A les 10:02:05, repeteix la consulta `A` a través del mateix resolutor i comprova l’adreça del servei. Si una consulta `AAAA` separada retorna `NOERROR`, una resposta buida i el registre `SOA` de la zona, el nom existeix i no té cap registre del tipus demanat.

[Com els resolutors recursius conserven les respostes negatives](https://www.rfc-editor.org/rfc/rfc2308.html#section-5)

### Comprova la ruta per defecte IPv6 (objectiu 3.4)

Un client obté una adreça DHCPv6 i resol el registre AAAA d’un servidor. Les transferències locals funcionen, però manca una ruta de sortida de la subxarxa. Revisa l’anunci de l’encaminador i la **durada de vida de l’encaminador**. Un valor zero indica als equips que no facin servir l’emissor com a encaminador per defecte. DHCPv6 assigna l’adreça, no la passarel·la. En SLAAC, comprova que el prefix anunciat permet l’autoconfiguració.

### Tria una via d’accés durant un tall (objectiu 3.5)

Una fallada d’encaminament talla l’accés al servidor de salt habitual. Passar de la interfície gràfica a SSH per la mateixa ruta fallida no restaura l’accés. Tria una **consola fora de banda** autoritzada i amb un camí independent. Verifica la identitat i el registre de sessions abans del manteniment. Un cop recuperat l’encaminament, prova la gestió dins de banda des del servidor de salt i comprova les consultes de l’API.

### Tria una interfície d’administració (objectiu 3.5)

Usa **SSH** per a una sessió de comandes xifrada, una **interfície gràfica (GUI)** per a una vista interactiva, o una **interfície de programació d’aplicacions (API)** per repetir consultes d’inventari. Una **consola** local permet l’accés directe quan falla la xarxa. El servidor de consola remota encara necessita una ruta cap a l’administrador. Prova la xarxa de gestió abans de confiar-hi per a la recuperació.

### Distingeix reserves i exclusions (objectiu 3.4)

Una impressora necessita una adreça previsible i usa DHCP. Una **reserva** vincula l’adreça amb la identitat del client. Un encaminador configurat manualment no rep cap concessió. Mantén la seva adreça fora del conjunt dinàmic o afegeix una **exclusió**. Comprova la concessió de la impressora i compara la passarel·la i el resolutor rebuts amb les opcions aprovades. Si canvia d’adaptador, comprova l’identificador del client abans de modificar l’àmbit.

### Protegeix la transferència i comprova les vistes del DNS (objectiu 3.4)

El resolutor intern ha de tornar l’adreça privada de l’aplicació. El resolutor públic ha de tornar l’adreça del servei públic. Consulta cada resolutor des de la xarxa prevista i registra la resposta i el TTL. En un DNS amb vistes, les dues respostes són diferents per disseny. Comprova el resolutor del client i la vista abans de canviar cap zona.

Un secundari autoritzat ha de rebre el número de sèrie nou de la zona interna. La signatura de transacció (TSIG) autentica els missatges amb un secret compartit i n’assegura la integritat. Per protegir el contingut durant el trànsit, usa transferència de zona sobre TLS amb autenticació i autorització dels servidors quan es pugui. Verifica el mateix número de sèrie al servidor primari i al secundari i comprova que només els secundaris aprovats facin transferències. La resposta pública és independent. [Especificació de TSIG](https://www.rfc-editor.org/rfc/rfc8945) · [Requisits de transferència de zona sobre TLS](https://www.rfc-editor.org/rfc/rfc9103#section-7.5)

### Comprova DNSSEC amb DNS xifrat (objectiu 3.4) {#check-dnssec-over-encrypted-dns}

El laboratori exigeix una connexió autenticada de DNS sobre HTTPS (DoH) i validació DNSSEC. Tots dos resolutors superen la comprovació de connexió DoH. El resolutor A retorna la resposta esperada per a un registre amb signatura vàlida. Rebutja el registre de prova amb signatura invàlida i registra un error de validació DNSSEC. El resolutor B retorna les dues respostes.

Aprova A per a aquesta política. Anota el resultat de la connexió DoH i els dos resultats DNSSEC per al mateix resolutor. La connexió xifrada confirma la protecció del transport en aquesta prova. Els dos registres signats permeten comprovar si el resolutor aplica la validació.

[Requisits de validació DNSSEC](https://www.rfc-editor.org/rfc/rfc4035#section-5)

## Passos següents

Continua amb [Conceptes de computació al núvol i infraestructura (en anglès)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) o torna al [curs de Network+](/network-plus-start/).

## Laboratori progressiu, etapa 05: serveis de xarxa

Amplia la [topologia compartida del curs](/network-plus-start/#laboratori-progressiu-n10-009) en una còpia aïllada del simulador. Desa l’estat inicial com a `05-before`.

**Munta i comprova.** Crea un diagrama, una configuració, una captura, un registre, una incidència o un informe de prova que tracti DORA i el relé DHCP, resolució recursiva, transferències protegides, vistes DNS, DNSSEC, DoH, DoT, NTP, PTP, NTS, gestió per VPN, servidors de salt i arquitectures. Vincula cada decisió a R1, R2, SW1, SW2, AP1, SRV1 o un dispositiu final. Anota el resultat esperat i el que obtens.

### Introducció de la fallada i recuperació

Apunta el relé DHCP a una adreça incorrecta. Demostra que no hi ha oferta, corregeix l’adreça i renova la concessió del client.

### Localitza on falla una concessió DHCP (objectius 3.4 i 5.3) {#locate-failed-dhcp-lease}

PC-A encara arriba a SRV1 amb una concessió DHCP vigent. PC-B comença sense concessió. Tots dos ports són a la VLAN 10. Fes servir aquests registres per localitzar el primer punt de fallada.

| Observació | Interpretació |
|---|---|
| El `DHCPDISCOVER` de PC-B arriba a R1 per la VLAN 10. | La difusió del client arriba al relé. |
| R1 reenvia la petició a una adreça de servidor incorrecta. | La destinació del relé difereix de l’adreça de SRV1 a la configuració de referència. |
| SRV1 no registra cap petició de PC-B. El grup `USERS` té set adreces lliures. | La fallada es produeix abans que SRV1 assigni una adreça. |

Torna a configurar SRV1 com a destinació del relé al laboratori. Inicia un intercanvi nou a PC-B. Registra la descoberta, l’oferta, la petició i la confirmació (DORA). Compara l’adreça, el prefix, la passarel·la i el servidor DNS amb el pla de xarxa. La connexió de PC-A només acredita el servei d’aquest equip.

[Assignació d’adreces amb DHCP, RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html#section-3.1)

### Lliurament i criteri de superació

Lliura **`05-network-services-connectivity-options-architecture.md`** amb la finalitat, els nodes afectats, el risc i la reversió, les proves de l’estat inicial, de la fallada i de la recuperació, i la confirmació de neteja.

**Superat.** El registre cobreix tots els punts, dona proves del diagnòstic, confirma que el servei torna a funcionar i demostra la neteja.

[Etapa anterior (en anglès)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) | [Etapa següent](/network-plus/routing-technologies-concepts/)

### Procediment reproduïble i exemple emplenat

Activa DHCP a SRV1. Crea el conjunt `USERS` amb passarel·la `10.10.10.1`, DNS `10.10.30.10`, inici `10.10.10.100` i màscara `255.255.255.0`. A R1 G0/1.10, afegeix `ip helper-address 10.10.30.10`. Limita el conjunt a 25 adreces i posa PC-A en mode DHCP. Espera una adreça disponible entre `10.10.10.100` i `10.10.10.124` amb /24. Registra descobriment, oferta, sol·licitud i confirmació (DORA) en mode simulació. Els valors de temps subministrats són `NTPv4 source 10.10.30.10, stratum 3, offset 4 ms`, `NTS cookie accepted, authenticated NTP exchange` i `PTP grandmaster GM1, offset 180 ns`. Per a DoH, DoT, transferències protegides i servidors de salt, empra les dades de disseny. Packet Tracer no ofereix implementacions completes d’aquests mecanismes.

### Referències principals

- [Objectius de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectius vigents de N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
