---
title: "CompTIA Network+ N10-009: Diagnòstic de xarxa i abast del canvi"
date: 2023-07-27
lastmod: 2027-01-01
toc: true
draft: false
description: "Verifica una hipòtesi, limita la reparació i comprova el servei per als usuaris afectats i no afectats."
genre: ["CompTIA Network+", "N10-009", "Xarxes informàtiques", "Curs de certificació"]
tags: ["CompTIA Network+", "N10-009", "Mètode de diagnòstic", "Pràctiques de xarxa", "Diagnòstic de xarxes", "Preparació d’exàmens"]
cover: "/img/cover/An_illustration_depicting_a_network_engineer_u.webp"
coverAlt: "Il·lustració d’un enginyer de xarxes que examina connexions amb una lupa."
coverCaption: "Diagnòstic de problemes de xarxa i verificació del servei"
---

[Torna al curs de Network+](/network-plus-start)

## Introducció

Quan un servei de xarxa deixa de respondre o funciona més lentament, delimita l’abast i comprova les possibles causes. El **diagnòstic de xarxes** et permet **identificar** i **resoldre** l’avaria. Aquest tema presenta el **mètode**, les eines i les comprovacions necessàries.

______

## Identifica el problema

Per **identificar el problema**, **recull informació**, **parla amb els usuaris** i **determina els símptomes**. Demana quan ha començat la incidència i en quins dispositius es reprodueix. Delimita el conjunt de persones i serveis afectats abans de triar què provar.

Registra els dispositius afectats, la configuració i els missatges d’error. Una **documentació ordenada** facilita la **col·laboració** amb l’equip i amb el suport extern.

______

## Formula una hipòtesi sobre la causa probable

Amb la informació recollida, **formula una hipòtesi sobre la causa probable**. Considera diversos enfocaments i utilitza el **model OSI** per situar el problema.

El **model OSI (interconnexió de sistemes oberts)** descriu en capes la comunicació entre dispositius. Les set capes són **física, enllaç de dades, xarxa, transport, sessió, presentació i aplicació**. Relaciona el símptoma amb les capes que podrien explicar-lo.

Si falla la connexió a Internet, revisa possibles errors d’adreçament o encaminament de la **capa de xarxa**. Usa el model per preparar la prova següent.

______

## Posa a prova la hipòtesi

**Posa a prova la hipòtesi** amb una comprovació que permeti **confirmar-la o replantejar-la**. Registra el resultat esperat abans de començar.

Les **eines de diagnòstic de xarxes** inclouen **ping**, **traceroute**, **analitzadors de xarxa** i **escàners de ports**. Fes-les servir dins l’abast establert per comprovar la connectivitat, observar trànsit i detectar resultats anòmals.

**Documenta les troballes** i actualitza la hipòtesi quan canviïn les proves. Una **base de coneixement** amb proves reproduïbles ajuda a **resoldre** incidents semblants més de pressa.

______

## Estableix un pla d’acció

Quan la causa quedi confirmada, **estableix un pla d’acció** amb els passos i recursos necessaris. Avalua els **efectes possibles** del canvi en la xarxa i en els usuaris.

La reparació pot requerir una modificació de la configuració, un recanvi o una actualització. Segueix les **bones pràctiques**, la **normativa aplicable** i les **normes del sector**. Aplica **PCI DSS** als sistemes de pagament inclosos en l’abast i les obligacions de **HIPAA** o **RGPD** quan corresponguin a les dades tractades. Registra els controls i verifica’ls després del canvi. [Requisits de PCI DSS](https://www.pcisecuritystandards.org/standards/pci-dss/) · [Norma de seguretat de HIPAA](https://www.hhs.gov/hipaa/for-professionals/security/index.html) · [Article 32 del RGPD](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32016R0679)

### Planifica una reparació limitada i la seva reversió {#plan-a-scoped-repair}

El registre aprovat del laboratori mostra que un àmbit DHCP ofereix el resolutor DNS equivocat. Un àmbit veí del mateix servidor encara ofereix el resolutor aprovat. El personal de suport té permís per corregir l’àmbit afectat. Quins usuaris podria afectar un canvi de tot el servidor? Quina prova activaria la reversió?

Anota el valor anterior de l’opció i l’àmbit afectat. Canvia només aquest àmbit. Comprova una concessió nova, la resolució de noms i la tasca original de l’usuari. Repeteix la prova de servei des de l’àmbit no afectat. Si el servei empitjora, atura’t i aplica la reversió aprovada. Registra els dos resultats abans de tancar el tiquet.

______

## Aplica la solució o deriva la incidència

**Aplica la solució** acordada i comprova si s’ha recuperat el funcionament esperat.

**Segueix el progrés** del canvi. Si la primera reparació falla, apareixen problemes nous o has superat els teus permisos, **deriva el cas** a un enginyer, al responsable del servei o al suport del proveïdor.

______

## Verifica el funcionament complet

Un cop aplicada la solució, **verifica el funcionament complet**. Comprova la connectivitat, els errors que quedin i el rendiment de la funcionalitat afectada.

Aplica **mesures preventives**. Pots **actualitzar la documentació**, **configurar el monitoratge** o **formar els usuaris** en els passos de comprovació que els corresponen.

______

## Documenta les troballes, les accions, els resultats i les lliçons apreses

**Documenta** els símptomes, les proves, les accions, els resultats i allò que has après. El registre serveix de **referència** i ajuda a la **millora contínua** del servei.

Una **base de coneixement** d’incidències i resolucions evita repetir feina. La documentació també facilita l’**intercanvi de coneixement** dins l’equip.

______

## Repàs del mètode

Segueix una seqüència de comprovacions per reduir el temps d’interrupció i confirmar que s’ha restablert el servei.

Recull informació, formula i contrasta hipòtesis, planifica el canvi, aplica’l, verifica el servei i documenta el resultat.

## Tria per on començar les proves (objectiu 5.1)

PC-A no pot obrir un lloc web a SRV1. Demana què ha canviat, confirma el símptoma i comprova causes senzilles com un cable desconnectat o un nom mal escrit. Obre registres diferents per a errors independents, perquè una reparació no n’oculti un altre.

| Enfocament | Primera comprovació | Què orienta la comprovació següent? |
|---|---|---|
| **De baix a dalt** | Comprova l’enllaç i el cablejat. | Si hi ha enllaç, comprova la VLAN d’accés i la configuració IP. |
| **De dalt a baix** | Llegeix l’error de l’aplicació i compara el nom sol·licitat amb l’esperat. | Un error de nom apunta a la configuració del resolutor i l’accés a DNS. |
| **Divideix el problema** | Prova per adreça IP un servei que accepti aquesta mena de prova. | Si funciona, examina DNS i la configuració de l’aplicació. Si falla, comprova passarel·la, ruta i polítiques de filtratge. |

Un ping fallit admet diverses explicacions. Verifica si la destinació acostuma a respondre a ICMP abans d’atribuir el silenci a una fallada de la ruta.

### Decideix quan derivar una incidència (objectiu 5.1)

Dos usuaris truquen després d’un canvi de taula. Un veu que el llum d’enllaç és apagat. L’altre obre l’aplicació per adreça però rep un error quan hi accedeix pel nom. Obre dos registres i reprodueix cada símptoma al laboratori autoritzat si és possible.

En el primer cas, un cable verificat restableix l’enllaç i l’usuari completa una operació. Anota el canvi, etiqueta el cable defectuós i actualitza l’inventari. En el segon, el resolutor respon amb un valor inesperat. Deriva el cas al responsable de DNS si la modificació de la zona queda fora dels teus permisos. Adjunta la consulta, el registre esperat, la resposta obtinguda, l’hora i l’impacte. Mantén la incidència oberta fins que l’usuari completi l’operació original pel nom.

## Passos següents

Continua amb [Diagnòstic de problemes de cablejat (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) o torna al [curs de Network+](/network-plus-start/).

## Laboratori progressiu, etapa 27: mètode de diagnòstic

Amplia la [topologia compartida del curs](/network-plus-start/#laboratori-progressiu-n10-009) en una còpia aïllada del simulador. Desa l’estat inicial com a `27-before`.

**Munta i comprova:** Crea un diagrama, una configuració, una captura, un registre, una incidència o un informe de prova que tracti l’abast, la seguretat, l’estat inicial, les hipòtesis, les proves, l’autorització, la reversió, la verificació, la confirmació de l’usuari, la derivació i la documentació. Vincula cada decisió a R1, R2, SW1, SW2, AP1, SRV1 o un dispositiu final. Anota el resultat esperat i el resultat observat.

### Introducció de la fallada i recuperació

Utilitza una fallada triada per un company. Prova primer una hipòtesi incorrecta, repara la causa que recolzin les proves i restaura l’estat de partida.

### Lliurament i criteri de superació

Lliura **`27-network-troubleshooting-methodology.md`** amb la finalitat, els nodes afectats, el risc, la reversió, l’evidència abans de la fallada, durant la fallada i després de recuperar el servei, i la confirmació de neteja.

**Superat:** El registre cobreix els temes, aporta proves del diagnòstic, confirma que el servei torna a funcionar i demostra la neteja.

[Etapa anterior](/network-plus/network-plus-course-network-software-tools-commands/) | [Etapa següent (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/)

### Procediment reproduïble i inici d’incidència emplenat

Provoca una fallada de laboratori posant la passarel·la de PC-A a `10.10.10.254`. Compara-la amb l’estat inicial. Si la prova directa per adreça falla, investiga la ruta de xarxa abans que el DNS. Exemple de registre: `scope PC-A beyond local subnet, safety no production access, baseline gateway 10.10.10.1, direct-IP test failed, observed gateway 10.10.10.254, gateway mismatch supported by ipconfig`. Corregeix la passarel·la, comprova SRV1 i el bucle de retorn de R2, anota la confirmació de l’usuari i restaura el fitxer de partida.

### Decideix si pots tancar la incidència (objectiu 5.1)

Utilitza aquests resultats proporcionats per a una seu simulada. SRV1 serveix `portal.lab.example` i respon habitualment a ICMP. Quan la passarel·la de PC-A torna a ser `10.10.10.1`, PC-A arriba a SRV1 a `10.10.30.10` i al bucle de retorn de R2 a `198.51.100.1`. L’usuari encara rep un error de resolució de nom. Marca la connectivitat IP com a recuperada i mantén la incidència oberta. Compara el servidor DNS configurat i el registre esperat amb la resposta real. Deriva-ho al responsable de DNS si la correcció supera els teus permisos.

El responsable de DNS corregeix el registre de prova. PC-A ja resol el nom de SRV1 i l’usuari completa l’operació original. Anota el resultat i l’hora de la comprovació d’adreça, la resposta de nom corregida, el resultat de l’aplicació i la confirmació de l’usuari. Actualitza les notes de partida o l’alerta de discrepància de passarel·la. Tanca la incidència després de desar les proves de recuperació i de neteja.

### Referències principals

- [Objectius de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectius vigents de N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
