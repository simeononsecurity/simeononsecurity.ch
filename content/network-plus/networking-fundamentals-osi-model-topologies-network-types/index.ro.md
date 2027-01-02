---
title: "CompTIA Network+ N10-009: urmărirea pachetelor OSI și verificarea tunelurilor"
date: 2023-07-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Urmărește pachete prin VLAN-uri și rețele virtuale. Verifică retransmiterea GRE și protecția IPsec pentru N10-009."
genre: ["CompTIA Network+", "N10-009", "Rețele de calculatoare", "Curs de certificare"]
tags: ["CompTIA Network+", "N10-009", "Modelul OSI și rețele moderne", "Laborator de rețele", "Depanare de rețea", "Pregătire pentru examen"]
cover: "/img/cover/A_symbolic_illustration_of_interconnected_nodes.webp"
coverAlt: "O ilustrare simbolică a nodurilor interconectate care formează o rețea."
coverCaption: "Dezlănțuirea puterii noțiunilor de bază ale rețelelor."
archive-genres: ["Comunicarea datelor", "Rețea"]
archive-tags: ["CAN", "DSL", "hipervizor", "internet prin cablu", "legături prin satelit", "linie închiriată", "MAN", "metro-optic", "mGRE", "Modelul OSI", "MPLS", "NFV", "rețea client-server", "SAN", "SDWAN", "straturi de rețea", "tipuri de rețele", "topologie bus", "topologie de plasă", "topologie hibridă", "topologie în inel", "topologie în stea", "vNIC", "vSwitch", "WAN", "WLAN", "încapsularea datelor"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Înapoi la cursul Network+](/network-plus-start)

Bazele rețelelor joacă un rol crucial în lumea interconectată de astăzi. Fie că este vorba de navigarea pe internet, de trimiterea de e-mailuri sau de streaming video, toate aceste activități se bazează pe o infrastructură de rețea robustă. În acest articol, vom oferi o prezentare generală a **fundamentelor de rețea**, începând cu conceptele **modeluluiOSI** și **capsulării**. De asemenea, vom explora diferite **topologii de rețea** și caracteristicile acestora.

## Prezentare generală a modelului OSI și a conceptelor de încapsulare

Modelul **OSI (interconectarea sistemelor deschise)** este un cadru conceptual care definește funcțiile unei rețele în șapte straturi diferite. Fiecare strat are responsabilități specifice și interacționează cu straturile de deasupra și de sub el. Înțelegerea modelului OSI este esențială pentru a înțelege modul în care sunt transmise și procesate datele într-o rețea.

### Modelul OSI Straturi

{{< youtube id="G7aVKgGUe9c" >}}

1. **Nivelul 1 - fizic**: Nivelul fizic se ocupă de transmiterea și recepția efectivă a fluxurilor de biți brute pe suporturi fizice, cum ar fi firele de cupru, cablurile de fibră optică sau conexiunile fără fir.

2. **Nivelul 2 - Legătura de date**: Stratul legăturii de date transportă cadre între interfețe de rețea conectate direct. Receptoarele Ethernet folosesc secvența de verificare a cadrului pentru a detecta erori și elimină cadrele care nu trec verificarea.

3. **Nivelul 3 - Rețea**: Stratul rețea facilitează rutarea pachetelor de date de la sursă la destinație prin mai multe noduri de rețea. Acesta abordează probleme legate de **congestia rețelei**, **rutarea pachetelor** și **adresarea IP**.

4. **Nivelul 4 - Transport**: Protocoalele de transport transferă date între punctele terminale ale aplicațiilor. TCP asigură livrarea fiabilă și în ordine prin confirmări de primire și retransmisii. UDP trimite datagrame fără garanția livrării. Alege comportamentul de transport potrivit aplicației. Vezi [specificația UDP](https://www.rfc-editor.org/rfc/rfc768) (RFC 768).

5. **Nivelul 5 - Sesiune**: Stratul de sesiune stabilește, menține și termină sesiunile de comunicare între aplicații. Acesta gestionează **controlul dialogului** și **sincronizarea** între dispozitive.

6. **Nivelul 6 - Prezentare**: Stratul de prezentare se concentrează pe **sintaxa** și **semantica** informațiilor schimbate între aplicații. Acesta se ocupă de **criptarea datelor**, **comprimarea** și **formatul** pentru o interpretare corectă.

7. **Nivelul 7 - Aplicație**: Stratul de aplicații reprezintă aplicațiile și serviciile de rețea reale utilizate de utilizatorii finali. Acesta furnizează servicii precum **curierul electronic**, **transferul de fișiere**, **navigarea pe internet** și **accesul la distanță**.

### Încapsularea și decapsularea datelor în cadrul contextului modelului OSI

{{< youtube id="_fPzeQ9PHhA" >}}

Încapsularea datelor este procesul de adăugare a antetelor și a remorcilor specifice protocolului la încărcătura utilă la fiecare nivel al modelului OSI. Această încapsulare permite datelor să traverseze rețeaua și să ajungă la destinația dorită. În schimb, decapsularea presupune eliminarea antetelor și a remorcilor adăugate în fiecare strat al modelului OSI pentru a extrage încărcătura utilă originală.

În contextul modelului OSI, următoarele elemente contribuie la încapsularea și decapsularea datelor:

- **Antet Ethernet**: Antetul Ethernet conține adresele MAC ale sursei și destinației și un câmp pentru tip sau lungime. Secvența de verificare se află în partea finală a cadrului.

- **În antetul protocolului Internet (IP)**: Antetul IP include adresele IP sursă și destinație, identificarea pachetului, time-to-live și alți parametri esențiali pentru comunicarea bazată pe IP.

- **Antetele protocolului de control al transmisiei (TCP) și protocolului datagramelor utilizatorului (UDP)**: Ambele antete conțin numere de port și un câmp pentru suma de control. TCP include un număr de secvență. UDP include un câmp pentru lungime.

- **TCP Flags**: Stegulețele TCP indică funcții de control și opțiuni specifice în timpul unei sesiuni TCP. Acestea includ indicatori pentru stabilirea conexiunilor, confirmarea datelor, terminarea conexiunilor și altele.

- **Payload**: Încărcătura utilă este reprezentată de datele efective care sunt transmise, cum ar fi o pagină web, un mesaj de e-mail sau un fișier media.

- **Unitatea maximă de transmisie (MTU)**: MTU reprezintă dimensiunea maximă a unui pachet de date care poate fi transmis printr-o rețea fără fragmentare.

## Explorarea topologiilor de rețea și a caracteristicilor acestora

{{< youtube id="zbqrNg4C98U" >}}

Topologiile de rețea definesc dispunerea fizică sau logică a dispozitivelor de rețea și interconexiunile dintre acestea. Fiecare topologie are propriile puncte forte și puncte slabe, iar alegerea topologiei potrivite depinde de diverși factori, cum ar fi scalabilitatea, toleranța la erori și costul.

### Topologie de tip plasă

Într-o **topologie de tip plasă completă**, fiecare dispozitiv este conectat la fiecare alt dispozitiv, formând o rețea complet interconectată. Această redundanță asigură o toleranță ridicată la erori, dar poate fi costisitoare și complexă de implementat. Topologiile de tip plasă sunt utilizate în mod obișnuit în infrastructurile critice și în mediile de calcul de înaltă performanță.

Într-o **topologie de tip plasă parțială**, numai anumite perechi de dispozitive au legături directe. Desenează legăturile existente pentru a stabili ce defecțiuni suportă rețeaua.

### Topologia stea/module și rază

Într-o **topologie în stea**, toate dispozitivele sunt conectate la un hub sau la un comutator central. Hub-ul acționează ca un punct central de conectare, facilitând comunicarea între dispozitive. Această topologie este ușor de gestionat și oferă un control centralizat, dar poate crea un singur punct de eșec în cazul în care hub-ul cedează.

### Topologia Bus

Într-o **topologie de bus**, toate dispozitivele sunt conectate la o singură linie de comunicare, numită bus. Datele sunt transmise secvențial de-a lungul autobuzului, iar dispozitivele primesc datele care le sunt destinate. Topologiile de tip bus sunt simple și rentabile, dar pot suferi congestii de rețea și au o scalabilitate limitată.

### Topologie în inel

Într-o **topologie în inel**, dispozitivele sunt conectate într-un lanț circular, fiecare dispozitiv fiind conectat la următorul, iar ultimul dispozitiv se conectează înapoi la primul. Datele circulă într-o singură direcție în jurul inelului. Topologiile în inele oferă un acces echitabil și pot gestiona sarcini mari de trafic, dar pot suferi de întreruperi ale rețelei în cazul în care un dispozitiv cedează.

### Topologie hibridă

O **topologie hibridă** combină mai multe topologii pentru a forma o rețea mai flexibilă și mai scalabilă. De exemplu, o combinație de topologii în stea și în inel poate oferi redundanță și toleranță la erori, menținând în același timp scalabilitatea.

## Tipuri și caracteristici ale rețelelor

{{< youtube id="6a-roIeJ_a4" >}}

Rețelele cuprind diferite tipuri de rețele, fiecare dintre ele răspunzând unor nevoi și cazuri de utilizare specifice. Iată câteva tipuri comune de rețele:

### Rețea între noduri cu roluri egale (P2P) {#rețeaua-peer-to-peer-p2p}

Într-o **rețea peer-to-peer (P2P)**, dispozitivele se conectează direct între ele fără a se baza pe un server centralizat. Rețelele P2P sunt adesea utilizate pentru partajarea fișierelor, aplicații colaborative și sisteme descentralizate.

### Rețea client-server

O **rețea client-server** implică clienți, care solicită servicii sau resurse, și servere, care furnizează aceste servicii sau resurse. Rețelele client-server sunt utilizate pe scară largă în mediile de întreprindere, unde controlul centralizat și gestionarea resurselor sunt esențiale.

### Rețea locală (LAN)

O **rețea locală (LAN)** se întinde pe o zonă geografică mică, cum ar fi o clădire de birouri sau o casă. Ea permite dispozitivelor din cadrul rețelei să comunice și să partajeze resurse. LAN-urile sunt utilizate în mod obișnuit pentru comunicarea internă, partajarea fișierelor și a imprimantelor.

### Rețea metropolitană (MAN) {#metropolitan-area-network-man}

O **rețea de zonă metropolitană (MAN)** acoperă o zonă geografică mai mare decât o rețea LAN, dar mai mică decât o rețea WAN. Aceasta conectează mai multe LAN-uri în cadrul unui oraș sau al unei regiuni metropolitane. MAN-urile sunt adesea utilizate de organizațiile care au nevoie de conectivitate de mare viteză între sucursalele sau campusurile lor.

### Rețea de arie largă (WAN) {#wide-area-network-wan}

O **rețea WAN (Wide Area Network) ** se întinde pe o zonă geografică mare, conectând mai multe LAN sau MAN din orașe, țări sau continente diferite. WAN-urile se bazează pe diverse tehnologii de comunicare, cum ar fi liniile închiriate, sateliții și rețelele optice, pentru a transmite date pe distanțe mari.

### Rețea locală fără fir (WLAN)

O **rețea locală fără fir (WLAN)** oferă conectivitate fără fir într-o zonă limitată, folosind de obicei tehnologia Wi-Fi. WLAN-urile se găsesc în mod obișnuit în case, birouri, cafenele și spații publice, permițând utilizatorilor să își conecteze dispozitivele fără cabluri fizice.

### Rețea personală (PAN) {#personal-area-network-pan}

O **rețea de zonă personală (PAN)** acoperă o zonă restrânsă, de obicei în spațiul de lucru al unei persoane sau în împrejurimile imediate. Aceasta permite comunicarea între dispozitivele personale, cum ar fi smartphone-urile, tabletele și dispozitivele purtabile.

### Rețea de campus (CAN) {#campus-area-network-can}

O **rețea de zonă de campus (CAN)** este o rețea care se întinde pe teritoriul unui campus universitar sau al unei mari corporații. Aceasta oferă conectivitate la diverse clădiri și facilități din zona campusului, facilitând comunicarea și partajarea resurselor.

### Rețea de stocare (SAN) {#storage-area-network-san}

O **rețea de stocare (SAN)** este o rețea specializată concepută în scopuri de stocare. Aceasta permite mai multor servere să acceseze resurse de stocare partajate, cum ar fi matricele de discuri sau bibliotecile de benzi, printr-o conexiune de mare viteză.

### Rețea de arie largă definită prin software (SD-WAN) {#software-defined-wide-area-network-sdwan}

**Software-Defined Wide Area Network (SDWAN)** este o tehnologie care simplifică gestionarea și configurarea rețelelor WAN prin separarea planului de control al rețelei de hardware-ul de bază. Aceasta oferă un control centralizat și permite organizațiilor să își gestioneze în mod dinamic infrastructura WAN.

### Comutare cu etichete multiprotocol (MPLS) {#multiprotocol-label-switching-mpls}

**Comutarea multiprotocol prin etichete (MPLS)** transmite traficul pe baza etichetelor. Furnizorii folosesc MPLS pentru a dirija traficul și pentru a oferi servicii de rețea. MPLS în sine nu criptează și nu autentifică pachetele. Adaugă criptare adecvată când ai nevoie de confidențialitate sau integritate.

### Încapsulare multipunct prin mGRE {#multipoint-generic-routing-encapsulation-mgre}

**Multipoint Generic Routing Encapsulation (mGRE)** este o tehnică utilizată pentru a crea rețele private virtuale (VPN) prin încapsularea pachetelor de date și trimiterea lor printr-o rețea multipunct. Aceasta permite o comunicare eficientă între mai multe site-uri sau puncte finale.

### Verifică ce protejează un tunel GRE (obiectivele 1.4 și 1.8) {#verify-gre-forwarding-and-ipsec-protection}

În înregistrarea laboratorului, sucursala ajunge la nodul central prin rețeaua de bază. Nodul central decapsulează un pachet GRE de test și îl trimite către subrețeaua de test. Ambele porți de acces raportează lipsa unei asocieri de securitate IPsec pentru acel trafic, deși politica cere criptare IPsec.

Înregistrează retransmiterea reușită a pachetului de test. Cerința de criptare rămâne neîndeplinită. După schimbarea aprobată, confirmă criptarea în asocierea corespunzătoare, verifică selectorii de trafic și compară contoarele de pachete protejate în același test. GRE asigură încapsularea. Criptarea necesită un mecanism separat.

[Antetul GRE și datele utile](https://www.rfc-editor.org/rfc/rfc2784.html#section-2) · [Asocieri de securitate IPsec](https://www.rfc-editor.org/rfc/rfc4301.html#section-4.1)

## Concepte de rețea virtuală

{{< youtube id="A29g5-Os-u8" >}}

Tehnologiile de virtualizare au revoluționat modul în care sunt proiectate și gestionate rețelele. Iată câteva concepte de rețea virtuală:

### Comutator virtual (vSwitch) {#vswitch}

Un **vSwitch**, sau comutator virtual, este un comutator de rețea bazat pe software care funcționează într-un mediu virtualizat, cum ar fi un hipervizor. Acesta permite comunicarea între mașinile virtuale (VM) și le conectează la rețeaua fizică.

### Carte de interfață de rețea virtuală (vNIC)

O **carte de interfață de rețea virtuală (vNIC)** este o placă de interfață de rețea virtualizată care emulează un adaptor de rețea fizic în cadrul unei mașini virtuale. Aceasta permite mașinilor virtuale să comunice cu comutatorul virtual și cu rețeaua fizică.

### Virtualizarea funcțiilor de rețea (NFV)

**Network Function Virtualization (NFV)** este o abordare care virtualizează funcțiile de rețea, cum ar fi firewall-urile, routerele și balanserii de sarcină, prin rularea acestora pe servere standard în locul dispozitivelor hardware dedicate. Aceasta oferă flexibilitate, scalabilitate și economii de costuri în infrastructura de rețea.

### Hipervizor {#hypervisor}

Un **hipervizor** este un strat software care permite crearea și gestionarea mașinilor virtuale. Acesta asigură abstractizarea hardware, permițând rularea mai multor mașini virtuale pe un singur server fizic.

### Identifică atribuirea VLAN greșită pe un comutator virtual {#find-virtual-switch-vlan-mismatch}

Rezolvă cazul folosind fișele furnizate, fără simulator. Comutatorul virtual din laborator nu are legătură fizică ascendentă. Două mașini virtuale din `VLAN 20` comunică. O a treia folosește aceeași subrețea IPv4, dar este conectată la `VLAN 30` și nu ajunge la celelalte. În laborator nu există rutare între aceste VLAN-uri.

Compară conectarea interfeței virtuale a celei de-a treia mașini cu atribuirea aprobată la `VLAN 20`. După o corecție aprobată, verifică dacă mașinile prevăzute comunică și dacă un dispozitiv separat din `VLAN 30` rămâne izolat. În acest laborator, calea din aceeași gazdă funcționează fără legătură fizică ascendentă. [Ghidul NIST privind segmentarea rețelelor virtuale](https://csrc.nist.gov/pubs/sp/800/125/b/final)

## Legături cu furnizorii

{{< youtube id="M2cJtZXJrpE" >}}

Legăturile furnizorilor se referă la diferitele tipuri de opțiuni de conectivitate oferite de furnizorii de servicii. Iată câteva linkuri de furnizor comune:

### Satelit

**Legăturile prin satelit** utilizează sateliți de comunicații pentru a transmite date pe distanțe mari. Acestea sunt adesea utilizate în zone îndepărtate, unde alte opțiuni de conectivitate sunt limitate.

### Acces la internet prin linia telefonică (DSL) {#digital-subscriber-line-dsl}

**Digital Subscriber Line (DSL)** este o tehnologie care oferă acces la internet de mare viteză prin intermediul liniilor telefonice existente. Oferă viteze mai mari decât conexiunile dial-up tradiționale și este disponibilă pe scară largă în mediile rezidențiale și de afaceri.

### Cablu

**Internetul prin cablu** utilizează aceleași cabluri coaxiale folosite pentru televiziunea prin cablu pentru a oferi acces la internet de mare viteză. Este popular în zonele rezidențiale și oferă viteze mai rapide în comparație cu DSL.

### Linie închiriată {#leased-line}

O **linie închiriată** este o conexiune dedicată, punct la punct, între două locații. Oferă conectivitate previzibilă. Criptează traficul confidențial care trece prin acest circuit.

### Rețea optică metropolitană {#metro-optical}

Rețelele **Metro-optice** utilizează tehnologia fibrei optice pentru a oferi conectivitate de mare viteză în cadrul unei zone metropolitane. Acestea oferă o lățime de bandă mare și o latență redusă, fiind ideale pentru aplicațiile cu utilizare intensivă a datelor.

______

În concluzie, înțelegerea fundamentelor rețelelor este crucială pentru construirea și menținerea unor infrastructuri de rețea fiabile și eficiente. Modelul **OSI** oferă un cadru pentru înțelegerea modului în care datele sunt transmise și procesate pe diferite straturi de rețea. În plus, cunoașterea **topologiilor de rețea** ajută la proiectarea rețelelor care îndeplinesc cerințe specifice de scalabilitate, toleranță la erori și eficiență a costurilor. Prin familiarizarea cu diferite **tipuri de rețele**, **concepte de rețea virtuală** și **legături de furnizor**, putem lua decizii în cunoștință de cauză atunci când configurăm și gestionăm rețele.

Referințe:
- [Modelul OSI prezentat de Cisco](https://learningnetwork.cisco.com/s/article/osi-model-reference-chart)
- [Cum funcționează internetul, Universitatea Stanford](https://web.stanford.edu/class/msande91si/www-spr04/readings/week1/InternetWhitepaper.htm)
- [Obiective actuale N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Obiective de examen privind topologia și direcția traficului

Într-un campus cu trei niveluri, comutatoarele de acces conectează terminale, cele de distribuție agregă accesul și aplică politici, iar nucleul asigură tranzit rapid. Un nucleu consolidat reunește distribuția cu nucleul. În arhitectura cu frunze și coloane, fiecare frunză se conectează la fiecare coloană, făcând previzibil traficul est-vest între servere. Traficul nord-sud trece între centrul de date și rețelele externe. O topologie radială trimite traficul filialelor printr-un nod central. O plasă oferă căi multiple, dar crește costurile legăturilor și administrării. Pe diagramă compară domeniile de avarie, traseele și cerințele de extindere.

### Urmărește o cerere prin model (obiectivele 1.1 și 1.6)

PC-A solicită o pagină de la SRV1 prin R1. Cablarea formează o **stea** în jurul fiecărui comutator de acces. Legătura separată R1 cu R2 conectează direct două capete **punct la punct**. Cererea pentru serverul local nu necesită legătura spre R2.

| Nivel | Dovezi de identificat |
|---|---|
| Fizic și legătură de date | Semnalele transportă un cadru Ethernet către adresa MAC a porții. Secvența de verificare se află în **partea finală a cadrului**. R1 creează alt cadru pentru următoarea rețea. |
| Rețea și transport | Adresa IP de destinație rămâne cea a SRV1. TCP folosește porturi și numere de secvență. Antetul UDP conține port sursă, port destinație, lungime și sumă de control, fără număr de secvență. |
| Sesiune, prezentare și aplicație | Continuitatea sesiunii, codarea textului și un răspuns HTTP ilustrează funcții distincte. O conexiune TCP funcțională nu dovedește singură niciuna dintre ele. |

**Verifică diagnosticul.** Navigatorul primește un răspuns HTTP de succes, dar afișează caractere ilizibile. Compară întâi codarea declarată cu cea reală. Nivelul de prezentare OSI descrie această funcție chiar dacă aplicația face decodarea.

**Deosebește două observații (1.1).** Un comutator raportează opt erori FCS noi la recepție. Aceste erori indică verificări de integritate eșuate. Compară contoarele de la ambele capete și inspectează legătura înainte de a stabili cauza. Antetul UDP din exemplu conține porturile, lungimea și suma de control. Absența unui câmp pentru numărul de secvență este normală. Înainte de a concluziona că mesajele au sosit în altă ordine, verifică metadatele aplicației privind ordinea mesajelor, dacă există.

## Pașii următori {#next-steps}

Continuă cu [Cabluri, conectori și adresare IP (în engleză)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/), apoi revino la [cursul Network+](/network-plus-start/).

## Laborator progresiv, etapa 02: OSI și rețele moderne

Extinde [topologia comună](/network-plus-start/#laborator-progresiv-n10-009) într-o copie izolată a simulatorului. Salvează starea inițială ca `02-before`.

**Configurează și verifică.** Arată legătura dintre PDU-uri, încapsulare și adresele MAC și IP. Asociază cerințele și probele așteptate pentru SD-WAN, VXLAN, configurare automată, încredere zero, SASE, SSE, stivă duală, tuneluri și NAT64 cu echipamente din topologie.

### Defecțiune și remediere

Dezactivează legătura de la SW1 la R1. Compară efectele într-o stea, o plasă completă și una parțială. Restabilește legătura și testează aplicația.

### Livrabil și criteriu de promovare

Predă **`02-networking-fundamentals-osi-model-topologies-network-types.md`** cu scopul, nodurile afectate, riscul, revenirea, dovezile inițiale, ale defectului și ale remedierii și confirmarea curățării.

**Promovat.** Fișa acoperă subiectele și atestă diagnosticul, restabilirea serviciului și curățarea.

[Etapa anterioară (în engleză)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) | [Etapa următoare (în engleză)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/)

### Verifică separat ruta IP și serviciul web

În **modul de simulare**, trimite o PDU simplă din PC-A la SRV1 pentru a genera o cerere de ecou ICMP. Dacă adresa nu este rezolvată, poate apărea mai întâi ARP. Compară detaliile PDU la intrarea și ieșirea din R1. Adresele MAC se schimbă, iar `10.10.10.10` și `10.10.30.10` rămân adresele IPv4 finale. R1 scade TTL.

Într-o probă separată, activează HTTP pe SRV1 și deschide `http://10.10.30.10/` în browserul PC-A. Include TCP și HTTP în filtru. Notează stabilirea conexiunii TCP, cererea HTTP și pagina primită. Ecoul atestă că ruta IP funcționează. Pagina încărcată confirmă restabilirea serviciului web. [Laboratorul Cisco cu PDU simplă](https://contenthub.netacad.com/legacy/I2PT/1.1/en/course/files/3.1.1.3%20Packet%20Tracer%20-%20Explore%20Network%20Functionality%20Using%20PDUs.pdf) · [Laboratorul Cisco de simulare HTTP](https://www.netacad.com/authoring-resources/courses/ff9e491c-49be-4734-803e-a79e6e83dab1/81e2c0bd-a702-5664-a945-dd7059cb0735/en-US/assets/3.5.5-packet-tracer---investigate-the-tcp-ip-and-osi-models-in-action.pdf_en-US_fc8920d4-7025-4939-b4b8-fcb9039dda8b.pdf)

### Compară defecțiunea între topologii (obiectivul 1.6)

Marchează traseul de la PC-A prin SW1 și R1 la SRV1. Oprește doar legătura SW1–R1. Verifică accesul IP și afișarea paginii înainte, în timpul și după defecțiune. A doua legătură SW1–SW2 are alt rol și nu oferă un gateway independent. În schițele cu plasă parțială și completă, scoate o legătură și caută o cale funcțională. Repetă după ce scoți singurul router.

### Alege un proiect de rețea modernă (obiectivul 1.8)

Rezolvă cazurile pe hârtie. Leagă fiecare cerință de un echipament din topologie. În simulator urmărește pachetele și verifică remedierea legăturii.

| Cerință | Decizie | Dovadă de acceptare |
|---|---|---|
| R2 are fibră și legătură mobilă, iar vocea are o limită de pierdere. | SD-WAN selectează calea după politica aplicației și măsurători. | Calea pentru voce se schimbă la depășirea limitei. |
| Două sedii trebuie să extindă segmentul Ethernet al unui client. | VXLAN încapsulează cadrele în rețeaua rutată. | Identificatorul coincide, iar ceilalți clienți rămân izolați. |
| Înlocuitorul pentru SW2 trebuie să primească setările aprobate. | Configurarea automată autentifică dispozitivul. | Inventarul și înregistrarea coincid pentru dispozitiv, locație și revizie. |
| Un operator la distanță are nevoie doar de citire. | Încrederea zero verifică identitatea, dispozitivul și acțiunea. | Citirea permisă reușește și modificarea este refuzată. |
| Utilizatorii cer filtrare web și acces controlat. Sucursala are nevoie și de alegerea căii WAN. | SSE oferă funcții de securitate. SASE le combină cu rețeaua WAN. | Politica se aplică și sucursala înregistrează calea WAN. |
| PC-A și SRV1 au nevoie de ambele familii în timpul migrării. | Stiva duală rulează IPv4 și IPv6 în paralel. | Serviciul funcționează în teste separate. |
| IPv6 trebuie să traverseze un segment doar IPv4. | Un tunel IPv6 prin IPv4 leagă routerele compatibile. | Captura arată antetul IPv4 exterior și pachetul IPv6 interior. |
| Un client doar IPv6 caută după nume un serviciu doar IPv4. | DNS64 generează adresa sintetică. NAT64 traduce fluxul. | Verifică răspunsul DNS, fluxul tradus și răspunsul serviciului. |

Pentru cazul extins al sucursalei, vezi [decizii pentru rețele în cloud (în engleză)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/#choose-a-policy-for-a-new-branch-objective-18).

### Referințe de examen

- [Obiectivele examenului CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Obiectivele N10-009 în vigoare, versiunea 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
