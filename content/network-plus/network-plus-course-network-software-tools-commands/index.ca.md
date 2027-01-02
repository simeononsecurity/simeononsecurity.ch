---
title: "CompTIA Network+ N10-009: Eines de xarxa, recuperació i veïns d’enllaç"
date: 2023-07-29
toc: true
draft: false
description: "Comprova la passarel·la i compara els registres LLDP dels dos extrems abans de determinar si el cablejat és incorrecte."
genre: ["CompTIA Network+", "N10-009", "Xarxes informàtiques", "Curs de certificació"]
tags: ["CompTIA Network+", "N10-009", "Eines de xarxa", "Pràctiques de xarxa", "Diagnòstic de xarxes", "Preparació d’exàmens"]
cover: /img/cover/An_engaging_cartoon-style_illustration_showing_a_network_professional.webp
coverAlt: Una il·lustració atractiva en estil dibuixos animats que mostra un professional de xarxa utilitzant amb confiança diverses eines i comandes per resoldre problemes en una xarxa.
coverCaption: Potencia les teves habilitats per resoldre problemes de xarxa!
lastmod: 2027-01-02
archive-genres: ["Anàlisi WiFi", "Captura de Paquets", "Certificació CompTIA Network+", "Configuració de Xarxa", "Eines de Xarxa", "Prova d'Amplada de Banda", "Utilitats de Línia de Comandes"]
archive-tags: ["Analitzador de Protocols", "Analitzador NetFlow", "arp", "Certificació Network Plus", "Documentació i Formació", "Eines de Línia de Comandes", "Eines de Programari de Xarxa", "Emulador de Terminal", "Escàner IP", "hostname", "ipconfig", "iperf", "netstat", "nslookup", "ping", "Prova de Velocitat d'Amplada de Banda", "route", "Servidor TFTP", "show config", "show interface", "show route", "Taules de Ruteig", "traceroute"]
---

{{< section-alias "fes-clic-aquí-per-tornar-a-la-pàgina-del-curs-network-plus" >}}

[Fes Clic Aquí per Tornar a la Pàgina del Curs Network Plus](/network-plus-start)

En l'àmbit de les xarxes, disposar de les **eines de programari de xarxa** i les **eines de línia de comandes** adequades pot marcar una diferència significativa per resoldre problemes i gestionar xarxes de manera efectiva. Tant si et prepares per a l'Examen de Certificació CompTIA Network+ com si simplement vols millorar les teves habilitats en xarxes, entendre aquestes eines i comandes és essencial. En aquest article, explorarem les eines clau de programari de xarxa i les eines de línia de comandes que tot professional de xarxa hauria de conèixer.

## Introducció

Els professionals de xarxes confien en una varietat d'eines de programari i utilitats de línia de comandes per diagnosticar problemes de xarxa, analitzar el trànsit de xarxa i configurar dispositius de xarxa. Aquestes eines ajuden a monitorar el rendiment de la xarxa, identificar colls d'ampolla i garantir un funcionament fluid de la xarxa. Anem a aprofundir en algunes de les eines de programari de xarxa i eines de línia de comandes més essencials i àmpliament utilitzades a la indústria.

______

## Eines de Programari de Xarxa

| Eina/Comanda | Descripció |
|--------------|-------------|
| **Analitzador WiFi** | Un analitzador WiFi és una eina utilitzada per examinar i optimitzar xarxes sense fils. Proporciona informació detallada sobre punts d'accés propers, intensitat del senyal, interferències de canal i altres mètriques rellevants. Utilitzant un analitzador WiFi, els administradors de xarxa poden identificar els millors canals per a les seves xarxes sense fils, detectar fonts d'interferència i optimitzar el rendiment del WiFi. |
| **Analitzador de Protocols / Captura de Paquets** | Un analitzador de protocols (també conegut com a eina de captura de paquets) s'utilitza per capturar i analitzar el trànsit de xarxa a nivell de paquets. Permet als professionals de xarxa inspeccionar paquets individuals, analitzar protocols, resoldre problemes de xarxa i realitzar avaluacions de seguretat de xarxa. Els analitzadors de protocols populars inclouen Wireshark i tcpdump, que ofereixen funcions àmplies per capturar i analitzar paquets de xarxa. |
| **Prova de Velocitat d'Amplada de Banda** | Una prova de velocitat d'amplada de banda mesura la velocitat i qualitat d'una connexió a internet. Ajuda a avaluar el rendiment de la xarxa i identificar possibles limitacions d'amplada de banda. Eines com Ookla Speedtest i Fast.com s'utilitzen habitualment per mesurar velocitats de pujada i baixada, latència i altres mètriques de rendiment de xarxa. |
| **Escàner de Ports** | Un escàner de ports és una eina de xarxa utilitzada per descobrir ports oberts en un sistema objectiu. Permet als administradors de xarxa avaluar la seguretat de la seva xarxa identificant ports oberts que podrien ser vulnerables a atacs. Nmap és una eina popular i potent d'escaneig de ports que pot escanejar ports oberts, detectar serveis que s'executen en aquests ports i proporcionar informació sobre possibles vulnerabilitats. |
| **Servidor Trivial File Transfer Protocol (TFTP)** | Un servidor Trivial File Transfer Protocol (TFTP) permet una transferència fàcil de fitxers entre dispositius de xarxa. S'utilitza habitualment per transferir fitxers de configuració, actualitzacions de firmware i altres fitxers relacionats amb la xarxa. Tftpd32 i SolarWinds TFTP Server són programaris de servidor TFTP àmpliament utilitzats. |
| **Analitzadors NetFlow** | Els analitzadors NetFlow recullen i analitzen dades de flux dels dispositius de xarxa per proporcionar informació sobre patrons de trànsit, ús d'amplada de banda i rendiment d'aplicacions. Ajuden en la monitorització de xarxa, planificació de capacitat i resolució de problemes. Eines com SolarWinds NetFlow Traffic Analyzer i PRTG Network Monitor ofereixen capacitats completes d'anàlisi NetFlow. |
| **Emulador de Terminal** | Un emulador de terminal permet als professionals de xarxa accedir i gestionar dispositius remots utilitzant interfícies de línia de comandes (CLI). Proporciona una interfície basada en text per configurar i resoldre problemes dels dispositius de xarxa. Emuladors de terminal populars inclouen PuTTY (per a Windows) i Terminal (integrat per a macOS i Linux). |
| **Escàner IP** | Un escàner IP s'utilitza per descobrir hosts i dispositius actius en una xarxa. Escaneja un rang d'adreces IP per identificar dispositius que estan en línia actualment. Advanced IP Scanner i Angry IP Scanner són eines populars d'escaneig IP que proporcionen informació sobre els dispositius descoberts, com ara adreça IP, adreça MAC i ports oberts. |

### Tria el mètode de transferència per preparar dispositius (objectiu 1.4)

Un punt d’accés antic llegeix una imatge d’arrencada pública per TFTP. A la captura autoritzada, la petició inicial va al port UDP 69 i el servidor respon des d’un port triat per a la transferència. TFTP no autentica usuaris ni xifra dades. Limita l’excepció a lectura des de la xarxa d’aprovisionament. Transfereix les configuracions amb credencials per un servei xifrat i autenticat. Abans d’aprovar el canvi, verifica la imatge i comprova que es denega l’accés des de fora de la xarxa d’aprovisionament. [Especificació TFTP, RFC 1350](https://www.rfc-editor.org/rfc/rfc1350)


______

## Eines de Línia de Comandes

| Eina/Comanda | Descripció |
|--------------|-------------|
| **Ping** | La comanda ping és una eina fonamental per a la resolució de problemes de xarxa que s'utilitza per provar la connectivitat entre dispositius. Envia un missatge ICMP Echo Request a una adreça IP de destinació i espera una resposta ICMP Echo Reply. Analitzant el temps de resposta del ping i la taxa d'èxit, els administradors de xarxa poden determinar si un dispositiu és accessible i avaluar la latència de la xarxa. |
| **ipconfig / ifconfig / ip** | La comanda ipconfig a Windows, la comanda ifconfig a Linux i macOS, i la comanda ip a distribucions modernes de Linux s'utilitzen per veure i configurar les interfícies de xarxa d'un dispositiu. Proporcionen informació sobre adreces IP, màscares de subxarxa, passarel·les per defecte i altres paràmetres de les interfícies de xarxa. |
| **nslookup / dig** | La comanda nslookup a Windows i la comanda dig a Linux i macOS s'utilitzen per consultar servidors DNS (Domain Name System) i obtenir informació sobre noms de domini, adreces IP i altres registres DNS. Aquestes comandes ajuden a resoldre problemes de DNS i a verificar configuracions DNS. |
| **traceroute / tracert** | La comanda traceroute a Linux i macOS, i la comanda tracert a Windows, s'utilitzen per rastrejar la ruta que prenen els paquets des d'un dispositiu d'origen fins a un dispositiu de destinació. Mostra els routers intermedis i els seus temps de resposta, ajudant els administradors de xarxa a identificar latència i problemes de ruteig. |
| **arp** | La comanda arp mostra i modifica la memòria cau del Protocol de Resolució d'Adreces (ARP), que associa adreces IP amb adreces MAC en una xarxa local. Ajuda a resoldre problemes de connectivitat i conflictes d'adreces MAC. |
| **netstat** | La comanda netstat proporciona informació sobre connexions de xarxa, ports en escolta i estadístiques de xarxa en un dispositiu. Ajuda a monitoritzar l'activitat de xarxa, identificar ports oberts i resoldre problemes de xarxa. |
| **hostname** | La comanda hostname mostra el nom d'amfitrió d'un dispositiu. És útil per identificar dispositius en una xarxa i es pot utilitzar en diverses tasques d'administració de xarxa. |
| **route** | La comanda route s'utilitza per veure i modificar la taula de rutes d'un dispositiu. Mostra la taula de rutes IP, que conté informació sobre destinacions de xarxa i els routers següents associats. Aquesta comanda és crucial per resoldre problemes de ruteig i configurar rutes estàtiques. |
| **telnet** | La comanda telnet permet als professionals de xarxa establir una sessió de línia de comandes amb un dispositiu remot. S'utilitza habitualment per a la gestió remota, configuració i resolució de problemes de dispositius de xarxa. |
| **tcpdump** | La comanda tcpdump és una eina potent de captura de paquets disponible a Linux i macOS. Captura paquets de xarxa i permet una anàlisi detallada del trànsit de xarxa. Tcpdump ofereix opcions extenses de filtratge per centrar-se en protocols o condicions de xarxa específiques. |
| **nmap** | Nmap és una eina versàtil d'escaneig de xarxa utilitzada per a la descoberta d'amfitrions, enumeració de serveis i detecció de vulnerabilitats. Pot escanejar xarxes grans i proporciona informació detallada sobre amfitrions descoberts, ports oberts i serveis en execució. |


______

## Comandes bàsiques de la plataforma de xarxa

A més de les eines de línia de comandes esmentades anteriorment, els administradors de xarxa sovint utilitzen comandes específiques de la plataforma per gestionar i resoldre problemes dels dispositius de xarxa. Aquí tens algunes comandes bàsiques de plataforma de xarxa habituals:

| Eina/Comanda | Descripció |
|--------------|-------------|
| **`show interface`** | La comanda `show interface` mostra informació detallada sobre les interfícies de xarxa d'un dispositiu. Proporciona estadístiques, paràmetres de configuració i l'estat operatiu de cada interfície. Aquesta comanda és útil per diagnosticar problemes relacionats amb les interfícies i monitoritzar el rendiment d'aquestes. |
| **`show config`** | La comanda `show config` s'utilitza per veure la configuració d'un dispositiu de xarxa. Mostra la configuració activa, incloent configuracions d'interfícies, protocols de ruteig, llistes de control d'accés (ACL) i altres configuracions específiques del dispositiu. Els administradors de xarxa utilitzen sovint aquesta comanda per verificar configuracions i resoldre problemes relacionats amb la configuració. |
| **`show route`** | La comanda `show route` mostra la taula de rutes d'un dispositiu de xarxa. Mostra les rutes que el dispositiu ha après i els routers següents associats. Els administradors de xarxa confien en aquesta comanda per verificar la informació de ruteig, resoldre problemes de ruteig i assegurar un encaminament correcte dels paquets. |

**Configuració (5.5).** A la taula, `show config` depèn de la plataforma. Al Cisco IOS, `show running-config` mostra la configuració activa i `show startup-config` la desada per a l’arrencada. Una diferència explica per què un canvi es pot perdre en reiniciar.

**Commutador (5.5).** L’examen indica `show mac-address-table`. Molts commutadors Cisco fan servir `show mac address-table`. Compara l’adreça MAC apresa, la VLAN i el port amb l’assignació del port d’accés a `show vlan`. Si l’estació ha de ser a la VLAN 30 però totes dues vistes situen el port a la VLAN 20, revisa l’assignació abans de canviar els paràmetres IP de l’estació.

______

## Consideracions en l'ús d'eines i comandes de programari de xarxa

Tot i que les eines de programari de xarxa i les utilitats de línia de comandes són recursos valuosos per als professionals de xarxa, és important tenir en compte algunes consideracions:

### Revisió de la configuració del dispositiu

Abans d'utilitzar eines i comandes de programari de xarxa, assegura't que tens els permisos i drets d'accés necessaris als dispositius que gestiones. És fonamental revisar les configuracions dels dispositius i entendre l'impacte potencial de qualsevol canvi o comanda que executis.

### Taules de rutes

Quan analitzis el trànsit de xarxa o resolguis problemes de ruteig, entendre la taula de rutes dels teus dispositius de xarxa és essencial. La taula de rutes determina com s'encaminen els paquets en una xarxa, i tenir informació precisa i actualitzada és crucial per a una gestió efectiva de la xarxa.

### Documentació i formació

Les eines de programari de xarxa i les utilitats de línia de comandes sovint disposen de documentació extensa i recursos de formació. Aprofita aquests recursos per familiaritzar-te amb les funcions i capacitats de les eines que utilitzes. Els candidats a l'examen CompTIA Network+ poden consultar els objectius oficials de l'examen i materials d'estudi per a una cobertura detallada de les eines i comandes de xarxa.

## Seqüència repetible per diagnosticar un servei

1. Comprova la interfície i l’adreça assignada. (`ipconfig /all`, `ip addr`)
2. Prova la passarel·la local. (`ping <gateway-address>`)
3. Prova una destinació IP aprovada sense dependre del DNS. (`ping <approved-test-address>`)
4. Comprova el nom amb un resolutor conegut i compara la resposta esperada. (`nslookup example.com`, `dig example.com`)
5. Consulta la taula d’encaminament i traça el camí. (`route`, `ip route`, `tracert example.com`, `traceroute example.com`)
6. Comprova quins processos escolten als ports locals. (`netstat -ano`, `ss -tulpn`)
7. Defineix una pregunta i l’abast abans de capturar paquets. (Wireshark, `tcpdump`)

## Tria de l’eina segons la pregunta

| Pregunta | Primera eina | Comprovació posterior |
|---|---|---|
| **La configuració local de l’equip és correcta?** | `ipconfig`, `ip`, `ifconfig` | Compara l’adreça, el prefix, la passarel·la i el DNS amb el pla de xarxa. |
| **Hi ha una ruta cap a la destinació?** | Windows [`route print`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/route_ws2008) · Linux `ip route` | Comprova el prefix coincident i el salt següent. Fes una traça per veure quins salts responen. |
| **El DNS respon?** | `nslookup`, `dig` | Consulta un resolutor conegut i compara la resposta amb la del servidor autoritatiu. |
| **Quin servei escolta localment?** | `netstat`, `ss` | Associa el port amb el procés i confirma qui és responsable del servei. |
| **Què ha passat per la interfície?** | Wireshark, `tcpdump` | Desa una captura breu en format pcapng i anota el filtre. |
| **Quins equips exposen el servei?** | Nmap | Limita la comprovació als sistemes autoritzats. |

El salt tres no respon, però el quatre i la destinació sí. El trànsit d’aquest registre va continuar. Alguns encaminadors limiten respostes ICMP. Verifica el servei amb una petició pròpia abans d’informar d’una avaria. [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-4.3.2.8)

[Microsoft nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) · [Microsoft netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat) · [Manual oficial de Nmap](https://nmap.org/book/man.html). Anota l’hora de l’observació, la interfície, l’adreça d’origen, la destinació, l’ordre i el resultat.

______

## Conclusió

Les eines de programari de xarxa i les utilitats de línia de comandes tenen un paper vital en la resolució de problemes, anàlisi i configuració de xarxes. Explorant i entenent aquestes eines, els professionals de xarxa poden gestionar i mantenir xarxes de manera eficient, assegurant un rendiment i una fiabilitat òptims. Tant si et prepares per a la Certificació CompTIA Network+ com si vols millorar les teves habilitats en xarxes, dominar aquestes eines t'empoderarà en el teu camí professional.

## Referències

- [Wireshark](https://www.wireshark.org/)
- [tcpdump](https://www.tcpdump.org/)
- [Ookla Speedtest](https://www.speedtest.net/)
- [Fast.com](https://fast.com/)
- [Nmap](https://nmap.org/)
- [SolarWinds NetFlow Traffic Analyzer](https://www.solarwinds.com/netflow-traffic-analyzer)
- [PRTG Network Monitor](https://www.paessler.com/prtg)
- [PuTTY](https://www.putty.org/)
- [Advanced IP Scanner](https://www.advanced-ip-scanner.com/)
- [Angry IP Scanner](https://angryip.org/)
- [Tftpd32](https://tftpd32.jounin.net/)
- [SolarWinds TFTP Server](https://www.solarwinds.com/free-tools/free-tftp-server)
- [Objectius de l'examen CompTIA Network+](https://www.comptia.org/certifications/network)
- [Referència d’ordres de Windows: nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup)
- [Referència d’ordres de Windows: netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat)
- [Manual oficial de Nmap](https://nmap.org/book/man.html)
- [Objectius vigents de CompTIA Network+ N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Comparar protocols de descobriment de veïns (objectiu 5.5)

LLDP és el protocol de descobriment de capa d’enllaç de l’IEEE, independent del fabricant. CDP és el protocol de descobriment propietari de Cisco. Un cop actius, tots dos anuncien als veïns la identitat, el port i les capacitats del dispositiu. Tria un protocol compatible amb els dos extrems, comprova la correspondència dels ports i aplica la política abans d’activar el descobriment en segments no fiables.

### Verifica un enllaç ascendent pels dos extrems {#verify-uplink-neighbor}

El registre de cablejat aprovat indica una connexió entre els commutadors A i B. Un registre LLDP recent a l’enllaç ascendent indica el commutador C. El commutador C també indica el commutador A al port corresponent. Compara les interfícies locals i els identificadors de port remot anunciats amb el registre de cablejat. Una entrada de veí antiga o una sola etiqueta de port aporta menys informació.

Registra la discrepància de topologia i demana al responsable de xarxa que segueixi el cable aprovat abans de fer canvis. Després de la correcció, comprova que els dos commutadors indiquen el veí i el port previstos. [Referència de Cisco per supervisar LLDP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/int_hw/b_1718_int_and_hw_9300_cg/configuring_lldp__lldp_med__and_wired_location_service.html)

## Interpretar dades d’alimentació i de resolució d’adreces (objectiu 5.5)

**Alimentació.** Als commutadors PoE compatibles, la família `show power` mostra dades d’alimentació. A Cisco Catalyst, `show power inline` indica la potència total disponible, el consum i l’estat dels ports. Dels 120 W ja n’hi ha 110 W d’assignats. Un punt d’accés nou demana 15 W, és a dir, 5 W més que els 10 W restants. Comprova el límit del port i el motiu del rebuig abans de sospitar del cable.

**Veïns.** En un encaminador compatible, usa `show arp` per comparar cada adreça IPv4 amb la física i la interfície local. Després d’accedir a SRV1 per R1, PC-A hauria de conèixer la MAC de la passarel·la local. R1 resol l’adreça del servidor a la VLAN de servidors connectada directament. L’absència d’una entrada abans del trànsit diu poc. Repeteix la comprovació després d’un intent de connexió autoritzat.

Si el simulador no admet PoE, practica amb aquestes xifres. Distingeix el càlcul de les dades observades al dispositiu.

### Triar proves davant d’una fallada unidireccional (objectiu 5.5)

El gràfic mostra peticions sense respostes. El responsable del servei confirma transaccions correctes. Comprova el punt d’observació abans de concloure que es perden paquets.

| Pregunta | Prova adient |
|---|---|
| El monitor ha registrat tots dos sentits? | Compara els ports d’origen i els sentits de duplicació del commutador amb el camí documentat. Una destinació saturada perd còpies encara que el trànsit de producció arribi bé. |
| Hi ha una còpia dedicada del trànsit de l’enllaç? | Un punt d’accés de prova (TAP) copia el trànsit per analitzar-lo. Alguns separen els sentits en sortides diferents. Comprova les dues entrades al registre de monitoratge autoritzat. |
| El cable arriba a la presa prevista? | Un generador de tons i una sonda identifiquen el tram. Un comprovador verifica el mapa de fils. Cap d’aquests instruments detecta interferències de ràdio. |
| El canal sense fil està ocupat? | Un analitzador Wi-Fi mostra les xarxes properes, els canals i els nivells de senyal. Compara les dades amb els comptadors de temps d’ocupació del medi del punt d’accés. Una prova de velocitat mesura el cabal al camí triat. |

**Decisió.** A l’exemple, el monitor només ha registrat el sentit de les peticions. Documenta el buit de monitoratge i compara una mostra bidireccional autoritzada amb la mateixa transacció al registre de l’aplicació. Desa només les dades autoritzades.

## Passos següents {#next-steps}

Continueu amb [Diagnòstic de problemes generals de xarxa (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) i torneu al [curs Network+](/network-plus-start/).

## Laboratori progressiu, etapa 26: eines de xarxa

Obre la [topologia compartida](/network-plus-start/#laboratori-progressiu-n10-009) en una còpia aïllada del simulador. Desa `26-before`.

**Objectiu i tasques.** Crea una carpeta de proves amb marques de temps UTC. Anota adreces, memòria cau de veïns, rutes, DNS, sòcols i proves de camí. Inclou un flux autoritzat i el resultat donat per a SRV1. Inclou plataforma, ordre, resultat esperat, resultat observat i interpretació.

### Evidència esperada {#expected-evidence}

Deseu les sortides de les ordres, les dades dels paquets, els comptadors o els diagrames que acreditin cada resultat. Compareu les observacions amb la topologia i el pla d’adreçament. Expliqueu les discrepàncies abans de modificar l’estat del laboratori.

### Avaria i recuperació

Posa a PC-A una passarel·la predeterminada incorrecta. Comprova separadament l’enllaç local, la ruta, el DNS i el servei. Recupera la passarel·la, prova el servei i atura la captura.

### Lliurament i criteri de superació

Lliura **`26-tool-transcript.txt`** amb l’objectiu, els nodes, el risc, la reversió, les proves abans, durant i després de l’avaria i la confirmació de neteja.

**Superat:** Justifica el diagnòstic amb comprovacions acotades al laboratori. Indica les ordres executades i identifica els registres que sustenten el diagnòstic. Repeteix la prova del servei després del restabliment i anota el resultat.

[Etapa anterior (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) | [Etapa següent](/network-plus/network-troubleshooting-methodology/)

### Procediment repetible

Executa `ipconfig /all`, `arp -a`, `ping 10.10.30.10`, `tracert 198.51.100.1` i `nslookup app.lab.example` a la consola de PC-A de Packet Tracer. Empra les ordres `show` de la topologia compartida a l’encaminador i al commutador. Registra paquets en **mode de simulació**. La línia donada `10.10.30.10 tcp/80 open http` descriu un servei observat. Per confirmar una vulnerabilitat caldrien proves addicionals.

### Referències principals

- [Objectius de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectius vigents del N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Nmap](https://nmap.org/book/man.html)
