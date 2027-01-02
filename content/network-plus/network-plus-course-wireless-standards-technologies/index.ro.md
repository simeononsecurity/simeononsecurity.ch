---
title: "CompTIA Network+ N10-009: standarde Wi-Fi și planificarea canalelor"
date: 2023-07-11
lastmod: 2027-01-02
toc: true
draft: false
description: "Compară standardele Wi-Fi, ratele PHY și debitul măsurat. Planifică frecvențele și evaluează trecerea între punctele de acces cu măsurători pentru N10-009."
genre: ["CompTIA Network+", "N10-009", "Rețele de calculatoare", "Curs de certificare"]
tags: ["CompTIA Network+", "N10-009", "Standarde Wi-Fi", "Laborator de rețele", "Depanare de rețea", "Pregătire pentru examen"]
cover: "/img/cover/A_cartoon_illustration_showcasing_different_wi.webp"
coverAlt: "O ilustrație de desen animat care prezintă diferite dispozitive și semnale de rețea fără fir."
coverCaption: "Eliberați puterea rețelelor fără fir"
archive-genres: ["Examen de certificare", "Rețea", "Rețele fără fir", "Standardele wireless", "Tehnologii fără fir"]
archive-tags: ["802.11a", "802.11ac", "802.11ax", "802.11b", "802.11g", "802.11n", "Cele mai bune practici de rețea wireless", "Certificare pentru rețele wireless", "Configurarea rețelei fără fir", "Configurații SSID", "Depanarea rețelei wireless", "Examen de rețea fără fir", "Formare în domeniul rețelelor fără fir", "Frecvențe", "Gama", "Lipirea canalelor", "Network+ Examen de certificare", "Performanța rețelei wireless", "Protocoale de rețea fără fir", "Standardele wireless", "Tehnologia rețelelor fără fir", "Tehnologii fără fir", "Tipuri de antene", "Wi-Fi 4", "Wi-Fi 5", "Wi-Fi 6"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Înapoi la cursul Network+](/network-plus-start)

Rețelele fără fir joacă un rol crucial în lumea noastră interconectată, permițând comunicarea și accesul la internet fără întreruperi. Ca parte a **Examenului de certificare CompTIA Network+**, este esențial să înțelegeți diverse standarde și tehnologii wireless. În acest articol, vom explora **standardele 802.11**, frecvențele, raza de acțiune, legarea canalelor, tipurile de antene, standardele de criptare și configurațiile SSID utilizate în mod obișnuit în rețelele wireless.

______

## Explorarea diferitelor standarde 802.11

Standardele 802.11, cunoscute sub numele de Wi-Fi, definesc specificațiile pentru rețelele locale fără fir (WLAN).
Să analizăm câteva dintre cele mai răspândite standarde 802.11:

| Standard | An | Bandă de frecvență | Rata maximă la nivel fizic (PHY) |
| --- | --- | --- | --- |
| 802.11a | 1999 | 5 GHz | 54 Mbit/s |
| 802.11b | 1999 | 2,4 GHz | 11 Mbit/s |
| 802.11g | 2003 | 2,4 GHz | 54 Mbit/s |
| 802.11n | 2009 | 2,4 GHz / 5 GHz | Până la 600 Mbit/s |
| 802.11ac | 2013 | 5 GHz | Până la 6,93 Gbit/s |
| 802.11ax (Wi-Fi 6) | 2019 (certificare) | 2,4 GHz / 5 GHz | Până la 9,6 Gbit/s |
| 802.11ax (Wi-Fi 6E) | 2021 (certificare) | 6 GHz (extensie) | Până la 9,6 Gbit/s |

IEEE a publicat [802.11ac în 2013](https://ieeexplore.ieee.org/document/7797535/) și [802.11ax în 2021](https://standards.ieee.org/ieee/802.11ax/7180/). Ultimii doi ani din tabel marchează lansarea certificărilor [Wi-Fi 6](https://www.wi-fi.org/news-events/newsroom/wi-fi-certified-6-delivers-new-wi-fi-era) și [Wi-Fi 6E](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-delivers-wi-fi-6e-certification-program). Wi-Fi 6E extinde 802.11ax în banda de 6 GHz. Înainte de activare, verifică reglementările locale și compatibilitatea echipamentelor. Tabelul indică limitele stratului fizic. Pe un canal de 80 MHz, un client 802.11ac cu un singur flux spațial atinge aproximativ 433 Mbit/s PHY în condiții ideale, chiar dacă punctul de acces acceptă opt fluxuri. Maximumul teoretic de 6,93 Gbit/s necesită opt fluxuri și 160 MHz. Compară rata negociată cu debitul măsurat la nivel de aplicație și notează lățimea canalului, fluxurile, interferențele și încărcarea. [Tabelul ratelor 802.11ac](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Research_IEEE802.11ac_The_Next_Evolution_of_Wi_Fi.v2.20120511.pdf)

______

## Frecvențe, rază de acțiune și legături de canal în rețelele fără fir

Rețelele fără fir utilizează diferite frecvențe, fiecare având caracteristici unice. Să explorăm frecvențele comune și impactul lor asupra razei de acțiune și a legăturii de canal.

### Frecvențe și rază de acțiune

- **2.4GHz**: Această frecvență este utilizată pe scară largă și oferă o acoperire mai bună pe distanțe mai mari. Cu toate acestea, este mai susceptibilă la interferențe de la alte dispozitive, cum ar fi microundele și telefoanele fără fir.

- **5GHz**: Frecvența de 5GHz oferă viteze de transfer de date mai mari și interferențe reduse în comparație cu cea de 2,4GHz. Cu toate acestea, are o rază de acțiune mai scurtă din cauza atenuării mai mari a semnalelor la această frecvență.

- **6 GHz**. Wi-Fi 6E folosește spectru și canale suplimentare acolo unde regulile locale permit. Dispozitivele trebuie să accepte 6 GHz. La aceeași putere și în aceleași condiții, semnalul de 6 GHz ajunge de regulă mai puțin departe prin pereți decât cel de 2,4 GHz. Planifică amplasarea punctelor de acces pe baza măsurătorilor la fața locului.

### Canale

Rețelele wireless sunt împărțite în canale, iar canalele disponibile pot varia în funcție de domeniul de reglementare.

**Impactul reglementării**: Diferite țări au reglementări specifice în ceea ce privește utilizarea frecvențelor wireless. De exemplu, în Statele Unite, Comisia Federală de Comunicații (FCC) reglementează comunicațiile fără fir în conformitate cu partea 15 din normele și reglementările sale.

**Channel Bonding**: Channel bonding permite agregarea mai multor canale pentru a crește lățimea de bandă totală disponibilă pentru transmiterea de date. Îmbunătățește performanța rețelei prin permiterea unor viteze de transfer de date mai mari.

______

## Prezentare generală a tipurilor de antene, a standardelor de criptare și a configurațiilor SSID

Rețelele fără fir se bazează pe diverse componente, inclusiv antene, standarde de criptare și configurații SSID. Să explorăm în detaliu fiecare dintre aceste componente.

### Tipuri de antene

Rețelele fără fir utilizează diferite tipuri de antene pentru a transmite și recepționa semnale. Cele două tipuri comune sunt:

- **Omni**: Antenele omnidirecționale radiază semnale în toate direcțiile, ceea ce le face potrivite pentru asigurarea unei acoperiri pe o suprafață mare.

- **Direcționale**: Antenele direcționale focalizează semnalele într-o anumită direcție, permițând conexiuni cu rază de acțiune mai mare într-o anumită direcție.

### Standarde de criptare pentru rețele fără fir {#encryption-standards}

Asigurarea securității rețelelor fără fir este crucială. Standardele de criptare joacă un rol vital în protejarea traficului de rețea împotriva accesului neautorizat. Unele standarde de criptare utilizate în mod obișnuit includ:

Alege împreună autentificarea și criptarea. Preferă WPA3 într-o rețea nouă dacă dispozitivele client îl acceptă. Pentru clienții fără WPA3 folosește WPA2 cu CCMP bazat pe AES. Variantele cu WPA și TKIP de mai jos aparțin rețelelor vechi.

| Mod | Autentificare obișnuită | Utilizare |
|---|---|---|
| WPA2-Personal | Parolă comună (PSK) | Rețea mică cu dispozitive client compatibile |
| WPA3-Personal | SAE | Rețea personală nouă cu clienți WPA3 |
| WPA2-Enterprise | 802.1X/EAP cu un server de autentificare | Utilizatori administrați cu date individuale de autentificare |
| WPA3-Enterprise | 802.1X/EAP cu protecțiile WPA3 | Utilizatori administrați cu dispozitive și infrastructură compatibile |

WiFi Protected Access (WPA)/WPA2 Personal: Primele rețele WPA-Personal foloseau de obicei TKIP cu o frază de acces partajată. Pentru WPA2-Personal folosește CCMP cu AES.

WPA/WPA2 Enterprise: Primele rețele WPA-Enterprise foloseau și ele TKIP, împreună cu 802.1X și un server de autentificare. Pentru WPA2-Enterprise folosește CCMP cu AES.

Păstrează autentificarea și criptarea recomandate chiar dacă ascunzi SSID-ul sau filtrezi adresele MAC.

[Obiectivele arhivate pentru N10-009, versiunea 4.0 (PDF)](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Obiective actuale N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Configurații SSID

Service Set Identifier (SSID) este un identificator unic care distinge o rețea fără fir de alta. Există diferite configurații SSID pentru a răspunde cerințelor specifice ale rețelei:

- **Basic Service Set (BSS)**: Un BSS reprezintă un singur punct de acces (AP) și dispozitivele client asociate.

- **Extended Service Set (ESS)**: Un ESS este format din mai multe puncte de acces (AP) interconectate pentru a forma o singură rețea logică.

- **Set de servicii de bază independent (Ad-hoc)**: Rețelele ad-hoc permit dispozitivelor să stabilească conexiuni directe fără a avea nevoie de un AP.

- **Roaming**: Roaming-ul permite dispozitivelor să treacă fără probleme de la un AP la altul în cadrul aceluiași ESS fără a pierde conectivitatea.

______

În concluzie, înțelegerea standardelor și tehnologiilor wireless este vitală pentru profesioniștii din domeniul rețelelor care doresc să exceleze la examenul de certificare **CompTIA Network+**. Prin explorarea diferitelor standarde 802.11, frecvențe, rază de acțiune, legarea canalelor, tipuri de antene, standarde de criptare și configurații SSID, indivizii își pot construi o bază solidă în ceea ce privește principiile rețelelor wireless.

Nu uitați să vă țineți la curent cu cele mai recente progrese și reglementări guvernamentale legate de tehnologiile wireless, deoarece acestea evoluează rapid. Stăpânind aceste concepte, veți fi bine echipat pentru a proiecta, implementa și depana eficient rețelele wireless.

Ce canal alegi? Nivelurile măsurate ale semnalului și zgomotului descriu condițiile de recepție. Folosește analiza spectrului și inventarul AP-urilor pentru a verifica gradul de ocupare a canalelor și alocările AP-urilor vecine. Într-un alt exemplu fictiv, 4 AP-uri apropiate au la dispoziție 4 canale adiacente permise, fiecare de 20 MHz, într-un singur bloc de 80 MHz. Dacă aloci întregul bloc fiecărui AP, toate vor reutiliza aceleași canale. Alocă mai întâi fiecărui AP câte un canal diferit de 20 MHz. Înainte de a aproba planul, compară debitul efectiv, numărul de retransmisii și timpul de ocupare a canalului în ora de vârf. [Ghidul Cisco Meraki pentru rețele Wi-Fi cu densitate mare de clienți](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

## Referințe

- [Comisia Federală pentru Comunicații din SUA (FCC)](https://www.fcc.gov/)
- [Certificările Wi-Fi Alliance](https://www.wi-fi.org/)

## Identifică rețeaua fără fir și punctul de acces (obiectivul 2.3) {#identifică-rețeaua-wireless-și-punctul-de-acces-obiectivul-23}

SSID este numele rețelei văzut de clienți. Un set extins de servicii permite mai multor puncte de acces să folosească același SSID, cu un BSSID diferit pe fiecare interfață radio. Rețele vecine independente pot reutiliza numele. Identifică punctul de acces folosind BSSID, canalul și inventarul controlerului. Același SSID nu dovedește o administrare comună.

### Planifică un al doilea radio și verifică transferul (obiectivele 2.3 și 5.4)

Proiectează pe hârtie un al doilea AP pentru personal. Păstrează separat AP-ul IoT din laboratorul comun. În modul **infrastructură**, clienții se asociază cu un AP. O rețea **ad hoc** conectează direct dispozitivele. O rețea **în plasă** folosește legături între noduri pentru transportul spre rețeaua centrală. O punte **punct la punct** unește două locații fixe, deseori cu antene direcționale.

Un **AP autonom** păstrează configurația proprie. Un **AP simplificat** primește politicile centrale de la controler. Configurează pe ambele AP-uri pentru personal același identificator al setului extins de servicii (ESSID) și setări de securitate compatibile. Notează câte un BSSID distinct pentru fiecare radio.

- **Plan de canale.** În SUA, pentru 20 MHz în banda de 2,4 GHz, verifică utilizarea locală și alege dintre canalele fără suprapunere 1, 6 și 11. Într-un studiu fictiv, 1 este aglomerat, 6 moderat folosit și 11 liber. Începe cu un AP pe 11 la 20 MHz și repetă măsurarea. Canalele mai late ocupă mai mult spectru. Intensitatea semnalului nu indică singură un canal liber.
- **Reglementări.** IEEE 802.11h include selecția dinamică a frecvenței (DFS) și controlul puterii de emisie. Pe canalele de 5 GHz vizate, detectarea radarului impune schimbarea canalului. Compară evenimentele de canal cu orele deconectărilor.
- **Orientarea către altă bandă.** AP-ul încurajează clienții compatibili să folosească altă bandă, precum 5 GHz. Clientul decide asocierea. Verifică suportul pentru 6 GHz la ambele capete înainte să contezi pe capacitatea suplimentară.

**Transfer între AP-uri.** Un laptop trece în alt birou. Semnalul rămâne puternic, BSSID se schimbă și autentificarea eșuează. Verifică întâi profilul de securitate și jurnalele de autentificare ale celui de-al doilea AP. Dacă autentificarea reușește dar clientul pierde poarta, compară atribuirile VLAN. Pentru raportul semnal-zgomot (SNR) în dB, scade zgomotul în dBm din puterea recepționată în dBm. În depozit rezultă `−74 − (−89) = 15 dB`.

## Pașii următori

Continuă cu [Tehnologii celulare și comunicații fără fir (în engleză)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) sau revino la [cursul Network+](/network-plus-start/).

## Laborator progresiv, etapa 09: standarde Wi-Fi

Extinde [topologia comună a cursului](/network-plus-start/#laborator-progresiv-n10-009) într-o copie izolată a simulatorului. Salvează starea inițială sub numele `09-before`.

**Obiectiv și sarcini.** Plasează AP1 și un al doilea AP propus pe planul încăperilor. Notează SSID, BSSID, banda, canalul, lățimea, securitatea, antena și tipul de client. Analizează șase seturi de valori pentru RSSI, zgomot și SNR. Explică 802.11h, direcționarea către altă bandă, trecerea între punctele de acces și diferența dintre AP-uri autonome și cele gestionate central. Deosebește rata PHY de debitul măsurat.

### Dovezi așteptate

Salvează rezultatele comenzilor, datele pachetelor, contoarele, diagramele sau înregistrările care demonstrează fiecare rezultat. Compară observațiile cu topologia și planul de adresare. Explică diferențele înainte să schimbi setările.

### Introdu o defecțiune și restabilește serviciul

Pune ambele puncte de acces pe același canal lat. Notează riscul de concurență pentru timpul de emisie, revizuiește planul și salvează amplasarea corectată.

### Documentul de predat și criteriul de promovare

Predă **`09-wireless-channel-plan.md`** cu scopul, nodurile afectate, riscul, procedura de revenire și dovezile privind starea inițială, defecțiunea, restabilirea serviciului și eliminarea modificărilor de test.

**Promovat:** Planul asociază lățimea canalului, suprapunerea, semnalul, zgomotul, antena, trecerea între punctele de acces și securitatea cu valorile măsurate.

[Etapa anterioară](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) | [Etapa următoare](/network-plus/network-plus-course-wireless-security-iot-access/)

### Procedură repetabilă și exemplu completat

Packet Tracer oferă dovezi despre asociere. Pentru măsurători radio calibrate, efectuează o analiză separată la fața locului. Pentru analiza radio folosește valorile furnizate pe plan: `Lobby -55/-92/37 dB, Office -62/-91/29 dB, Conference -67/-90/23 dB, Storage -74/-89/15 dB, Hall -59/-92/33 dB, Exterior -78/-88/10 dB`. Fiecare grup indică RSSI, zgomot și SNR. Alege canalele și lățimile pe baza informațiilor relevante. Marchează eșantioanele ca date furnizate.

**Ce canal alegi?** Cele șase eșantioane descriu recepția. Folosește o măsurare a spectrului și inventarul AP-urilor pentru a afla ocuparea și canalele vecine. În alt plan fictiv, patru puncte de acces apropiate au patru canale adiacente permise de 20 MHz într-un bloc de 80 MHz. Alocarea întregului bloc fiecărui AP forțează refolosirea aceluiași canal. Începe cu un canal de 20 MHz pentru fiecare AP. Compară debitul, retransmisiile și timpul de ocupare a mediului în orele de vârf. [Ghidul Cisco Meraki despre Wi-Fi de mare densitate](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

### Surse principale

- [Obiectivele examenului CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Standardul IEEE 802.11](https://standards.ieee.org/ieee/802.11/10548/)
