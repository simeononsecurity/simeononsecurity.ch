---
title: "CompTIA Network+ N10-009: securitatea rețelelor fără fir și accesul dispozitivelor IoT"
date: 2023-07-24
lastmod: 2027-01-01
toc: true
draft: false
description: "Exersează WPA2, WPA3, PSK, 802.1X și segmentarea IoT pentru Network+ N10-009. Documentează o defecțiune în laborator și verifică restabilirea serviciului."
genre: ["CompTIA Network Plus Examen de certificare", "Securitate fără fir", "Acces IoT", "Filtrarea MAC", "Amplasarea antenei", "Niveluri de putere", "Izolație pentru clienți", "Izolarea rețelei de oaspeți", "Chei preîmpărțite", "EAP", "Geofencing", "Portal captiv", "Securitatea IoT", "Rețele fără fir", "Securitatea cibernetică", "Certificare IT", "Fundamentele rețelelor", "Tehnologia informației", "Învățare online", "Dezvoltare profesională"]
tags: ["CompTIA Network Plus", "Rețea Plus Curs", "Securitate fără fir", "Acces IoT", "Filtrarea MAC", "Amplasarea antenei", "Niveluri de putere", "Izolație pentru clienți", "Izolarea rețelei de oaspeți", "Chei preîmpărțite", "EAP", "Geofencing", "Portal captiv", "Securitatea IoT", "Rețele fără fir", "Securitatea cibernetică", "Certificare IT", "Fundamentele rețelelor", "Învățare online", "Dezvoltare profesională", "Securitatea rețelelor fără fir", "Tehnologie fără fir", "Cele mai bune practici de securitate a rețelei", "Securitatea dispozitivelor IoT", "Orientări FCC", "Măsuri de securitate a rețelei", "Optimizarea rețelelor fără fir", "Performanța rețelei wireless", "Segmentarea rețelei IoT", "Autentificarea rețelei fără fir"]
cover: "/img/cover/A_cartoon_illustration_of_a_lock_securing_a_wi.webp"
coverAlt: "O ilustrație de desen animat a unei încuietoare care securizează o conexiune de rețea fără fir."
coverCaption: "Eliberați puterea rețelelor wireless securizate și a accesului IoT"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Înapoi la cursul Network+](/network-plus-start)

Rețelele fără fir au devenit o parte integrantă a vieții noastre, oferind o conectivitate convenabilă și permițând Internetul obiectelor (IoT). Cu toate acestea, odată cu prevalența tot mai mare a tehnologiei fără fir, asigurarea **securității fără fir** a devenit extrem de importantă. În acest articol, vom explora considerațiile cheie pentru securizarea rețelelor wireless și gestionarea accesului IoT.

## Implementarea filtrării MAC și amplasarea corectă a antenei

**Filtrarea MAC** permite sau refuză conexiunile pe baza unei liste de adrese. Lista ajută la inventariere și la aplicarea unor reguli de acces de bază. O adresă MAC vizibilă poate fi imitată. Pentru o rețea personală, folosește **WPA3 sau WPA2** cu o parolă complexă. Pentru utilizatorii administrați, folosește **autentificarea de tip Enterprise**. Amplasează antenele în funcție de acoperire și verifică separat autentificarea. Consultă [recomandările de securitate ale Wi-Fi Alliance](https://www.wi-fi.org/beacon/the-beacon/whats-new-in-wi-fi-security).

Alege poziția antenelor în funcție de obstacole și de zona care trebuie acoperită. Măsoară semnalul la marginea zonei și verifică separat autentificarea.

## Stabilirea unor niveluri de putere adecvate pentru rețelele fără fir

Stabilirea unor niveluri de putere adecvate pentru rețelele fără fir este esențială pentru menținerea securității. Dacă nivelul de putere este setat prea ridicat, semnalul se poate extinde dincolo de zona de acoperire dorită, crescând riscul de acces neautorizat. În schimb, dacă se setează un nivel de putere prea scăzut, se poate obține o performanță slabă a rețelei și o acoperire limitată.

Este important să efectuați un **sondaj al site-ului** și să analizați cerințele de acoperire înainte de a configura nivelurile de putere. Prin efectuarea unui studiu amănunțit, puteți determina setările optime de putere pentru rețeaua dvs. wireless, echilibrând eficient acoperirea și securitatea.

## Configurarea izolării clienților fără fir și a izolării rețelei invitate

**Izolarea clienților** limitează comunicarea directă între dispozitivele de pe același punct de acces sau segment. Aceasta reduce unele căi de atac dintre clienți. Verifică domeniul izolării și testează ce gateway-uri comune sau alte segmente rămân accesibile.

Un alt aspect important este izolarea rețelei de oaspeți. Rețelele pentru oaspeți oferă acces la internet vizitatorilor, izolându-i în același timp de rețeaua principală. Acest lucru previne accesul neautorizat la resurse sensibile și protejează integritatea rețelei principale.

## Chei partajate în prealabil (PSK) și metode de autentificare EAP {#înțelegerea-cheilor-partajate-preshared-keys---psk-și-a-protocolului-eap-extensible-authentication-protocol}

Când vine vorba de securizarea rețelelor fără fir, înțelegerea **cheie partajate** (PSK) și **EAP** (Extensible Authentication Protocol) este esențială. PSK-urile sunt parolele partajate între punctul de acces wireless și dispozitivele client. Ele sunt utilizate pentru a stabili o conexiune sigură și pentru a preveni accesul neautorizat.

Pe de altă parte, EAP este un cadru de autentificare care oferă un mecanism de autentificare mai robust și mai scalabil. Acesta oferă diverse metode, cum ar fi EAP-TLS, EAP-TTLS și PEAP, care permit o autentificare mai puternică și protecție împotriva ascultării și accesului neautorizat.

## Reguli de acces în funcție de locație și portaluri captive {#explorarea-geofencing-ului-și-a-portalului-captiv-pentru-o-securitate-wireless-îmbunătățită}

Geofencing și portalul captiv sunt tehnici avansate care pot îmbunătăți și mai mult securitatea wireless. Geofencing presupune definirea unor limite virtuale și restricționarea accesului la rețea pe baza locației geografice a dispozitivelor. Acest lucru este deosebit de util în scenariile în care rețeaua ar trebui să fie accesibilă doar într-o anumită zonă fizică.

Un portal captiv afișează o pagină de autentificare, plată sau acceptare a condițiilor înainte de a acorda acces mai larg. Simpla acceptare a condițiilor lasă identitatea utilizatorului neverificată. Combină portalul cu autentificare Wi-Fi adecvată, segmentarea rețelei și limite de acces pentru vizitatori.

## Considerații pentru accesul IoT și securizarea dispozitivelor IoT

Proliferarea rapidă a dispozitivelor IoT introduce noi provocări în ceea ce privește securitatea. Dispozitivele IoT au adesea resurse de calcul limitate și pot fi lipsite de caracteristici de securitate încorporate. Prin urmare, securizarea dispozitivelor IoT și gestionarea accesului IoT este crucială pentru a preveni accesul neautorizat și potențiala exploatare.

Unele considerații cheie pentru securizarea dispozitivelor IoT includ:

1. **Credențiale unice**: Asigurați-vă că fiecare dispozitiv IoT are un nume de utilizator și o parolă unice pentru a preveni accesul neautorizat.
2. **Actualizări firmware**: Actualizați în mod regulat firmware-ul dispozitivelor IoT pentru a remedia vulnerabilitățile de securitate și pentru a îmbunătăți securitatea generală.
3. **Segmentarea rețelei**: Segmentați rețeaua pentru a separa dispozitivele IoT de resursele critice pentru a limita daunele potențiale în cazul unei breșe.
4. **Reguli de firewall**: Configurați reguli de firewall pentru a controla traficul de intrare și ieșire al dispozitivelor IoT, permițând doar comunicarea necesară.

Urmând aceste considerații, puteți consolida poziția de securitate a ecosistemului dvs. IoT.

______

În concluzie, securizarea rețelelor wireless și gestionarea accesului IoT sunt esențiale pentru menținerea unui mediu digital robust și protejat. Prin implementarea **filtrării MAC**, stabilirea unor niveluri de putere adecvate, configurarea izolării rețelei de client și de invitat, înțelegerea PSK-urilor și EAP, explorarea geofencing-ului și a portalului captiv și luarea în considerare a măsurilor de securitate specifice IoT, organizațiile și persoanele fizice pot reduce riscurile asociate tehnologiei wireless și dispozitivelor IoT. Având în vedere amenințările în continuă evoluție, este important să rămâneți la curent cu cele mai recente practici de securitate și să respectați reglementările guvernamentale relevante **reglementări guvernamentale**, cum ar fi orientările **Federal Communications Commission (FCC)**.

Nu uitați că securizarea rețelelor wireless și a dispozitivelor IoT este un proces continuu care necesită evaluări, actualizări și măsuri proactive regulate. Prin prioritizarea securității și respectarea celor mai bune practici, puteți asigura un mediu wireless mai sigur și mai fiabil.

## Referințe

- [NIST SP 800-48 Rev. 1 (retrasă, referință istorică)](https://csrc.nist.gov/publications/detail/sp/800-48/rev-1/final)
- [Examenul de certificare CompTIA Network+](https://www.comptia.org/certifications/network)

## Obiective de examen privind amenințările și accesul în rețelele fără fir {#obiective-de-examen-privind-amenințările-wireless-și-accesul}

O copie malițioasă imită o rețea wireless de încredere pentru a atrage clienți. Un punct de acces (AP) neautorizat se conectează la mediul administrat sau funcționează în apropiere fără aprobare. Rețeaua pentru oaspeți separă vizitatorii de resursele personalului. Un portal captiv ghidează accesul fără a înlocui criptarea sau controlul identității. Definește înscrierea, accesul și retragerea dispozitivelor personale (BYOD). Limitează dispozitivele IoT la rutele și serviciile necesare.

Recunoaște atacurile după efecte. Inundarea cu adrese MAC supraîncarcă tabela comutatorului și modifică redirecționarea. Otrăvirea sau falsificarea ARP asociază greșit nivelurile 3 și 2. Otrăvirea sau falsificarea DNS modifică rezolvarea numelor. Ingineria socială convinge utilizatorul să dezvăluie date de acces sau să aprobe o conexiune. Înainte de atribuirea cauzei, compară datele comutatorului, DHCP, ARP, DNS, autentificării și controlerului wireless. Segmentarea, accesul autentificat, administrarea protejată și alertele reduc expunerea. Stabilește un test și un responsabil pentru fiecare.

### Clasifică incidentele după impact (obiectivul 4.2)

Alege o reacție pentru fiecare raport fictiv. Tratează cauza ca ipoteză până la confirmarea prin dovezi.

| Raport | Impact și prima verificare defensivă |
|---|---|
| Serviciul nu mai răspunde în timpul unui val de cereri. | **Refuzul serviciului (DoS)** afectează disponibilitatea. Atacul distribuit (DDoS) implică mai multe surse. Compară traficul din amonte, încărcarea serverului și cererea estimată înainte de a declara un atac. |
| Mai mulți utilizatori primesc o avertizare neașteptată despre certificat după conectarea la Wi-Fi. | Un **atac prin intermediar** amenință confidențialitatea sau integritatea prin observarea ori schimbarea traficului. Oprește sesiunile afectate. Verifică certificatul așteptat, inventarul AP gestionate și modificările aprobate ale serverului proxy. |
| Un rezolvator întoarce o adresă neașteptată mai multor clienți. | **Falsificarea DNS** furnizează un răspuns fals. **Otrăvirea memoriei cache** păstrează date greșite pentru cererile ulterioare. Compară înregistrările de încredere cu autoritate, valorile TTL și jurnalele rezolvatorului. |
| O alertă pe dispozitiv urmează unui mesaj înșelător de autentificare. | **Phishingul** presează persoana să dezvăluie informații sau să aprobe o acțiune. **Programele malițioase** produc daune. Păstrează mesajul și dovezile de pe dispozitiv, respectă politica de limitare și verifică simptomele pe alte dispozitive. |
| Un vizitator urmează un angajat printr-o ușă controlată fără a prezenta legitimația. | **Intrarea pe urmele altei persoane** evită controlul individual. Anunță securitatea fizică și păstrează registrele de acces. |

### Deosebește două defecțiuni de atribuire a adreselor (obiectivul 4.2)

Un **server DHCP neautorizat** acordă adrese fără permisiune. Clientul ar putea primi o adresă funcțională cu o poartă sau un rezolvator neașteptat. Compară sursa și opțiunile concesiunii cu inventarul DHCP aprobat. Păstrează dovezile și raportează diferența. Când intervalul se epuizează, serverul legitim nu are adrese libere pentru clienți noi. Verifică numărul de adrese disponibile înainte de a atribui întreruperea unui serviciu neautorizat.

### Identifică o presupunere greșită despre redirecționare (obiectivul 4.2)

La **inundarea cu adrese MAC**, un comutator cu tabela plină riscă să nu mai învețe destinații noi. Conform politicii, traficul unicast necunoscut ajunge atunci la porturi suplimentare din VLAN. **Otrăvirea ARP** lasă pe gazdă o asociere incorectă cu un vecin. Compară evenimentele de învățare ale comutatorului cu intrarea porții de pe gazdă. O asociere neașteptată riscă livrarea greșită sau pierderea conexiunii. Verifică înregistrările comutărilor autorizate înainte de escaladare.

## Pașii următori

Continuă cu [Metode de detectare și prevenire (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) sau revino la [cursul Network+](/network-plus-start/).

## Laborator progresiv, etapa 10: securitatea rețelelor fără fir

Extinde [topologia comună a cursului](/network-plus-start/#laborator-progresiv-n10-009) într-o copie izolată a simulatorului. Salvează starea inițială sub numele `10-before`.

Configurează și verifică. Creează o diagramă, o configurație, o captură, un jurnal, un tichet sau un raport de test despre WPA2, WPA3, PSK, 802.1X, certificate EAP, cadre protejate, segmentarea pentru vizitatori și IoT, izolare și rotația cheilor. Asociază fiecare decizie cu R1, R2, SW1, SW2, AP1, SRV1 sau un dispozitiv final. Notează rezultatele așteptate și pe cele observate.

### Introdu o defecțiune și restabilește serviciul

Mută IOT1 în VLAN-ul personalului sau folosește o cheie de test slabă. Restabilește segmentarea și elimină datele de autentificare folosite la test.

### Documentul de predat și criteriul de promovare

Predă `10-network-plus-course-wireless-security-iot-access.md`. Include scopul, nodurile afectate, riscul, procedura de revenire și dovezile privind starea inițială, defecțiunea, restabilirea serviciului și eliminarea modificărilor de test.

Promovat. Raportul acoperă toate temele, susține diagnosticul prin dovezi, arată restabilirea serviciului și confirmă eliminarea modificărilor de test.

[Etapa anterioară](/network-plus/network-plus-course-wireless-standards-technologies/) | [Etapa următoare (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/)

### Procedură repetabilă și exemplu completat

Folosește AP1 și AP2 pentru segmentarea cu WPA2-PSK. Verifică legăturile de la LAP1 la SRV1 și de la IOT1 la serviciul DNS necesar. Blochează celelalte destinații pentru dispozitivele IoT printr-o listă ACL pe R1. Înregistrează un flux permis și unul blocat. Punctele de acces integrate în Packet Tracer nu reproduc complet lanțul de certificate pentru EAP în rețelele de întreprindere. Folosește rezultatul așteptat furnizat: `identity device01, server certificate valid, EAP success, VLAN 10, RADIUS Access-Accept`. Menționează că provine dintr-o transcriere de exemplu.

### Sursa principală

- [Obiectivele examenului CompTIA Network+ N10-009, versiunea 4.0](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Obiective actuale N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
