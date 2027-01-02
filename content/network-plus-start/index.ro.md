---
title: "Curs CompTIA Network+ N10-009 și laboratoare de depanare a rețelelor"
date: 2023-07-28
toc: true
draft: false
description: "Exersează depanarea N10-009 cu laboratoare progresive, o probă finală cu trei defecțiuni, transcrieri și un exercițiu de rutare de întoarcere IPv6."
lastmod: 2027-01-02
genre: ["CompTIA Network+", "N10-009", "Rețelistică", "Curs de certificare"]
tags: ["CompTIA Network+", "N10-009", "laborator de rețea", "concepte de rețea", "implementare de rețea", "operațiuni de rețea", "securitate de rețea", "depanare rețea", "pregătire examen"]
course_landing: true
course_keywords: ["depanare rețea"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_holding_a_Network.webp"
coverAlt: "Ilustrație de desen animat cu o persoană care ține o insignă de certificare Network+, înconjurată de dispozitive de rețea și cabluri, reprezentând cursul de stăpânire Network+."
coverCaption: "Consolidează-ți cariera în rețelistică"
---

**Examenul N10-009 are cinci domenii.** Folosește obiectivele oficiale pentru a verifica fiecare subiect înainte de a-ți programa examenul. Acest curs este un ghid de studiu, nu un înlocuitor pentru practica de configurare supravegheată.

| Domeniu | Pondere | Focus de studiu |
|---|---:|---|
| **Concepte de rețelistică** | 23% | Protocoale, adresare, porturi și arhitectură |
| **Implementare de rețea** | 20% | Rutare, comutare, wireless și instalare fizică |
| **Operațiuni de rețea** | 19% | Monitorizare, documentație, servicii și recuperare |
| **Securitate de rețea** | 14% | Acces, segmentare, întărire și amenințări |
| **Depanare de rețea** | 24% | Metodă, izolarea defectelor, instrumente și dovezi |

## Resurse

Consultă [N10-009, versiunea 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652) pentru denumirile actuale ale subiectelor. Linkul AzureEdge de mai jos duce la versiunea 4.0.

- [Sfaturi pentru promovarea examenelor CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [Test de practică Network+](/network-plus-practice-test/)
- [Obiectivele oficiale ale examenului Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Videoclipurile Network Plus ale lui Professor Messer](https://www.youtube.com/watch?v=As6g6IXcVa4&list=PLG49S3nxzAnlCJiCrOYuRYb6cne864a7G/)
- [Resurse suplimentare de învățare](/recommendations/learning_resources/)

## Domeniul 1: Concepte de rețelistică (23%)

{{< figure src="networking-fundamentals-osi-model.webp" alt="Un grafic informativ care afișează noduri de rețea interconectate și ilustrează straturile modelului OSI și funcțiile lor. Fiecare strat are un cod de culoare și o etichetă, creând un ghid vizual pentru înțelegerea straturilor și a interacțiunilor lor." caption="Parcurgerea straturilor de rețea: un ghid vizual al fundamentelor modelului OSI." >}}

### [urmărirea pachetelor OSI și rețele virtuale](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) {#introducere-în-fundamentele-rețelisticii}

- Introducere în importanța fundamentelor rețelisticii
- Prezentare generală a modelului OSI și a conceptelor de încapsulare
- Explorarea topologiilor de rețea și a caracteristicilor lor
- Explicație detaliată a celor șapte straturi ale modelului OSI
- Funcții, protocoale și exemple asociate fiecărui strat
- Sublinierea rolului încapsulării în transmisia datelor
- Explorarea diverselor topologii de rețea: magistrală, stea, inel, mesh și hibridă
- Avantaje, dezavantaje și cazuri de utilizare pentru fiecare topologie
- Discuție despre impactul topologiei asupra performanței rețelei și a toleranței la defecte
- Compararea LAN, WAN, MAN, PAN și WLAN
- Înțelegerea sferei și a cazurilor de utilizare tipice pentru fiecare tip de rețea
- Diferențierea între rețelele client-server și peer-to-peer
- Urmărirea ICMP și HTTP printr-un router, verificarea restabilirii legăturii și compararea proiectelor de rețea moderne

[Identifică o atribuire VLAN greșită](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#find-virtual-switch-vlan-mismatch)

[Verifică ce protejează un tunel GRE (obiectivele 1.4 și 1.8)](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#verify-gre-forwarding-and-ipsec-protection)

### [Cabluri, conectori și adresare IP (în engleză)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) {#cabluri-conectori-și-adresare-ip}

- Prezentare generală a tipurilor de cabluri și a utilizării lor potrivite
- Explicarea conectorilor, a standardelor de terminare și a tipurilor de fibră
- Configurarea subrețelelor și înțelegerea schemelor de adresare IP

### [Porturi, protocoale și servicii de rețea (în engleză)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) {#porturi-protocoale-și-servicii-de-rețea}

- Explicarea porturilor și protocoalelor comune și a aplicațiilor lor
- Introducerea alternativelor criptate pentru comunicare sigură
- Înțelegerea tipurilor de protocol IP și a diferenței între orientat pe conexiune și fără conexiune

### [Servicii de rețea, DHCP, DNS și timp securizat](/network-plus/network-services-connectivity-options-architecture/) {#servicii-de-rețea-opțiuni-de-conectivitate-și-arhitectură}

- Explorarea serviciilor DHCP, DNS și NTP și a funcționalității lor
- [Compararea înregistrărilor clientului, releului și serverului la o atribuire DHCP eșuată](/network-plus/network-services-connectivity-options-architecture/#locate-failed-dhcp-lease)
- [Verifică vechimea, abaterea și autentificarea unei probe de timp](/network-plus/network-services-connectivity-options-architecture/#verify-authenticated-time-source)
- [Verifică DNSSEC pe o conexiune criptată](/network-plus/network-services-connectivity-options-architecture/#check-dnssec-over-encrypted-dns)
- [Diagnostichează un răspuns DNS negativ din cache](/network-plus/network-services-connectivity-options-architecture/#diagnose-cached-negative-dns-answer)
- Înțelegerea arhitecturii de rețea de bază pentru companii și centre de date
- Rezumatul conceptelor de cloud și al opțiunilor de conectivitate
- Explicarea diferitelor tipuri de conexiuni în rețelele de stocare
- Discuție despre tehnologiile Fibre Channel, FCoE și iSCSI

### [Servicii de calcul în cloud și infrastructură (în engleză)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) {#concepte-de-cloud-computing-și-infrastructură}

- Înțelegerea modelelor de implementare: public, privat, hibrid și comunitar
- Explicarea modelelor de servicii: SaaS, IaaS, PaaS și DaaS
- Introducere în infrastructura ca cod și importanța ei în automatizare
- Explorarea implicațiilor de securitate în cloud computing și multitenancy
- Înțelegerea conceptelor de elasticitate și scalabilitate în rețele
- Sublinierea importanței măsurilor de securitate a rețelei


## Domeniul 2: Implementare de rețea (20%)

{{< figure src="network-devices-management.webp" alt="O imagine care arată un tehnician de rețea administrând un panou de control cu diverse dispozitive de rețea, precum routere, switchuri și puncte de acces. Tehnicianul conectează cabluri, configurează setări și optimizează performanța rețelei. Dispozitivele sunt etichetate și codificate cromatic pentru claritate." caption="Stăpânirea rețelei: administrarea eficientă a dispozitivelor de rețea." >}}

### [Introducere în dispozitivele de rețea (în engleză)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) {#introducere-în-dispozitivele-de-rețea}

- Prezentare generală a dispozitivelor de rețea și a rolurilor lor
- Explicarea switchurilor de nivel 2, a routerelor, huburilor, punctelor de acces etc.
- Compararea diverselor dispozitive de rețea și a caracteristicilor lor

### [Tehnologii și concepte de rutare](/network-plus/routing-technologies-concepts/)

- [Verifică întârzierea în coada de ieșire](/network-plus/routing-technologies-concepts/#verify-egress-queue-delay)

- Înțelegerea protocoalelor de rutare dinamică: RIP, OSPF, EIGRP, BGP
- Explicarea protocoalelor de rutare link-state, distance-vector și hibride
- Configurarea și utilizarea rutării statice și a rutelor implicite

### [Cozi QoS, modelarea și limitarea traficului (în engleză)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) {#gestionarea-lățimii-de-bandă-și-qos}

- [Calculează datele acumulate în coadă la un vârf de trafic și alege cum limitezi rata (în engleză)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

- Introducere în gestionarea lățimii de bandă și modelarea traficului
- Explicarea principiilor și tehnicilor de calitate a serviciului (QoS)
- Implementarea QoS pentru prioritizarea traficului de rețea

### [Funcții și configurații de comutare Ethernet (în engleză)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) {#funcții-și-configurații-de-comutare-ethernet}

- Configurarea și implementarea VLAN-urilor și a VLAN-urilor de voce
- Explicarea configurațiilor de port, a etichetării și a agregării
- Implementarea securității porturilor, a mirroring-ului și a cadrelor jumbo

### [Asocieri ARP și verificarea conflictelor IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) {#address-resolution-protocol-arp-și-neighbor-discovery-protocol}

- Înțelegerea ARP și a rolului său în rezolvarea adreselor IP către adrese MAC
- Explicarea Neighbor Discovery Protocol (NDP) în rețelele IPv6
- Depanarea problemelor frecvente legate de ARP și NDP

[Compară dovezile ARP pentru DHCP și adrese statice](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#compare-dai-binding-evidence)

[Verifică revenirea după un conflict de adrese IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#verify-ipv6-address-conflict)

### [Standarde și tehnologii fără fir](/network-plus/network-plus-course-wireless-standards-technologies/) {#standarde-și-tehnologii-wireless}

- Explorarea diferitelor standarde 802.11: a, b, g, n, ac, ax
- Frecvențe, rază de acoperire și agregare de canale în rețelele wireless
- Prezentare generală a tipurilor de antene, a standardelor de criptare și a configurațiilor SSID

### [Tehnologii celulare și comunicații fără fir (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) {#tehnologii-celulare-și-comunicații-wireless}

- Înțelegerea tehnologiilor celulare: CDMA, GSM, LTE, 3G, 4G, 5G
- Explorarea conceptelor MIMO și MU-MIMO în comunicațiile wireless
- Analiza progreselor și a implicațiilor rețelelor celulare


## Domeniul 3: Operațiuni de rețea (19%)

{{< figure src="network-performance-monitoring.webp" alt="O imagine care prezintă un centru de operațiuni de rețea (NOC) cu mai multe ecrane ce afișează valori de performanță în timp real, jurnale și date de la senzori de mediu. Tehnicienii monitorizează și administrează performanța rețelei și rezolvă problemele apărute. NOC-ul este bine organizat și dotat cu instrumente avansate de monitorizare." caption="Optimizarea performanței rețelei: în interiorul centrului de operațiuni de rețea (NOC)." >}}

### [Monitorizarea și gestionarea performanței (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/) {#monitorizarea-și-gestionarea-performanței}
- Introducere în valorile de performanță și senzori
- Înțelegerea valorilor de performanță ale dispozitivului și ale șasiului
- Monitorizarea temperaturii, a utilizării CPU și a memoriei
- Valori de rețea: lățime de bandă, latență și jitter
- Prezentare generală a SNMP (protocol simplu de administrare a rețelei)
- Utilizarea trapurilor, a OID-urilor și a MIB-urilor pentru monitorizare

### [Jurnale de rețea și înregistrarea în jurnal (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/) {#jurnale-de-rețea-și-înregistrarea-în-jurnal}
- Importanța jurnalelor dispozitivelor de rețea
- Revizuirea jurnalelor și semnificația ei
- Tipuri de jurnale: jurnale de trafic, jurnale de audit, syslog
- Nivelurile de înregistrare și nivelurile de severitate
- Statisticile și starea interfețelor și interpretarea lor
- Monitorizarea erorilor sau alertelor de interfață

### [Factori de mediu și senzori (în engleză)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/) {#factori-de-mediu-și-senzori}
- Monitorizarea factorilor de mediu: temperatură, umiditate, energie electrică
- Importanța monitorizării inundațiilor și a impactului lor asupra rețelei
- Valorile de referință și semnificația lor în monitorizarea rețelei
- Prezentare generală a datelor NetFlow pentru analiza rețelei
- Urmărirea timpului de funcționare și a timpului de nefuncționare al rețelei

### [Planuri, proceduri și politici (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/) {#planuri-proceduri-și-politici}
- Introducere în planurile și procedurile din operațiunile de rețea
- Managementul schimbării și rolul său în menținerea stabilității rețelei
- Planul de răspuns la incidente, planul de recuperare după dezastru și planul de continuitate a afacerii
- Ciclul de viață al sistemului și impactul său asupra operațiunilor de rețea
- Proceduri standard de operare (SOP) pentru administrarea rețelei

### [Documentație și politici (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) {#documentație-și-politici}
- Importanța documentelor și politicilor organizaționale
- Prezentare generală a documentației comune: diagrame de rețea, diagrame de cablare
- Rapoarte de studiu de amplasare și rapoarte de audit și evaluare
- Configurații de referință și rolul lor în administrarea rețelei
- Înțelegerea acordurilor comune: NDA, SLA, MOU

### [Disponibilitatea și reziliența rețelei (în engleză)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/) {#disponibilitatea-și-reziliența-rețelei}
- Explicarea conceptelor de înaltă disponibilitate (HA) și recuperare după dezastru (DR)
- Echilibrarea încărcării și rolul său în asigurarea disponibilității rețelei
- Multipathing și teaming de plăci de rețea pentru redundanță
- Hardware redundant și clustering pentru o reziliență mai bună a rețelei
- Suportul pentru facilități și infrastructură necesar timpului de funcționare al rețelei

### [Copie de rezervă și restaurare (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) {#copie-de-rezervă-și-restaurare}
- Importanța copiei de rezervă și a restaurării dispozitivelor de rețea
- Salvarea și restaurarea stării și configurației dispozitivului
- Înțelegerea diferitelor situri de recuperare: rece, cald, fierbinte și cloud
- Implementarea mecanismelor de redundanță și înaltă disponibilitate (HA)
- MTTR, MTBF, RTO și RPO în operațiunile de rețea

## Domeniul 4: Securitate de rețea (14%)

{{< figure src="network-security-administration.webp" alt="O imagine care ilustrează un administrator de rețea configurând un firewall de rețea, implementând liste de control al accesului (ACL) și administrând actualizări de patch și firmware pe dispozitivele de rețea. Administratorul lucrează cu atenție pentru a consolida securitatea rețelei și a se proteja împotriva vulnerabilităților." caption="Consolidarea securității rețelei: vigilența administratorului în acțiune." >}}

### [Tehnici de întărire a rețelei (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) {#tehnici-de-întărire-a-rețelei}
- Introducere în întărirea rețelei
- Cele mai bune practici pentru întărirea rețelei
- Securizarea SNMP (protocol simplu de administrare a rețelei)
- Implementarea Router Advertisement (RA) Guard
- Configurarea securității porturilor și a inspecției dinamice ARP
- Policing pe planul de control și VLAN-uri private

### [Securitatea fizică și importanța ei (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) {#securitatea-fizică-și-importanța-ei}
- Înțelegerea importanței securității fizice
- Implementarea celor mai bune practici pentru securitatea fizică
- Securizarea porturilor de switch și dezactivarea serviciilor inutile
- Schimbarea parolelor implicite și aplicarea complexității parolelor
- Implementarea DHCP snooping și schimbarea VLAN-ului implicit

### [Actualizări de firmware și corecții software (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) {#administrarea-patch-urilor-și-a-firmware-ului}
- Importanța administrării patch-urilor și a firmware-ului în securitatea rețelei
- Cele mai bune practici pentru administrarea patch-urilor și a actualizărilor de firmware
- Configurarea listelor de control al accesului și a accesului bazat pe roluri
- Înțelegerea regulilor de firewall și a refuzului implicit și explicit
- Considerații și bune practici pentru securitatea wireless

### [Securitatea rețelelor fără fir și accesul IoT](/network-plus/network-plus-course-wireless-security-iot-access/) {#securitatea-wireless-și-accesul-iot}
- Implementarea filtrării MAC și a plasării corecte a antenelor
- Setarea nivelurilor de putere potrivite pentru rețelele wireless
- Configurarea izolării clienților wireless și a izolării rețelei pentru oaspeți
- Înțelegerea cheilor prepartajate (PSK) și a EAP (protocol extensibil de autentificare)
- Explorarea geofencing-ului și a portalului captiv pentru o securitate wireless sporită
- Considerații pentru accesul IoT și securizarea dispozitivelor IoT

### [Metode de detectare și prevenire (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) {#metode-de-detectare-și-prevenire}
- Explorarea diverselor metode de detectare pentru securitatea rețelei
- Implementarea detectării prin camere și a detectării mișcării
- Utilizarea etichetelor de active și a mecanismelor de detectare a manipulării
- Instruirea angajaților și rolul ei în prevenire
- Implementarea hardware-ului de control al accesului, precum cititoarele de badge-uri și biometria
- Importanța încuiării rack-urilor, dulapurilor și vestibulelor de control al accesului

### [Casarea și sanitarizarea activelor (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) {#casarea-și-sanitarizarea-activelor}
- Cele mai bune practici pentru casarea activelor în securitatea rețelei
- Efectuarea resetării din fabrică și ștergerea configurațiilor
- Sanitarizarea dispozitivelor înainte de casare pentru a asigura securitatea datelor
- Metode corecte pentru casarea în siguranță a activelor de rețea


## Domeniul 5: Depanare de rețea (24%)

{{< figure src="network-troubleshooting-technician.webp" alt="O imagine care prezintă un tehnician de rețea folosind instrumente de diagnostic, precum un tester de cabluri și un laptop cu instrumente software de rețea, pentru a depana și a rezolva problemele de conectivitate. Tehnicianul este înconjurat de un rack de rețea și de cabluri." caption="Depanarea rețelei în acțiune: tehnicianul rezolvă problemele de conectivitate." >}}

### [Metodologia de depanare a rețelei](/network-plus/network-troubleshooting-methodology/)

- Introducere în depanarea rețelei
- Identifică problema: colectarea informațiilor, întrebarea utilizatorilor și determinarea simptomelor
- Stabilește o teorie a cauzei probabile: analiza mai multor abordări și folosirea modelului OSI
- Testează teoria pentru a determina cauza: confirmarea sau reformularea teoriilor
- Stabilește un plan de acțiune: rezolvarea problemei și identificarea efectelor posibile
- Implementează soluția sau escaladează: remedierea problemei ori escaladarea după nevoie
- Verifică funcționalitatea completă a sistemului: confirmarea rezolvării și implementarea măsurilor preventive
- Documentează constatările, acțiunile, rezultatele și lecțiile învățate. Verifică dacă utilizatorul își finalizează sarcina inițială înainte de închiderea tichetului.
- [Planifică remedierea și revenirea la configurația anterioară](/network-plus/network-troubleshooting-methodology/#plan-a-scoped-repair)

### [Depanarea problemelor de conectivitate prin cablu (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) {#depanarea-problemelor-de-conectivitate-prin-cablu}
- Considerații comune despre cabluri: debit, viteză și distanță
- Înțelegerea cablurilor ecranate și neecranate, a celor pentru plenum și pentru riser
- Explorarea aplicațiilor de cablare: cabluri rollover și de consolă, cabluri crossover și Power over Ethernet
- Depanarea problemelor comune de cablare: atenuare, interferență, pinout incorect, porturi defecte, circuit deschis sau scurt și altele
- Instrumente esențiale pentru depanarea cablurilor: clește de sertizat, instrument de impact, generator de ton, tester de cabluri și altele

### [Instrumente de rețea, refacerea porții de acces și vecinii de rețea](/network-plus/network-plus-course-network-software-tools-commands/) {#instrumente-software-și-comenzi-de-rețea}
- Explorarea instrumentelor software esențiale de rețea: analizor WiFi, analizor de protocol, tester de viteză a lățimii de bandă și altele
- Înțelegerea instrumentelor din linia de comandă: ping, ipconfig/ifconfig/ip, nslookup/dig, traceroute/tracert și altele
- Comenzi de bază ale platformelor de rețea pentru depanare: `show interface`, `show config`, `show route` și altele. Verifică sintaxa pentru sistemul de operare al dispozitivului înainte de a executa comanda.
- Considerații la folosirea instrumentelor software și a comenzilor de rețea: revizuirea configurației dispozitivului, tabele de rutare și altele
[Verifică ce switch este conectat la legătura ascendentă](/network-plus/network-plus-course-network-software-tools-commands/#verify-uplink-neighbor)

### [Depanarea problemelor generale de rețea (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) {#depanarea-problemelor-generale-de-rețea}
- Probleme comune de rețea: coliziuni, furtuni de broadcast, adrese MAC/IP duplicate, rutare asimetrică și altele
- Tehnici de depanare pentru probleme specifice: bucle de comutare, bucle de rutare, probleme ale serverului DHCP și altele
- Considerații despre performanța rețelei și valorile de referință
- Abordarea problemelor legate de securitate: setări de firewall, servicii, porturi și adrese blocate și altele
- Explorarea provocărilor legate de DNS, NTP, BYOD și funcțiile licențiate

## Laborator progresiv N10-009

Folosește **Cisco Packet Tracer**, cea mai recentă versiune stabilă care nu este beta, oferită prin Cisco Networking Academy. Configurația de bază folosește doar dispozitivele Packet Tracer incluse. Nu este nevoie să descarci vreo imagine IOS. Ține proiectul izolat de rețelele de producție.

**Cerințe preliminare:** un calculator compatibil cu versiunea actuală de Packet Tracer, un cont gratuit Cisco Networking Academy și permisiunea de a instala software și de a salva fișiere de proiect.

**Timp:** planifică 20 până la 30 de ore pentru cele 29 de puncte de control și 3 ore pentru examenul final practic.

### Topologie

```text
Nor internet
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

- **R1** rutează VLAN-urile campusului și se conectează la R2 prin `10.255.0.0/30`.
- **R2** reprezintă marginea WAN. Interfața sa loopback `198.51.100.1/32` reprezintă o țintă de test externă.
- **SW1** și **SW2** folosesc două legături pentru activitatea ulterioară de VLAN, spanning-tree și agregare.
- **AP1** deservește SSID-ul de personal pe VLAN 10. **AP2** deservește SSID-ul IoT pe VLAN 40.
- **PC-A**, **PC-B**, **LAP1** și **IOT1** oferă puncte finale de test.
- **SRV1** se conectează la SW2 în VLAN 30 la `10.10.30.10/24`. Oferă serviciile Packet Tracer acceptate pe măsură ce lecțiile le adaugă.

### Planul de adresare

| Segment | Prefix IPv4 | Prefix IPv6 de documentație | Poartă de acces |
|---|---|---|---|
| **VLAN 10 Utilizatori** | `10.10.10.0/24` | `2001:db8:10::/64` | `.1` și `::1` |
| **VLAN 20 Voce** | `10.10.20.0/24` | `2001:db8:20::/64` | `.1` și `::1` |
| **VLAN 30 Servere** | `10.10.30.0/24` | `2001:db8:30::/64` | `.1` și `::1` |
| **VLAN 40 IoT** | `10.10.40.0/24` | `2001:db8:40::/64` | `.1` și `::1` |
| **VLAN 99 Administrare** | `10.10.99.0/24` | `2001:db8:99::/64` | `.1` și `::1` |
| **R1 către R2** | `10.255.0.0/30` | `2001:db8:255::/64` | R1 `.1`, R2 `.2` |

Blocul `2001:db8::/32` este rezervat pentru documentație. Laboratorul îl folosește pentru a evita coliziunile cu alocările IPv6 reale.

Configurația de referință verifică legătura IPv4 până la R2. Configurează adresa de tranzit IPv6 rezervată pentru R2 în [exercițiul de rutare de întoarcere IPv6 (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/#verify-an-ipv6-return-path-objectives-21-and-53) opțional, într-o copie separată a proiectului.

### Obține Packet Tracer în mod legal

1. Creează un cont Cisco Networking Academy sau folosește unul existent.
2. Înscrie-te la cursul gratuit al Cisco [Curs introductiv de Cisco Packet Tracer](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000).
3. Descarcă de la curs cel mai recent instalator stabil care nu este beta. Nu folosi o oglindă, un instalator partajat sau o imagine IOS de la terți.
4. Instalează pachetul pentru sistemul tău de operare, acceptă licența Cisco și autentifică-te.
5. Deschide **Help > About**. Notează versiunea în `00-environment.md`.

### Inventarul dispozitivelor

Adaugă aceste dispozitive incluse:

| Nume în laborator | Dispozitiv Packet Tracer | Cantitate |
|---|---|---:|
| **R1, R2** | router 2911 | 2 |
| **SW1, SW2** | switch 2960 | 2 |
| **SRV1** | Server-PT | 1 |
| **PC-A, PC-B** | PC-PT | 2 |
| **LAP1** | Laptop-PT | 1 |
| **AP1, AP2** | AccessPoint-PT | 2 |
| **IOT1** | Orice dispozitiv final IoT wireless | 1 |

### Harta exactă a porturilor

| Portul dispozitivului | Portul conectat | Rol |
|---|---|---|
| **R1 G0/0** | R2 G0/0 | Tranzit rutat |
| **R1 G0/1** | SW1 G0/1 | Legătură trunk 802.1Q a campusului |
| **SW1 G0/2** | SW2 G0/1 | Legătură trunk 802.1Q între switchuri |
| **SW1 F0/1** | PC-A F0 | Acces VLAN 10 |
| **SW2 F0/1** | SRV1 F0 | Acces VLAN 30 |
| **SW2 F0/2** | PC-B F0 | Acces VLAN 10 |
| **SW2 F0/3** | AP1 Port 0 | Acces de personal în VLAN 10 |
| **SW2 F0/4** | AP2 Port 0 | Acces IoT în VLAN 40 |
| **LAP1 Wireless0** | Radio AP1 | Wireless pentru personal |
| **IOT1 wireless** | Radio AP2 | Wireless pentru IoT |

Folosește legături de cupru directe pentru toate conexiunile prin cablu. Packet Tracer gestionează crossover-ul dependent de mediul Ethernet pe aceste modele de dispozitiv.

### Configurarea de bază a routerului

Introdu această configurație pe R1:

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

Introdu această configurație pe R2:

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

### Configurarea de bază a switchurilor

Introdu acest bloc comun pe ambele switchuri:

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

Pe SW1, introdu:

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

Pe SW2, introdu:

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

### Configurarea punctelor finale

Folosește **Desktop > IP Configuration** pe fiecare punct final:

| Punct final | Adresă IPv4 | Mască | Poartă de acces | DNS |
|---|---|---|---|---|
| **PC-A** | `10.10.10.10` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **PC-B** | `10.10.10.20` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **SRV1** | `10.10.30.10` | `255.255.255.0` | `10.10.30.1` | `10.10.30.10` |

Deschide fila **Config** a fiecărui punct de acces. Atribuie AP1 SSID-ul `LAB-STAFF` și AP2 SSID-ul `LAB-IOT`. Selectează WPA2-PSK când este disponibil. Creează o cheie doar pentru laborator și ține-o în afara capturilor de ecran trimise. Conectează LAP1 la AP1 și IOT1 la AP2. Atribuie LAP1 `10.10.10.30/24` și IOT1 `10.10.40.30/24` cu porțile de acces ale VLAN-urilor lor.

### Verificarea configurației de bază

Rulează:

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

Fapte așteptate:

- R1 G0/0 și G0/1 afișează `up/up`.
- R1 listează rutele conectate pentru toate cele cinci VLAN-uri și pentru `10.255.0.0/30`.
- SW1 și SW2 listează VLAN-urile 10, 20, 30, 40 și 99.
- Legăturile trunk permit toate cele cinci VLAN-uri.
- PC-A ajunge la poarta sa de acces, la SRV1 și la loopback-ul R2.
- Traseul către `198.51.100.1` trece prin `10.10.10.1` și `10.255.0.2`.

Salvează fișierul ca `network-plus-n10-009-baseline.pkt`. Apoi salvează o a doua copie pentru fiecare punct de control. Nu edita fișierul de bază.

### Limitele Packet Tracer și ruta dovezilor furnizate

Packet Tracer nu reproduce toate tehnologiile din N10-009. Folosește lucrul live în Packet Tracer doar acolo unde dispozitivul ales acceptă comanda sau serviciul. Pentru restul, folosește dovezile de exemplu completate din lecția corespunzătoare.

| Subiect | Rută în curs |
|---|---|
| **Hărți de cabluri, niveluri optice, OTDR, bugete PoE** | Analizează dovezile furnizate pentru stratul fizic. Nu afirma o măsurătoare simulată. |
| **Temperatură, umiditate, apă, energie și NetFlow** | Analizează mostrele și pragurile furnizate în stil CSV. |
| **LTE, 5G, studii RF reale** | Analizează datele radio și datele de studiu furnizate. |
| **IAM în cloud, facturare, conectivitate directă** | Folosește proiectul local pe hârtie și fixtura de politici de rutare furnizată. Nu este necesar niciun cont de cloud și nu apare nicio taxă. |
| **SNMPv3, NTS, PTP, syslog TLS, RADIUS avansat** | Folosește transcrierile de comenzi și mostrele de evenimente furnizate când Packet Tracer nu are funcția. |
| **VRRP, balanceatoare de încărcare, clustere, energie, situri de recuperare** | Folosește înregistrarea furnizată a domeniilor de defect. Rulează în Packet Tracer doar failover-ul de legătură și de rută. |
| **Acces fizic, camere, badge-uri, casare, defect de firmware** | Folosește înregistrări fictive. Nu trata ștergerea proiectului ca măsură de control fizic sau ca sanitarizare a mediilor. |

### Pregătirea configurației de bază

1. Construiește inventarul exact de dispozitive și harta porturilor.
2. Aplică configurațiile routerelor și ale switchurilor.
3. Aplică setările punctelor finale și ale rețelei wireless.
4. Rulează fiecare comandă de verificare a configurației de bază.
5. Corectează orice nepotrivire înainte de a începe punctul de control 1.
6. Salvează configurația de bază doar pentru citire și exportă configurațiile dispozitivelor.

**Dovezi așteptate pentru configurația de bază:** Fiecare punct final ajunge la poarta sa de acces. PC-A ajunge la SRV1. R1 ajunge la R2 la `10.255.0.2`. Tabela MAC a switchului listează fiecare punct final conectat pe portul de acces așteptat.

**Artefact al configurației de bază:** Salvează `00-topology.png`, `00-address-plan.md`, `00-connectivity.txt` și configurațiile exportate. Notează numele și versiunea simulatorului.

### Regulile punctelor de control

Fiecare lecție produce un artefact numerotat. Fiecare artefact trebuie să includă:

- **Înregistrare a schimbării** cu scopul, dispozitivele afectate, riscul și pasul de revenire
- **Dovezi anterioare** dintr-o comandă, o captură, o diagramă, un contor sau o înregistrare
- **Dovezi ale defectului** din defectul controlat atribuit
- **Dovezi de recuperare** după eliminarea defectului
- **Declarație de curățare** care numește instantaneea restaurată sau schimbarea aprobată păstrată

Un punct de control trece când dovezile așteptate corespund, defectul este diagnosticat pe baza dovezilor, serviciul revine după curățare și artefactul numit există.

## Examen final practic

Pornește de la o copie a `network-plus-n10-009-baseline.pkt`. Folosește aceste trei defecte fixe, astfel încât un cursant să nu aibă nevoie de partener:

1. Pe SW2 introdu `interface g0/1` și `switchport trunk allowed vlan 10,20,40,99`.
2. Pe PC-A deschide **Desktop > IP Configuration** și înlocuiește poarta de acces implicită cu `10.10.10.254`.
3. Pe R2 elimină `ip route 10.10.0.0 255.255.0.0 10.255.0.1` și adaugă `ip route 10.10.0.0 255.255.0.0 Null0`.

Aplică un singur defect odată, fără a citi pașii de reparare de mai jos. Salvează fiecare copie cu defect. Diagnostichează și repară fiecare defect prin metoda cursului.

1. Deschide un tichet și notează sfera, utilizatorii afectați, limitele de siguranță și ora de început.
2. Desenează traseul așteptat al pachetelor.
3. Colectează dovezi despre interfețe, VLAN-uri, rute, adrese, rezolvarea numelor și servicii.
4. Ierarhizează cel puțin două teorii. Testează mai întâi teoria cea mai puțin invazivă.
5. Repară fiecare cauză confirmată printr-o înregistrare scrisă a schimbării.
6. Verifică traficul utilizatorilor, traficul de administrare, jurnalele, ora și monitorizarea după reparare.
7. Restaurează instantaneea curată și repetă testele de conectivitate de bază.

**De trimis:** `final-ticket.md`, `final-topology.png`, `final-before.txt`, `final-captures.pcapng`, `final-changes.md`, `final-after.txt` și `final-configs/`.

**Diagnostice așteptate:** Defectul 1 izolează SRV1 în timp ce traficul VLAN 10 traversează în continuare legătura trunk. Defectul 2 oprește PC-A dincolo de subrețeaua sa locală. Defectul 3 permite traficului să plece din R1, dar rupe calea de retur din R2.

**Verificarea reparației:** Restaurează lista permisă a SW2 la `10,20,30,40,99`, poarta de acces a PC-A la `10.10.10.1`, elimină ruta Null0 din R2 și restaurează `ip route 10.10.0.0 255.255.0.0 10.255.0.1`. Repetă comenzile de bază și compară rezultatul cu `00-connectivity.txt`.

**Criteriu de promovare:** Identifică toate cele trei defecte, evită schimbările nelegate, păstrează dovezile de dinainte și de după, restaurează fiecare serviciu cerut, explică traseul fiecărui pachet și revino la starea exactă de bază.

### Proba practică finală pe baza datelor furnizate

Dacă nu ai acces la un simulator sau nu poți captura pachete, folosește **înregistrările furnizate** pentru proba cu trei defecțiuni. Fiecare rând descrie un test separat, pornit de la configurația de referință fără defecțiuni. PC-A și PC-B folosesc VLAN 10. SRV1 folosește VLAN 30, iar interfața de buclă locală aparține routerului R2. Aplică obiectivele 2.1, 2.2, 5.1, 5.3 și 5.5. Înainte de a consulta diagnosticele de mai sus, notează pentru fiecare rând o defecțiune probabilă, o ipoteză alternativă și o verificare.

| Test | Observații în timpul defecțiunii |
|---|---|
| **Test A** | PC-A comunică cu PC-B și cu propria poartă de acces, dar nu și cu SRV1. Lista de VLAN-uri permise pe legătura trunk a comutatorului SW1 include VLAN 30. Pe SW2, lista include VLAN-urile 10, 20, 40 și 99. Portul de acces al serverului SRV1 este activ în VLAN 30. |
| **Test B** | PC-A comunică cu PC-B și cu poarta de acces din configurația de referință folosind adresa IP. Poarta de acces configurată pe PC-A diferă de cea de referință. Pe segmentul local apar cereri ARP fără răspuns pentru poarta configurată. PC-A nu ajunge la SRV1 prin adresa IP, dar PC-B reușește. |
| **Test C** | PC-A ajunge la SRV1, iar R1 ajunge la interfața de buclă locală a routerului R2. R2 înregistrează sosirea unei cereri de ecou de la PC-A. Pentru destinația PC-A, R2 selectează ruta agregată prin `Null0`. PC-A nu primește răspuns. |

**Compară datele.** Testul A indică o restricție pe legătura trunk, deși aceeași legătură transportă traficul din VLAN 10. Testul B indică o poartă de acces greșită pe PC-A, chiar dacă routerul corect este accesibil direct în rețeaua locală. În testul C, cererea a ajuns la R2. Ruta selectată pentru retur duce la eliminarea răspunsului. Sosirea cererii exclude lipsa unei rute de dus în acest test.

**Verifică fiecare remediere.** La A, VLAN 30 trebuie să apară în ambele liste de VLAN-uri permise, iar PC-A și PC-B trebuie să ajungă la SRV1. La B, poarta configurată trebuie să coincidă cu cea de referință, iar PC-A trebuie să ajungă la SRV1 prin adresa IP. La C, R2 trebuie să aleagă interfața de tranzit a routerului R1 drept următorul salt către PC-A, iar PC-A trebuie să primească răspunsul de la interfața de buclă locală. Un test reușit prin adresa IP confirmă accesibilitatea destinației. Dacă accesul la serviciu prin nume încă nu funcționează, testează separat DNS și serviciul.

**Trimite înregistrările.** Dacă nu poți exporta captura, folosește **`final-packet-evidence.txt`** în loc de **`final-captures.pcapng`**. Marchează fiecare fragment cu `supplied` (furnizat) sau `observed` (observat). Notează punctul de colectare, direcția traficului, rezultatul și limitele concluziilor. Dacă folosești exclusiv datele furnizate, desenează topologia și consemnează rezultatele și configurațiile așteptate după remediere. Pentru a promova exercițiul, explică toate cele trei defecțiuni și descrie verificările și rezultatele așteptate pentru fiecare remediere. Marchează restabilirea serviciilor și curățarea instantaneelor drept netestate până când le observi pe ambele în simulator.

## Sfera actuală a examenului

Lista oficială de obiective N10-009 include cinci domenii: Concepte de rețelistică cu 23%, Implementare de rețea cu 20%, Operațiuni de rețea cu 19%, Securitate de rețea cu 14% și Depanare de rețea cu 24%. Verifică documentul organizației emitente înainte de a programa un examen.

- [Obiectivele examenului CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Obiectivele actuale ale examenului CompTIA Network+ N10-009, versiunea 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Prefixul de documentație IPv6, RFC 3849](https://www.rfc-editor.org/rfc/rfc3849)

## Acoperirea obiectivelor numerotate N10-009

Folosește acest tabel împreună cu PDF-ul versiunii 6.0 din „Sfera actuală a examenului”. Fiecare legătură duce la o lecție despre subiectul numerotat. Verifică subtemele în PDF și notează exemplele care depășesc posibilitățile simulatorului.

| Obiectiv | Lecții și conținut |
|---|---|
| 1.1 Modelul de referință OSI | [Introducere în fundamentele rețelisticii](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) |
| 1.2 Dispozitive, aplicații și funcții | [Introducere în dispozitivele de rețea (în engleză)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/), [Servicii de rețea, opțiuni de conectivitate și arhitectură](/network-plus/network-services-connectivity-options-architecture/), [Gestionarea lățimii de bandă și QoS (în engleză)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) |
| 1.3 Concepte și conectivitate în cloud | [Concepte de cloud computing și infrastructură (în engleză)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Servicii de rețea, opțiuni de conectivitate și arhitectură](/network-plus/network-services-connectivity-options-architecture/) |
| 1.4 Porturi, protocoale, servicii și tipuri de trafic | [Porturi, protocoale și servicii de rețea (în engleză)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) |
| 1.5 Medii de transmisie și transceivere | [Cabluri, conectori și adresare IP (în engleză)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/), [Depanarea problemelor de conectivitate prin cablu (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |
| 1.6 Topologii, arhitecturi și tipuri de rețele | [Introducere în fundamentele rețelisticii](/network-plus/networking-fundamentals-osi-model-topologies-network-types/), [Servicii de rețea, opțiuni de conectivitate și arhitectură](/network-plus/network-services-connectivity-options-architecture/) |
| 1.7 Adresarea în rețele IPv4 | [Cabluri, conectori și adresare IP (în engleză)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 1.8 Medii de rețea moderne | [Concepte de cloud computing și infrastructură (în engleză)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Servicii de rețea, opțiuni de conectivitate și arhitectură](/network-plus/network-services-connectivity-options-architecture/), [Tehnici de întărire a rețelei (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 2.1 Tehnologii de rutare | [Tehnologii și concepte de rutare](/network-plus/routing-technologies-concepts/) |
| 2.2 Tehnologii și funcții de comutare | [Funcții și configurații de comutare Ethernet (în engleză)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) |
| 2.3 Dispozitive și tehnologii fără fir | [Standarde și tehnologii wireless](/network-plus/network-plus-course-wireless-standards-technologies/), [Securitatea wireless și accesul IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 2.4 Instalații fizice | [Factori de mediu și senzori (în engleză)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/), [Securitatea fizică și importanța ei (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 3.1 Procese și proceduri organizaționale | [Planuri, proceduri și politici (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/), [Documentație și politici (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/), [Administrarea patch-urilor și a firmware-ului (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) |
| 3.2 Tehnologii de monitorizare a rețelei | [Monitorizarea și gestionarea performanței (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Jurnale de rețea și înregistrarea în jurnal (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/), [Instrumente software și comenzi de rețea](/network-plus/network-plus-course-network-software-tools-commands/) |
| 3.3 Concepte de recuperare în caz de dezastru | [Disponibilitatea și reziliența rețelei (în engleză)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/), [Copie de rezervă și restaurare (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) |
| 3.4 Servicii de rețea IPv4 și IPv6 | [Servicii de rețea, opțiuni de conectivitate și arhitectură](/network-plus/network-services-connectivity-options-architecture/), [Address Resolution Protocol (ARP) și Neighbor Discovery Protocol](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/), [Cabluri, conectori și adresare IP (în engleză)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 3.5 Metode de acces și administrare a rețelei | [Tehnici de întărire a rețelei (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Securitatea wireless și accesul IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Instrumente software și comenzi de rețea](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Noțiuni de bază despre securitatea rețelei | [Tehnici de întărire a rețelei (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Securitatea fizică și importanța ei (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 4.2 Atacuri asupra rețelei și impactul lor | [Securitatea wireless și accesul IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Tehnici de întărire a rețelei (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Depanarea problemelor generale de rețea (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 4.3 Funcții de securitate și mijloace de apărare a rețelei | [Tehnici de întărire a rețelei (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Administrarea patch-urilor și a firmware-ului (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/), [Securitatea wireless și accesul IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 5.1 Metodologia de depanare | [Metodologia de depanare a rețelei](/network-plus/network-troubleshooting-methodology/) |
| 5.2 Probleme de cablare și de interfețe fizice | [Depanarea problemelor de conectivitate prin cablu (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/), [Instrumente software și comenzi de rețea](/network-plus/network-plus-course-network-software-tools-commands/) |
| 5.3 Probleme ale serviciilor de rețea | [Servicii de rețea, opțiuni de conectivitate și arhitectură](/network-plus/network-services-connectivity-options-architecture/), [Depanarea problemelor generale de rețea (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.4 Probleme de performanță | [Monitorizarea și gestionarea performanței (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Depanarea problemelor generale de rețea (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.5 Instrumente sau protocoale adecvate | [Instrumente software și comenzi de rețea](/network-plus/network-plus-course-network-software-tools-commands/), [Metodologia de depanare a rețelei](/network-plus/network-troubleshooting-methodology/) |

### Corespondențe suplimentare pentru subtemele versiunii 6.0

Consultă și aceste lecții când verifici punctele indicate în documentul oficial al versiunii 6.0.

| Punct al obiectivului | Lecții de referință |
|---|---|
| 3.2 Oglindirea porturilor și versiunile SNMP | [Funcții și configurații de comutare Ethernet (în engleză)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/), [Tehnici de întărire a rețelei (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 3.5 VPN-uri fără client, cu tunel divizat sau complet, gazde intermediare și administrare în bandă sau în afara benzii | [Servicii de rețea, opțiuni de conectivitate și arhitectură](/network-plus/network-services-connectivity-options-architecture/), [Instrumente software și comenzi de rețea](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Sisteme capcană și localizarea datelor | [Metode de detectare și prevenire (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Documentație și politici (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) |
| 4.2 Salt între VLAN-uri, căutarea de informații în deșeuri și privitul peste umăr | [Metode de detectare și prevenire (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Securitatea fizică și importanța ei (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 5.4 Roaming fără fir | [Standarde și tehnologii wireless](/network-plus/network-plus-course-wireless-standards-technologies/) |
| 5.5 Generator de ton și localizator vizual de defecte | [Depanarea problemelor de conectivitate prin cablu (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |

## Sfera testului de pregătire

Banca de întrebări Network+ indicată conține 68 de întrebări. Lecțiile și tabelele de pe această pagină acoperă mai multe subiecte. Banca singură nu demonstrează acoperirea tuturor obiectivelor N10-009. Folosește obiectivele oficiale ca listă de verificare și notează un exemplu rezolvat sau o decizie de depanare pentru fiecare subiect marcat ca studiat.
