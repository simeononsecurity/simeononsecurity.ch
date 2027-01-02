---
title: "CompTIA Network+ N10-009: DHCP, depanare DNS și timp securizat"
date: 2023-07-04
lastmod: 2027-01-02
toc: true
draft: false
description: "Diagnostichează eșecurile DHCP și răspunsurile DNS negative din cache. Verifică DNSSEC și sursele de timp cu NTS."
genre: ["CompTIA Network+", "N10-009", "Rețele de calculatoare", "Curs de certificare"]
tags: ["CompTIA Network+", "N10-009", "Servicii de rețea", "Laborator de rețele", "Depanare de rețea", "Pregătire pentru examen"]
cover: "/img/cover/A_cartoon_illustration_showcasing_various_networks.webp"
coverAlt: "O ilustrație de desen animat care prezintă diferite componente de rețea și opțiuni de conectivitate în cloud"
coverCaption: "Eliberați puterea serviciilor de rețea și a conectivității cloud"
archive-genres: ["DHCP", "NTP", "Rețea", "Schimbul de date", "Servicii de rețea"]
archive-tags: ["arhitectura coloanei vertebrale și a frunzelor", "arhitectura rețelei corporative", "arhitectura rețelei de coloană vertebrală și a rețelei foliare", "arhitectură de rețea pe trei niveluri", "arhitectură pe trei niveluri", "arhitectură", "beneficiile rețelelor definite de software", "centru de date local", "colocare", "concepte de cloud", "conectivitate cloud pentru sucursale", "explorarea DHCP", "Fibre Channel peste Ethernet", "fluxuri de trafic", "iSCSI", "NTP", "opțiuni de conectivitate în cloud", "opțiuni de conectivitate", "rețea corporativă", "rețeaua centrului de date", "rețele de stocare", "rețele definite de software", "sincronizarea timpului în rețea", "sucursală", "tipuri de rețele de stocare", "înțelegerea DNS"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Înapoi la cursul Network+](/network-plus-start)

## Introducere

În lumea rețelelor, diverse servicii, opțiuni de conectivitate și cadre arhitecturale joacă un rol crucial în stabilirea unei comunicări eficiente și fiabile. Acest articol va explora trei servicii de rețea esențiale, și anume Dynamic Host Configuration Protocol (DHCP), Domain Name System (DNS) și Network Time Protocol (NTP). Vom aprofunda funcționalitățile acestora, vom discuta despre arhitectura de bază a rețelelor corporative și a centrelor de date și vom oferi o prezentare generală a conceptelor de cloud și a opțiunilor de conectivitate.

## DHCP: simplificarea configurării rețelei

{{< youtube id="e6-TaH5bkjo" >}}

**Protocolul de configurare dinamică a gazdelor (DHCP)** este un serviciu de rețea care automatizează atribuirea adreselor IP și a parametrilor de configurare a rețelei către dispozitivele conectate la o rețea. Prin atribuirea dinamică a adreselor IP, DHCP simplifică procesul de configurare a rețelei, în special în mediile de mari dimensiuni.

### Domeniu de aplicare și intervale de excludere

Un domeniu de cuprindere DHCP definește un interval de adrese IP care pot fi atribuite dispozitivelor. În cadrul unui domeniu de cuprindere, pot fi definite intervale de excludere pentru a rezerva anumite adrese IP pentru atribuirea statică sau pentru a împiedica alocarea dinamică a acestora către dispozitive.

### Rezervare și alocare dinamică

O rezervare DHCP leagă o adresă de identificatorul unui client. O imprimantă cu rezervare solicită în continuare o concesiune. O excludere scoate o adresă din intervalul dinamic pentru un dispozitiv configurat manual. Verifică adresa primită de client.

Pe de altă parte, atribuirea dinamică presupune alocarea adreselor IP disponibile din domeniul DHCP către dispozitivele care solicită conectivitate la rețea. Atribuirea dinamică este utilă pentru dispozitivele care nu necesită o adresă IP fixă.

### Durata concesiunii și opțiunile intervalului DHCP {#lease-time-and-scope-options}

Atunci când un dispozitiv obține o adresă IP de la un server DHCP, o face pentru o perioadă specifică numită "lease time". Timpii de închiriere pot fi personalizați pentru a satisface cerințele mediului de rețea. În plus, opțiunile de domeniu de aplicare DHCP pot fi configurate pentru a oferi dispozitiveilor parametri suplimentari, cum ar fi adresele serverului DNS și gateway-urile implicite.

### Retransmiterea solicitărilor DHCP între subrețele {#dhcp-relay-și-ip-helperudp-forwarding}

Un releu DHCP transmite mesaje între clienți și servere din subrețele diferite. Într-o configurație IPv4 simplă, serverul folosește adresa releului `giaddr` pentru a alege subrețeaua clientului și intervalul. Compară adresa primită și intervalul ales pentru a separa o problemă la releu de lipsa adreselor. [RFC 2131, secțiunea 4.3.1](https://www.rfc-editor.org/rfc/rfc2131#section-4.3.1)

## DNS: Traducerea numelor în adrese IP

{{< youtube id="mpQZVYPuDGU" >}}

**Sistemul de nume de domenii (DNS)** este un serviciu de rețea esențial care traduce numele de domenii lizibile de către om în adresele IP corespunzătoare, permițând dispozitivelor să se localizeze și să comunice între ele pe internet și în alte rețele.

### Tipuri de înregistrări și ierarhie globală

DNS utilizează diverse tipuri de înregistrări pentru a gestiona diferite tipuri de informații. Acestea includ:

- **Adresă (A)**: Mappează un nume de domeniu cu o adresă IPv4.
- **AAAA**: Mapă un nume de domeniu cu o adresă IPv6.
- **Nume canonic (CNAME)**: Oferă un alias sau un nume alternativ pentru un nume de domeniu existent.
- **Schimb de e-mail (MX)**: Specifică serverul de poștă electronică responsabil pentru acceptarea mesajelor de e-mail pentru un domeniu.
- **Start of authority (SOA)**: Conține informații administrative despre o zonă DNS.
- **Pointer (PTR)**: Efectuează o căutare DNS inversă, care corelează o adresă IP cu un nume de domeniu.
- **Text (TXT)**: Stochează date text arbitrare asociate unui domeniu.
- **Service (SRV)**: Define locația unor servicii specifice în cadrul unui domeniu.
- **Server de nume (NS)**: Indică serverele DNS autoritare pentru un domeniu.

Serverele rădăcină sunt autoritative pentru zona rădăcină. Ele îndrumă rezolvoarele către serverele domeniilor de nivel superior, precum .com și .org. Acestea la rândul lor indică serverele domeniilor delegate.

### DNS intern vs. DNS extern și transferuri de zone

DNS poate fi clasificat în DNS intern și DNS extern. DNS intern se ocupă de rezolvarea numelor în cadrul rețelei private a unei organizații, în timp ce DNS extern gestionează rezolvarea pentru domeniile accesibile publicului.

Transferurile de zonă sunt mecanisme utilizate pentru a replica datele zonei DNS între serverele de nume autoritare. Aceste transferuri asigură informații coerente și actualizate pe mai multe servere DNS.

### Păstrarea răspunsurilor DNS și durata de viață (TTL) {#dns-caching-și-time-to-live-ttl}

Memoria cache DNS păstrează răspunsurile pentru a reduce solicitările repetate. TTL limitează durata reutilizării în condiții normale. După o schimbare, compară separat răspunsurile autoritative și cele ale rezolvorului recursiv.

### Rezoluția DNS inversă și căutarea recursivă {#reverse-dns-și-căutarea-recursivă}

Reverse DNS, cunoscut și sub numele de reverse lookup, este procesul de rezolvare a unei adrese IP cu numele de domeniu corespunzător. Recursive lookup se referă la procesul de interogare DNS prin care un rezolvator DNS traversează ierarhia DNS pentru a obține adresa IP asociată cu un anumit nume de domeniu.

## NTP: Sincronizarea timpului în rețea

**Network Time Protocol (NTP)** este un protocol de rețea care asigură o sincronizare precisă a timpului între dispozitive și rețele. Cronometrarea precisă a timpului este vitală pentru numeroase funcții de rețea, inclusiv autentificarea, înregistrarea și coordonarea între sisteme.

### Nivelurile ierarhiei NTP și sursele de timp {#stratum-și-surse-de-timp}

Stratul NTP arată poziția în ierarhia de sincronizare. Un server primar de strat 1 se conectează la un ceas de referință, de exemplu un receptor GNSS. Un server sincronizat prin NTP anunță următorul strat față de sursa sa. Verifică și abaterea, întârzierea și starea sursei. Stratul nu măsoară eroarea curentă a ceasului. [Specificația NTPv4](https://www.rfc-editor.org/rfc/rfc5905)

### Clienți și servere

Într-o infrastructură NTP, clienții interoghează serverele NTP pentru a obține informații precise despre timp. Serverele NTP mențin referințe temporale precise și furnizează servicii de sincronizare clienților.

### Verifică o sursă de timp autentificată {#verify-authenticated-time-source}

Folosește înregistrările furnizate. Politica locală cere un eșantion autentificat prin Network Time Security (NTS) și o abatere absolută a ceasului de cel mult 10 ms. Sursa A raportează o abatere de 2 ms. Stabilirea cheilor NTS a reușit, dar ultimul eșantion nu are autentificarea NTS confirmată. Sursa B raportează o abatere de 8 ms și un eșantion de timp autentificat valid.

Alege sursa B. Ambele abateri se încadrează în limită, însă numai B îndeplinește ambele cerințe. Schimbul de chei pregătește clientul pentru NTS. Clientul mai trebuie să verifice autentificarea eșantionului NTP pe care îl folosește.

În rezultatul retestării, păstrează sursa selectată, abaterea observată și rezultatul autentificării pentru același eșantion. Dacă lipsește o înregistrare, sursa de timp rămâne neverificată. [Specificația Network Time Security](https://www.rfc-editor.org/rfc/rfc8915)

După o întrerupere a legăturii, ultima probă autentificată de la B se dovedește a fi anterioară întreruperii. Cea mai nouă probă arată o abatere de 4 ms, fără un rezultat al autentificării verificat. Lasă sursa B neverificată până când o probă nouă și autentificată respectă limita de 10 ms. Notează ora, abaterea și rezultatul autentificării pentru aceeași probă.

## Arhitectura de rețea corporativă și de centru de date

{{< youtube id="23H0nA-_4YE" >}}

Pentru a asigura operațiuni de rețea eficiente și scalabile, organizațiile implementează adesea cadre arhitecturale specifice. Două arhitecturi de rețea utilizate în mod obișnuit sunt arhitectura pe trei niveluri și arhitectura cu coloană vertebrală și frunze.

### Arhitectura pe trei niveluri

Arhitectura pe trei niveluri cuprinde următoarele niveluri:

1. **Core**: Stratul de bază asigură conectivitatea de mare viteză între diferitele părți ale rețelei și servește drept coloana vertebrală pentru transmiterea datelor.
2. **Capa de distribuție/agregare**: Stratul de distribuție agregă conexiunile de la switch-urile din stratul de acces și asigură funcții de aplicare a politicilor, filtrare și securitate.
3. **Acces/Edge**: Stratul de acces conectează dispozitivele utilizatorilor finali, cum ar fi calculatoarele și telefoanele IP, la rețea.

Această arhitectură asigură scalabilitate, toleranță la erori și segmentarea logică a serviciilor de rețea.

### Rețele definite prin software (SDN) {#software-defined-networking}

Software-Defined Networking (SDN) este o abordare arhitecturală care separă planul de control, responsabil cu luarea deciziilor în rețea, de planul de date, responsabil cu transmiterea datelor. SDN este alcătuită din următoarele straturi:

1. **Application Layer**: Acest strat include aplicațiile și serviciile de rețea care interacționează cu controlerul SDN.
2. **Control Layer**: Stratul de control este format din controlerul SDN, care gestionează politicile și configurația rețelei.
3. **Stratul de infrastructură**: Stratul de infrastructură cuprinde comutatoare și routere de rețea care transmit pachetele de date în conformitate cu instrucțiunile controlerului SDN.
4. **Management Plane**: Planul de gestionare se ocupă de sarcinile de gestionare a rețelei, cum ar fi monitorizarea, aprovizionarea și securitatea.

SDN oferă flexibilitate, gestionare centralizată și programabilitate, permițând organizațiilor să își adapteze infrastructura de rețea la cerințele în schimbare.

### Arhitectură cu comutatoare de acces și de interconectare {#arhitectura-de-tip-spine-and-leaf}

Arhitectura spine and leaf este o soluție scalabilă și cu lățime de bandă mare pentru rețelele centrelor de date. Ea este formată din următoarele componente:

- **Control definit prin software**: Topologia spine-leaf descrie legăturile dintre comutatoare. Un controler SDN opțional administrează central politicile.
- **Comutarea de vârf de raft**: Fiecare rack din centrul de date este conectat la un comutator de top-of-rack, care asigură conectivitatea cu serverele și alte dispozitive.
- **Backbone**: Stratul de coloană vertebrală este format din switch-uri de mare viteză care interconectează toate switch-urile leaf.
- **Fluxuri de trafic**: În arhitectura spine și leaf, fluxurile de trafic se produc atât în direcția nord-sud (între centrul de date și rețelele externe), cât și est-vest (între serverele din cadrul centrului de date).

Această arhitectură oferă performanțe îmbunătățite, scalabilitate și toleranță la erori pentru mediile centrelor de date.

## Concepte de cloud și opțiuni de conectivitate

Cloud computing a revoluționat modul în care organizațiile stochează, procesează și accesează datele și aplicațiile. Înțelegerea conceptelor de cloud și a opțiunilor de conectivitate este crucială pentru a profita de avantajele serviciilor de cloud.

### Sucursală vs. Centru de date la fața locului vs. Colocare

{{< youtube id="-V2NJCS6qSE" >}}

Atunci când iau în considerare conectivitatea în cloud, organizațiile trebuie să aleagă între diferite opțiuni de implementare, cum ar fi:

- **Sucursala**: O sucursală poate folosi un serviciu al operatorului sau un tunel VPN printr-o conexiune disponibilă. Alege separat transportul și criptarea.
- **Centru de date local**: O interconectare directă oferă o cale privată. Verifică separat criptarea. AWS Direct Connect nu criptează implicit traficul în tranzit. [Criptarea în AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)
- **Colocare**: Organizațiile care își colocalizează infrastructura în centre de date terțe pot profita de opțiunile de conectivitate ale centrului de date, cum ar fi conexiunile încrucișate directe cu furnizorii de servicii cloud.

Fiecare opțiune de implementare are considerații unice în ceea ce privește proiectarea, securitatea și performanța rețelei.

### Rețele de stocare (SAN) {#storage-area-networks}

{{< youtube id="prkPpAPm4lA" >}}

Rețelele de stocare (SAN) oferă conectivitate de stocare de înaltă performanță prin rețele dedicate. SAN-urile acceptă diverse tipuri de conexiuni, inclusiv:

- **Fibre Channel over Ethernet (FCoE)**: FCoE permite transportul traficului de stocare Fibre Channel pe rețele Ethernet, reducând astfel nevoia de rețele separate specifice de stocare.
- **Fibre Channel**: Fibre Channel este un protocol de stocare de mare viteză care facilitează transferurile de date rapide și fiabile între servere și dispozitivele de stocare.
- **Internet Small Computer Systems Interface (iSCSI)**: iSCSI permite accesul la stocarea la nivel de bloc prin rețele IP, ceea ce face din acesta o alternativă accesibilă și flexibilă la Fibre Channel.

SAN-urile sunt esențiale pentru aplicațiile care necesită acces de mare viteză și cu latență redusă la resursele de stocare.

## Concluzie

Serviciile de rețea, opțiunile de conectivitate și cadrele arhitecturale constituie fundamentul comunicațiilor moderne și al schimbului de date. DHCP simplifică configurarea rețelei, DNS traduce numele de domeniu în adrese IP, iar NTP asigură o sincronizare precisă a timpului. Înțelegerea arhitecturii rețelelor corporative și a centrelor de date, cum ar fi arhitectura pe trei niveluri și arhitectura de tip "spine and leaf", ajută la proiectarea unor rețele scalabile și eficiente. În plus, familiarizarea cu conceptele de cloud și opțiunile de conectivitate permite organizațiilor să ia decizii în cunoștință de cauză cu privire la valorificarea serviciilor de cloud. Prin însușirea acestor concepte fundamentale, administratorii de rețea pot construi infrastructuri de rețea robuste și fiabile care să răspundă nevoilor în evoluție ale întreprinderilor.

## Referințe

- DHCP: [RFC 2131](https://www.ietf.org/rfc/rfc2131.txt)
- DNS: [RFC 1035](https://www.ietf.org/rfc/rfc1035.txt)
- [NTPv4](https://www.rfc-editor.org/rfc/rfc5905)
- [NTS](https://www.rfc-editor.org/rfc/rfc8915)
- Concepte de cloud: [Prezentare generală a tehnologiei cloud](https://aws.amazon.com/what-is-cloud-computing/)
- [Obiectivul 3.4 din N10-009, configurarea serviciilor de rețea (versiunea 6.0, PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Obiective de examen privind serviciile IPv6 și căile de administrare

Gazdele IPv6 formează adrese din anunțurile routerelor prin autoconfigurare fără stare (SLAAC). În funcție de proiect, DHCPv6 furnizează și el parametri. DNSSEC validează originea și integritatea datelor DNS. DNS prin HTTPS și DNS prin TLS criptează transportul între client și rezolvator, dar singure nu garantează corectitudinea răspunsului. NTP sincronizează ceasurile. Protocolul de timp precis oferă sincronizare mai exactă în rețelele compatibile. Network Time Security autentifică schimburile NTP. Alege sursa de timp și protecția după cerințele de precizie și încredere.

Un VPN între sedii unește rețele, iar un VPN între client și sediu conectează un utilizator la distanță. Un portal fără client dedicat oferă acces prin navigator. Tunelul divizat trimite anumite destinații prin VPN și restul prin legătura locală. Tunelul complet trimite traficul rutat al clientului prin poarta VPN. Indică rutele, serviciul DNS și controalele fiecărei soluții.

Administrarea folosește SSH, interfață grafică, API sau consolă. Un server intermediar oferă un punct de acces controlat. Administrarea în bandă folosește rețeaua de producție. Administrarea în afara benzii folosește o cale separată, utilă la avarii, cu propriile controale de acces și monitorizare. Notează utilizatorii autorizați și destinația jurnalelor de acces.

## Deosebește asocierile locale de răspunsurile DNS (obiectivul 3.4)

O stație deschide versiunea veche a site-ului, alta ajunge la noul server. Ambele primesc răspunsul așteptat când interoghează direct același rezolvator DNS. **Compară adresa folosită de fiecare aplicație cu răspunsul rezolvatorului.**

Fișierul hosts local asociază nume cu adrese pe o singură mașină. În funcție de sistem și aplicație, intrarea locală are uneori prioritate față de DNS. Verifică fișierul, ordinea rezolvării și memoria cache a aplicației pe stația afectată. O interogare DNS directă sare peste unii pași.

Pe hârtie, atribuie stației PC-A o intrare hosts veche pentru `app.lab.example` și serverului SRV1 înregistrarea DNS curentă. Explică de ce modificarea înregistrării comune ar afecta alți clienți. După corectarea locală aprobată, verifică adresa obținută și conținutul site-ului.

### Rezolvă problema unui răspuns DNS învechit (obiectivul 3.4)

Analizează pe hârtie o migrare planificată. **Serverul primar** deține zona actualizată. **Serverul secundar** primește o copie prin transfer de zonă. Ambele răspund cu autoritate pentru zona lor. Un **rezolvator recursiv** urmează trimiterile sau folosește un răspuns din memoria cache în numele clientului.

| Sistem interogat | Numărul de serie al zonei | Răspuns pentru serviciu |
|---|---|---|
| Primar | 42 | Adresă nouă |
| Secundar | 41 | Adresă veche |
| Rezolvator recursiv, răspuns fără autoritate | Neafișat | Adresă veche, mai sunt 90 de secunde din TTL |

**Prima verificare.** Examinează replicarea către secundar. Reîmprospătarea memoriei clientului lasă un server cu autoritate să răspundă cu date vechi. Când seriile coincid, verifică ambele răspunsuri cu autoritate și repetă interogarea rezolvatorului după expirarea vechiului TTL. Verifică separat A sau AAAA din zona directă și PTR din zona inversă. Actualizarea unei zone nu o actualizează automat pe cealaltă.

### Diagnostichează un răspuns DNS negativ din cache {#diagnose-cached-negative-dns-answer}

**Compară răspunsul autoritativ cu memoria cache a resolverului recursiv.** La 10:00:00, resolverul a stocat `NXDOMAIN` pentru `app.lab.example` timp de 120 de secunde. La 10:00:40, ambele servere autoritative aveau noua înregistrare `A`. La 10:01:00, resolverul răspundea încă `NXDOMAIN`, cu 60 de secunde rămase pentru răspunsul negativ.

**Păstrează înregistrarea nouă.** Notează resolverul, codul de răspuns și TTL-ul rămas. La 10:02:05, repetă interogarea `A` prin același resolver și verifică adresa serviciului. Dacă o interogare separată `AAAA` returnează `NOERROR`, o secțiune de răspuns goală și înregistrarea `SOA` a zonei, numele există fără o înregistrare de tipul cerut.

[Cum stochează resolverele recursive răspunsurile negative](https://www.rfc-editor.org/rfc/rfc2308.html#section-5)

### Verifică ruta IPv6 implicită (obiectivul 3.4)

Un client primește o adresă IPv6 prin DHCPv6 și rezolvă înregistrarea AAAA a unui server. Transferurile locale funcționează, dar lipsește ruta dincolo de subrețea. Verifică anunțul routerului și **durata de valabilitate a routerului**. Valoarea zero exclude expeditorul ca router implicit. Simpla atribuire DHCPv6 nu oferă o poartă implicită. Cu SLAAC verifică și dacă prefixul anunțat permite configurarea autonomă.

### Alege o cale de acces în timpul unei avarii (obiectivul 3.5)

O defecțiune de rutare în producție izolează serverul intermediar obișnuit. Trecerea de la interfața grafică la SSH pe aceeași rută defectă nu ajută. Alege o **consolă în afara benzii** autorizată, accesibilă independent. Verifică identitatea și jurnalizarea sesiunilor înainte de întreținere. După restabilirea rutării, testează administrarea în bandă de pe serverul intermediar și confirmă reluarea verificărilor automate prin API.

### Alege o interfață de administrare (obiectivul 3.5)

Folosește **SSH** pentru o sesiune criptată în linie de comandă, o **interfață grafică de utilizator (GUI)** pentru vizualizarea interactivă a stării sau o **interfață de programare a aplicațiilor (API)** pentru interogări repetabile de inventar. O **consolă** locală oferă acces direct când rețeaua cade. Un server de consolă la distanță necesită în continuare o rută funcțională către administrator. Verifică rețeaua de administrare înainte de a conta pe recuperarea de la distanță.

### Deosebește rezervările de excluderi (obiectivul 3.4)

O imprimantă are nevoie de o adresă previzibilă prin DHCP. O **rezervare** asociază adresa cu identitatea de client a imprimantei. Un router configurat manual nu folosește o concesiune. Ține adresa sa în afara intervalului dinamic sau definește o **excludere**. Verifică adresa închiriată imprimantei și compară poarta și rezolvatorul oferite cu opțiunile aprobate ale domeniului DHCP. Dacă adaptorul se schimbă, verifică identificatorul clientului înainte de modificarea domeniului.

### Protejează transferul de zonă și verifică vederile DNS (obiectivul 3.4)

Interoghează rezolvorul intern din rețeaua internă și pe cel public din rețeaua destinată lui. Primul trebuie să dea adresa privată a aplicației, iar al doilea pe cea a serviciului public. Înregistrează răspunsul și TTL. Verifică rezolvorul clientului și vederea configurată înainte de a modifica o zonă.

Un server secundar autorizat trebuie să primească noul număr de serie al zonei interne. TSIG autentifică mesajele DNS cu un secret partajat și protejează integritatea. Pentru confidențialitatea conținutului în tranzit, folosește transferul prin TLS cu autentificarea și autorizarea participanților, dacă există suport. Verifică numerele de serie și faptul că numai serverele secundare autorizate efectuează transferuri. [Specificația TSIG](https://www.rfc-editor.org/rfc/rfc8945) · [Cerințele transferului prin TLS](https://www.rfc-editor.org/rfc/rfc9103#section-7.5)

### Verifică DNSSEC pe DNS criptat (obiectivul 3.4) {#check-dnssec-over-encrypted-dns}

Laboratorul cere o conexiune autentificată de DNS prin HTTPS (DoH) și validare DNSSEC. Ambele rezolvoare trec verificarea conexiunii DoH. Rezolvorul A oferă răspunsul așteptat pentru o înregistrare cu semnătură validă. Respinge înregistrarea furnizată cu semnătură nevalidă și înregistrează o eroare de validare DNSSEC. Rezolvorul B oferă ambele răspunsuri.

Aprobă A pentru această politică. Notează rezultatul conexiunii DoH și ambele rezultate DNSSEC pentru același rezolvor. Conexiunea criptată confirmă protecția transportului în această probă. Cele două înregistrări semnate arată dacă rezolvorul impune validarea.

[Cerințe de validare DNSSEC](https://www.rfc-editor.org/rfc/rfc4035#section-5)

## Pașii următori

Continuă cu [Cloud computing și infrastructură (în engleză)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) sau revino la [cursul Network+](/network-plus-start/).

## Laborator progresiv, etapa 05: servicii de rețea

Extinde [topologia comună](/network-plus-start/#laborator-progresiv-n10-009) într-o copie izolată a simulatorului. Salvează starea `05-before`.

**Configurează și verifică.** Notează rezultatele așteptate și observate pentru DORA și releul DHCP, recursia DNS, transferuri protejate, vederi DNS, DNSSEC, DoH, DoT, NTP, PTP, NTS, administrare prin VPN, servere intermediare și arhitecturi. Leagă fiecare decizie de un echipament din topologie.

### Defecțiune și remediere

Configurează o adresă greșită la releul DHCP. Arată că oferta lipsește, corectează adresa și reînnoiește concesiunea clientului.

### Localizează cauza unei atribuiri DHCP eșuate (obiectivele 3.4 și 5.3) {#locate-failed-dhcp-lease}

PC-A ajunge încă la SRV1 cu o adresă DHCP a cărei perioadă de închiriere este activă. PC-B pornește fără adresă atribuită. Ambele porturi fac parte din VLAN 10. Localizează primul punct de întrerupere din înregistrările oferite.

| Observație | Interpretare |
|---|---|
| Mesajul `DHCPDISCOVER` de la PC-B ajunge la R1 pe VLAN 10. | Mesajul de difuzare al clientului ajunge la releu. |
| R1 trimite solicitarea la o adresă greșită de server. | Destinația releului diferă de adresa SRV1 din configurația de referință. |
| SRV1 nu înregistrează nicio solicitare de la PC-B. Grupul `USERS` are șapte adrese libere. | Eroarea apare înainte ca SRV1 să atribuie o adresă. |

Restabilește SRV1 ca destinație a releului din laborator. Pornește un schimb nou pe PC-B. Înregistrează descoperirea, oferta, cererea și confirmarea (DORA). Compară adresa, prefixul, gateway-ul și serverul DNS cu planul de rețea. Conexiunea funcțională a lui PC-A confirmă serviciul doar pentru acel client.

[Atribuirea adreselor prin DHCP, RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html#section-3.1)

### Livrabil și criteriu de promovare

Predă **`05-network-services-connectivity-options-architecture.md`** cu scopul, nodurile afectate, riscul, revenirea, dovezile inițiale, dovezile defectului și ale remedierii și confirmarea curățării.

**Promovat.** Fișa tratează toate subiectele și atestă diagnosticul, restabilirea serviciului și curățarea.

[Etapa anterioară (în engleză)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) | [Etapa următoare](/network-plus/routing-technologies-concepts/)

### Procedură repetabilă și date de exemplu

Activează DHCP pe SRV1. Creează intervalul `USERS` cu gateway `10.10.10.1`, DNS `10.10.30.10`, început `10.10.10.100` și mască `255.255.255.0`. Adaugă `ip helper-address 10.10.30.10` pe R1 G0/1.10. Limitează intervalul la 25 de adrese. PC-A trebuie să obțină prin DHCP o adresă disponibilă între `10.10.10.100` și `10.10.10.124`, cu prefixul /24. Notează descoperirea, oferta, cererea și confirmarea (DORA) în modul de simulare. Datele de timp furnizate sunt `NTPv4 source 10.10.30.10, stratum 3, offset 4 ms` · `NTS cookie accepted, authenticated NTP exchange` · `PTP grandmaster GM1, offset 180 ns`. Pentru DoH, DoT, transferuri protejate și servere intermediare, înregistrează alegerile de proiectare. Packet Tracer nu implementează integral aceste funcții.

### Referințe de examen

- [Obiectivele examenului CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Obiectivele N10-009 în vigoare, versiunea 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
