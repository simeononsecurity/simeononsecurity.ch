---
title: "CompTIA Network+ N10-009: alegerea rutelor și trecerea la poarta de acces de rezervă · QoS"
date: 2023-07-07
lastmod: 2027-01-02
toc: true
draft: false
description: "Compară preferința rutelor, cel mai lung prefix și comutarea porții de acces. Verifică OSPF pentru N10-009. Verifică cozile QoS."
genre: ["Tehnologie", "Rețea", "Rutarea", "Protocoale de rețea", "Managementul rețelei", "Rutarea dinamică", "Rutarea statică", "Managementul lățimii de bandă", "Calitatea serviciilor", "Dispozitive de rețea"]
tags: ["tehnologii de rutare", "protocoale de rutare dinamice", "RIP", "OSPF", "EIGRP", "BGP", "starea legăturii", "vector de distanță", "protocoale de rutare hibride", "rutare statică", "rute implicite", "distanța administrativă", "rutare exterioară", "rutare interioară", "timp pentru a trăi", "gestionarea lățimii de bandă", "modelarea traficului", "calitatea serviciului", "dispozitive de rețea", "routere", "comutatoare", "firewall-uri", "echilibratoare de sarcină", "puncte de acces", "optimizarea rețelei", "performanța rețelei", "securitatea rețelei", "arhitectura rețelei", "traficul de rețea"]
cover: "/img/cover/An_illustration_of_interconnected_network_devi.webp"
coverAlt: "O ilustrație a dispozitivelor de rețea interconectate, cu date care circulă între ele."
coverCaption: "Navigarea pe autostrada digitală: Optimizarea rutelor de rețea pentru performanțe maxime"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Înapoi la cursul Network+](/network-plus-start)

## Introducere

În lumea interconectată de astăzi, rutarea eficientă a rețelei este esențială pentru o transmisie și o comunicare de date fără probleme. Tehnologiile și conceptele de rutare joacă un rol crucial în direcționarea traficului de rețea și în optimizarea performanței rețelei. Acest articol explorează diverse protocoale de rutare, cum ar fi RIP, OSPF, EIGRP și BGP, împreună cu protocoalele de rutare de tip link state, vector de distanță și hibrid. De asemenea, vom aprofunda configurarea și utilizarea rutelor statice și a rutelor implicite. În plus, vom compara și contrasta diferite dispozitive și amplasarea lor în rețea.

{{< youtube id="YRzr56cwgCg" >}}

## Protocoale de rutare dinamică

Protocoalele de rutare dinamică sunt concepute pentru a automatiza procesul de schimb de informații de rutare între routere. Acestea se adaptează la schimbările din rețea, cum ar fi modificările topologice sau defecțiunile legăturilor, prin actualizarea dinamică a tabelelor de rutare. Să analizăm mai îndeaproape câteva protocoale de rutare dinamice utilizate în mod obișnuit:

### Protocolul de informare pentru rutare (RIP) {#protocolul-de-rutare-internet-rip}

RIP este un protocol cu vector de distanță. Metrica implicită este numărul de salturi. Valoarea 16 indică o destinație inaccesibilă. RIPv2 transportă rute IPv4, iar RIPng este protocolul separat pentru IPv6. [Specificația RIPv2](https://www.rfc-editor.org/rfc/rfc2453) · [Specificația RIPng](https://www.rfc-editor.org/rfc/rfc2080)

### Rutare bazată pe starea legăturilor cu OSPF {#open-shortest-path-first-ospf}

OSPF folosește algoritmul Dijkstra și adună costurile de ieșire ale interfețelor. Preferă calea cu costul total minim. Unele echipamente derivă costul implicit din lățimea de bandă. Verifică lățimea de referință și costurile configurate. [RFC 2328, secțiunea 16](https://www.rfc-editor.org/rfc/rfc2328#section-16)

### Rutare internă cu EIGRP {#enhanced-interior-gateway-routing-protocol-eigrp}

Cisco a dezvoltat EIGRP ca protocol avansat cu vector de distanță. În unele materiale este denumit hibrid. Folosește DUAL și acceptă distribuția sarcinii pe rute cu costuri diferite și agregarea rutelor.

### Rutare între sisteme autonome cu BGP {#border-gateway-protocol-bgp}

Border Gateway Protocol (BGP) este un protocol de gateway exterior utilizat pentru rutarea între sistemele autonome (AS) din Internet. BGP este foarte scalabil și permite sistemelor autonome să facă schimb de informații de rutare. Folosește atribute și politici de traseu pentru a lua decizii de rutare pe baza unor factori precum politicile de rețea, lungimea traseului și traseul AS.

## Protocoale bazate pe starea legăturilor, pe vectorul de distanță și protocoale hibride {#protocoale-de-rutare-de-tip-link-state-distance-vector-și-hybrid-routing-protocols}

Protocoalele de rutare pot fi clasificate în link state, distance vector și hibride pe baza funcționării lor și a informațiilor pe care le utilizează pentru a determina rutele.

### Protocoale de rutare bazate pe starea legăturilor {#protocoale-de-rutare-în-stare-de-legătură}

Într-o arie OSPF, ruterele sincronizează datele despre starea legăturilor și calculează trasee folosind costurile legăturilor. Ruterele de frontieră anunță prefixele accesibile între arii.

### Protocoale de rutare cu vector de distanță

Protocoalele de rutare cu vector de distanță, cum ar fi RIP, utilizează o metrică simplă (cum ar fi numărul de salturi) și fac schimb de informații de rutare cu routerele vecine. Ruterele își anunță periodic tabelele de rutare către routerele vecine, permițându-le acestora să își facă o imagine a rețelei. Protocoalele vectoriale de distanță au cunoștințe limitate despre întreaga rețea și pot fi predispuse la bucle de rutare.

### Protocoale de rutare hibride

EIGRP păstrează o tabelă cu destinațiile și căile anunțate de vecini. DUAL evaluează căile și identifică alternativele utilizabile. Această tabelă diferă de baza de date a legăturilor unei arii OSPF.

## Rutarea statică și rutele implicite

Rutarea statică presupune configurarea manuală a tabelei de rutare pe routere, specificând căile de acces la anumite rețele. Se utilizează de obicei în scenarii în care modificările topologiei rețelei sunt minime sau previzibile. Rutele statice sunt ușor de configurat și pot fi utile pentru rețele mici sau segmente de rețea specifice.

O rută implicită, cunoscută și sub numele de gateway de ultimă instanță, este utilizată atunci când nu există o rută explicită pentru o rețea de destinație. Acesta acționează ca o rută de tip "catch-all" și este configurat pe routere pentru a direcționa traficul către un gateway implicit atunci când routerul nu cunoaște rețeaua de destinație.

## Distanța administrativă, rutarea externă și internă și durata de viață a pachetelor {#distanța-administrativă-exterior-vs-interior-și-timp-de-viață}

{{< youtube id="HR59xk4umWY" >}}

### Distanța administrativă

Distanța administrativă (AD) ordonează sursele care oferă rute utilizabile pentru același prefix. Cisco IOS are valorile implicite 110 pentru OSPF și 120 pentru RIP. Pentru un prefix identic este preferat OSPF. Valoarea este locală și configurabilă. [Referința Cisco pentru distanța administrativă](https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/15986-admin-distance.html)

### Rutarea exterioară vs. cea interioară

Protocoalele de rutare exterioară, cum ar fi BGP, sunt utilizate pentru a face schimb de informații de rutare între sistemele autonome (AS). Acestea se ocupă de rutarea între diferite organizații și furnizori de servicii. Pe de altă parte, protocoalele de rutare interioară, cum ar fi RIP, OSPF și EIGRP, sunt utilizate pentru rutarea în cadrul unui sistem autonom.

### Durata de viață a pachetelor IP (TTL) {#time-to-live-ttl}

Timpul de viață (TTL) limitează cât timp rămâne un pachet IPv4 în tranzit. Fiecare ruter care îl redirecționează scade cel puțin o unitate. IPv6 folosește limita de salturi, redusă cu unu la fiecare redirecționare. La zero pachetul este eliminat. [Redirecționarea IPv4](https://www.rfc-editor.org/rfc/rfc1812#section-5.2.4.3) · [Antetul IPv6](https://www.rfc-editor.org/rfc/rfc8200#section-3)

## Managementul lățimii de bandă

Gestionarea eficientă a lățimii de bandă este crucială pentru optimizarea performanțelor rețelei și pentru asigurarea unui flux de trafic fluid. Două aspecte importante ale gestionării lățimii de bandă sunt modelarea traficului și calitatea serviciului (QoS).

### Modelarea traficului {#traffic-shaping}

Traffic shaping este o tehnică utilizată pentru a controla rata de transmisie a datelor într-o rețea. Când traficul depășește rata de trimitere configurată, mecanismul de modelare pune pachetele în coadă și le trimite când există capacitate. Politica de planificare stabilește ordinea de servire a claselor de trafic. Coada adaugă întârziere și abandonează pachetele când se umple. [Exemplu de calcul pentru o coadă (în engleză)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

### Calitatea serviciului (QoS)

Calitatea serviciului (QoS) se referă la capacitatea unei rețele de a prioritiza și de a aloca resurse pentru diferite tipuri de trafic în funcție de importanța și cerințele acestora. Mecanismele QoS, cum ar fi prioritizarea traficului, alocarea lățimii de bandă și gestionarea congestiei, ajută la asigurarea unei performanțe optime pentru aplicații în timp real, cum ar fi cele de voce și video.

### Verifică întârzierea în coada de ieșire {#verify-egress-queue-delay}

În timpul unei copii de rezervă crește întârzierea apelurilor, iar coada de ieșire a legăturii sucursalei se umple. Înregistrările de rutare indică același salt următor înainte și în timpul copierii.

Compară întârzierea și pierderile de pachete pe clase în cele două intervale. Testează în laborator politica de prioritizare a apelurilor autorizate cu copierea activă. Notează întârzierea apelurilor, debitul copierii, pachetele abandonate în coadă și saltul următor.

## Compararea și plasarea dispozitivelor

Diferite dispozitive joacă roluri specifice într-o rețea și au caracteristici diferite care le fac potrivite pentru anumite sarcini. Haideți să comparăm și să contrastăm câteva dispozitive de rețea comune și să discutăm despre amplasarea lor adecvată:

- **Routers**: Routerele sunt responsabile de direcționarea traficului între diferite rețele. Ele funcționează la nivelul de rețea (Layer 3) și utilizează protocoale de rutare pentru a determina cea mai bună cale pentru transmiterea datelor.

- **Switch-uri**: Comutatoarele funcționează la nivelul legăturii de date (Layer 2) și facilitează comunicarea între dispozitivele dintr-o rețea locală (LAN). Acestea utilizează adresele MAC pentru a transmite pachetele de date către destinatarul vizat.

- **Firewalls**: Firewall-urile protejează rețelele de accesul neautorizat și de traficul rău intenționat. Ele aplică politicile de securitate prin inspectarea traficului de rețea și prin permiterea sau blocarea unor conexiuni specifice pe baza unor reguli predefinite.

- **Balansatoare de sarcină**: Balansatoarele de sarcină distribuie traficul de rețea care intră pe mai multe servere pentru a optimiza utilizarea resurselor, a îmbunătăți performanța și a asigura o disponibilitate ridicată.

- **Puncte de acces**: Punctele de acces (AP) asigură conectivitatea fără fir la dispozitivele dintr-o rețea. Acestea permit comunicarea fără fir prin transmiterea și primirea de date între dispozitivele fără fir și rețeaua cu fir.

Amplasarea acestor dispozitive depinde de arhitectura și cerințele rețelei. **Routerii** sunt plasați de obicei în perimetrul rețelei pentru a gestiona traficul între rețele. **Comutatoarele** sunt amplasate în cadrul rețelelor LAN pentru a conecta dispozitivele și a facilita comunicarea locală. **Firewalls** sunt poziționate între rețele pentru a proteja împotriva amenințărilor externe. **Balansatoarele de sarcină** sunt plasate în fața serverelor web pentru a distribui eficient traficul. **Punctele de acces** sunt amplasate strategic pentru a asigura acoperire wireless în zonele dorite.

______

## Concluzie

Înțelegerea **tehnologiilor și conceptelor de rutare** este crucială pentru administratorii de rețea și profesioniștii IT. **Protocoalele de rutare dinamice** precum **RIP, OSPF, EIGRP și BGP** automatizează procesul de schimb de informații de rutare și se adaptează la schimbările din rețea. Protocoalele de rutare **Link state, distance vector și protocoale de rutare hibride** oferă abordări diferite pentru a determina rutele optime. **Rutare statică și rutele implicite** oferă un control manual asupra deciziilor de rutare. **Tehnicile de gestionare a lățimii de bandă**, cum ar fi **traffic shaping și QoS**, asigură o utilizare eficientă a rețelei. Compararea și amplasarea corespunzătoare a dispozitivelor de rețea îmbunătățește performanța și securitatea rețelei.

Prin stăpânirea **tehnologiilor și conceptelor de rutare**, administratorii de rețea pot construi **rețele robuste și eficiente** care să satisfacă cerințele conectivității moderne.

## Obiective de examen privind alegerea rutei și redundanța porților de acces

Fiecare protocol își alege candidații cu metrica și politica proprie. Pentru exact același prefix, preferința sau distanța administrativă selectează sursa utilizabilă instalată. La redirecționare, ruterul alege cel mai lung prefix instalat care coincide cu destinația în tabela de redirecționare (FIB). Ruta implicită se aplică fără o potrivire mai specifică.

N10-009 enumeră BGP, EIGRP și OSPF pentru rutarea dinamică. EIGRP este un protocol avansat cu vector de distanță, numit uneori hibrid. Nu construiește harta topologică completă specifică OSPF. RIP și RIPng servesc drept comparație și lipsesc din obiectivele actuale. RIPv2 transportă rute IPv4, iar RIPng este versiunea separată pentru IPv6.

Translatarea adreselor de rețea (NAT) modifică adrese la granița rețelei. Translatarea porturilor (PAT) folosește și porturile de transport pentru ca mai multe gazde interne să împartă o adresă externă. Un protocol de redundanță la primul salt (FHRP) permite mai multor porți să prezinte o adresă IP virtuală (VIP). Subinterfețele gestionează mai multe rețele logice etichetate printr-o interfață fizică a routerului. În laborator, notează dispozitivul pentru fiecare funcție, sensul translatării, poarta clientului și traficul după defectarea unei porți. Configurația de bază Packet Tracer cu un router nu arată comutarea. Folosește datele furnizate.

Separă materia obligatorie de exemplele suplimentare folosind [obiectivele oficiale N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4).
- [Obiective actuale N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Interpretează datele de redirecționare și comutare (obiectivul 2.1)

Cu ruta implicită și `192.0.2.0/24` instalate, pachetul spre `192.0.2.40` urmează /24 datorită **lungimii prefixului**. La construirea tabelei, distanța administrativă departajează sursele aceluiași prefix. O distanță mai mică pe ruta implicită nu înlocuiește /24.

**Verifică translatarea.** Doi clienți interni contactează același serviciu la distanță de pe porturi sursă cu număr identic. PAT le atribuie aceeași adresă externă și porturi sursă traduse diferite. Mapările inverse livrează fiecare răspuns clientului corespunzător. NAT statică 1:1 rezervă o adresă tradusă pentru fiecare adresă internă. Configurația de bază nu include un serviciu extern dincolo de R2. Analizează datele pe hârtie.

Folosește această înregistrare fictivă **FHRP** pentru verificare. Cele două porți există numai în exercițiul pe hârtie.

| Observație | Înainte de întreținere | În timpul întreținerii |
|---|---|---|
| Poarta A | Activă | Deconectată |
| Poarta B | În așteptare | Activă |
| Poarta clientului | VIP comun | Același VIP |
| Cererea clientului către serviciul la distanță | Reușită | Timp expirat |

**Decizie.** Rolurile s-au schimbat conform planului, dar serviciul nu a revenit. Verifică ruta din amonte a porții B și calea de întoarcere. Păstrează VIP pe client și repetă cererea după remediere.

______

### Decide ce rută se instalează și ce rută trimite pachetele (obiectivul 2.1)

Pentru `192.0.2.0/24`, OSPF oferă cost 30 și AD 110. RIP oferă două salturi și AD 120. Ambele salturi următoare sunt accesibile. Cu valorile implicite Cisco, se instalează ruta OSPF pentru prefixul identic. Costul OSPF și numărul de salturi RIP măsoară lucruri diferite.

Este instalată și ruta statică implicită cu AD 1. `192.0.2.40` folosește ruta /24, iar `203.0.113.7` folosește ruta implicită. Dacă OSPF retrage ruta și RIP rămâne valid, se instalează ruta /24 din RIP. Notează prefixul, sursa, saltul următor și rezultatul testului de serviciu după modificare.

## Pașii următori

Continuă cu [Gestionarea lățimii de bandă și QoS (în engleză)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) sau revino la [cursul Network+](/network-plus-start/).

## Laborator progresiv, etapa 06: rutare

Extinde [topologia comună a cursului](/network-plus-start/#laborator-progresiv-n10-009) într-o copie izolată a simulatorului. Salvează starea inițială sub numele `06-before`.

**Configurează și verifică:** Creează o diagramă, o configurație, o captură, un jurnal, un tichet sau un raport de test. Include cel mai lung prefix, sursa, metricile, rutele statice și implicite, costul OSPF, NAT, PAT, FHRP, VIP și subinterfețele. Asociază fiecare decizie cu R1, R2, SW1, SW2, AP1, SRV1 sau un dispozitiv final. Notează rezultatul așteptat și pe cel observat.

### Introdu o defecțiune și restabilește serviciul

Adaugă o rută mai specifică cu saltul următor greșit. Salvează dovezi despre rută și traseu, apoi elimină ruta.

### Documentul de predat și criteriul de promovare

Predă **`06-routing-technologies-concepts.md`** cu scopul, nodurile afectate, riscul, procedura de revenire și dovezile privind starea inițială, defecțiunea, restabilirea serviciului și eliminarea modificărilor de test.

**Promovare:** Raportul acoperă toate temele și dovedește diagnosticul, restabilirea serviciului și eliminarea modificărilor de test.

[Etapa anterioară](/network-plus/network-services-connectivity-options-architecture/) | [Etapa următoare (în engleză)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/)

### Procedură repetabilă și exemplu completat

Folosește subinterfețele și rutele din curs. Pe R1 configurează OSPF cu `router ospf 1`, `network 10.10.0.0 0.0.255.255 area 0` și `network 10.255.0.0 0.0.0.3 area 0`. Pe R2 adaugă `network 10.255.0.0 0.0.0.3 area 0` și `network 198.51.100.1 0.0.0.0 area 0`. Verifică prin `show ip ospf neighbor` și `show ip route ospf`. Starea vecinului trebuie să fie `FULL`, iar R1 trebuie să învețe `198.51.100.1/32`. Testează cel mai lung prefix cu `show ip route <destination>`. Adaugă NAT/PAT numai pe R2 după ce ai definit interfețele internă și externă. Folosește înregistrarea FHRP furnizată, deoarece topologia de bază are o singură poartă de acces internă.

### Referință pentru examen {#primary-reference}

Compară dovezile cu obiectivul 2.1. Separă observațiile FHRP din fișa furnizată de măsurătorile făcute în simulator.

- [Obiectivele N10-009 în vigoare, versiunea 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
