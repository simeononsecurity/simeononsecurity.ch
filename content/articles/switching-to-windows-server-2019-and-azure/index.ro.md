---
title: "Actualizați la Windows Server 2019 sau treceți la Azure: Care este opțiunea potrivită pentru afacerea dumneavoastră?"
date: 2023-02-08
lastmod: 2026-12-31
toc: true
draft: false
description: "Acest articol analizează beneficiile actualizării la Server 2019 sau ale trecerii la Azure, inclusiv îmbunătățirea securității, performanței, integrării și asistenței, pentru a ajuta organizațiile să ia cea mai bună decizie pentru infrastructura lor IT."
tags: ["Actualizarea la Server 2019", "Treceți la Azure", "Infrastructura IT", "Tehnologie de afaceri", "Îmbunătățiri de securitate", "Îmbunătățiri de performanță", "Integrare cu Azure", "Sprijin pe termen lung", "Scalabilitate", "Raportul cost-eficacitate", "Fiabilitate crescută", "Analiză avansată", "Abordare hibridă", "Infrastructură IT flexibilă și rezistentă"]
cover: "/img/cover/An_image_of_a_server_room_with_racks_of_servers_on_one_side.webp"
coverAlt: "O imagine a unei camere de servere cu rafturi de servere pe o parte și un nor pe cealaltă parte, cu o persoană care stă în mijloc și le privește pe amândouă."
coverCaption: ""
---

## Introducere:

În mediul de afaceri actual, în ritm alert, **organizațiile caută mereu modalități de a-și îmbunătăți infrastructura IT și de a ține pasul cu cele mai recente progrese tehnologice**. Ca urmare, multe organizații se confruntă cu decizia de a **actualiza serverul lor actual sau de a trece la o soluție bazată pe cloud**. Acest articol va explora motivele pentru care organizațiile ar trebui să ia în considerare actualizarea serverului lor la **Server 2019** sau trecerea la **Azure**.

### Criterii de decizie

| Opțiune | Potrivită pentru | Principala limitare |
| --- | --- | --- |
| **Server 2019** | Sarcini de lucru care necesită control local, hardware existent sau latență locală redusă | Tu gestionezi actualizările, capacitatea și recuperarea în caz de dezastru. |
| **Azure** | Sarcini de lucru care necesită capacitate elastică sau servicii de platformă gestionate | Trebuie analizate costurile continue pentru utilizare, rețea și transferul datelor. |
| **Hibrid** | Sarcini de lucru împărțite între dependențe locale și servicii cloud | Identitatea, căile de rețea, monitorizarea și planurile de recuperare devin responsabilități comune. |

Înainte de a alege, documentează dependențele sarcinilor de lucru, obiectivele de recuperare, locația datelor și o estimare a costurilor pe trei ani.

Pentru o instalare nouă, compară cu [Windows Server 2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025), care are asistență extinsă până la 15 noiembrie 2034. Păstrează versiunea 2019 între opțiuni dacă furnizorul aplicației o certifică doar pe aceasta. Notează versiunea acceptată și verifică [traseul de upgrade](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) pentru versiunea și rolurile actuale înainte să alegi între upgrade pe loc și migrare.

### De ce să faceți upgrade la Server 2019?

1. **Securitate sporită**: Server 2019 include mai multe îmbunătățiri de securitate care îl fac mai sigur decât predecesorul său, Server 2012. De exemplu, include **Windows Defender Advanced Threat Protection (ATP)**, care este o soluție de securitate cuprinzătoare care ajută la protecția împotriva amenințărilor cibernetice sofisticate.

2. **Performanță îmbunătățită**: Server 2019 include multe îmbunătățiri de performanță față de Server 2012. De exemplu, include suport pentru tehnologii de stocare mai rapide, cum ar fi **NVMe** și suport îmbunătățit pentru sarcini de lucru de calcul de înaltă performanță.

3. **O mai bună integrare cu Azure**: Server 2019 este conceput pentru a funcționa fără probleme cu Azure, facilitând mutarea în cloud a volumelor de lucru de la fața locului de către organizații. Această integrare permite organizațiilor să profite de **scalabilitatea și rentabilitatea Azure**, păstrând în același timp controlul asupra infrastructurii lor locale.

4. **Suport pe termen lung**: Asistența standard pentru [Windows Server 2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) s-a încheiat la 10 ianuarie 2024. Asistența extinsă oferă actualizări de securitate până la 10 ianuarie 2029. Asistența extinsă pentru Windows Server 2012 și 2012 R2 s-a încheiat la 10 octombrie 2023. [Calendarul actualizărilor de securitate extinse](https://learn.microsoft.com/en-us/windows-server/get-started/extended-security-updates-overview) stabilește 13 octombrie 2026 ca dată de final a programului de trei ani.

### De ce să treci la Azure?

1. **Scalabilitate**: Azure este o platformă cloud extrem de scalabilă care permite organizațiilor să își extindă rapid și ușor infrastructura IT pe măsură ce nevoile lor se schimbă. Acest lucru înseamnă că organizațiile pot răspunde rapid la nevoile de afaceri în schimbare, fără a fi nevoite să își facă griji cu privire la limitările infrastructurii lor locale.

2. **Eficiența costurilor**: În Azure, Microsoft întreține echipamentul. Compară cu opțiunea locală costurile pe trei ani pentru calcul, licențe, stocare, copii de siguranță, rețea, transfer de date și administrare.

3. **Fiabilitate crescută**: Azure oferă servicii de disponibilitate ridicată și recuperare în caz de dezastru. Alege redundanța potrivită, testează restaurarea și notează durata. Conform [modelului de responsabilitate partajată](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility), echipa ta răspunde în continuare de corecțiile sistemului de operare invitat din mașinile virtuale Azure.

4. **Analize avansate**: Azure include **instrumente de analiză avansată**, cum ar fi Azure Machine Learning și Azure Stream Analytics, care permit organizațiilor să obțină rapid și ușor informații despre datele lor. Acest lucru poate ajuta organizațiile să ia decizii de afaceri mai bine informate și să își îmbunătățească competitivitatea generală.

### De ce să nu le faceți pe amândouă?

Merită menționat faptul că organizațiile nu trebuie să aleagă între a face upgrade la Server 2019 sau a trece la Azure. De fapt, multe organizații aleg să le facă pe amândouă, deoarece se pot completa reciproc și pot oferi ce e mai bun din ambele lumi. De exemplu, o organizație poate rula aplicații de afaceri critice pe Server 2019 la fața locului pentru un control și o securitate îmbunătățite, profitând în același timp de scalabilitatea și rentabilitatea Azure pentru sarcinile de lucru necritice. Această **abordare hibridă permite organizațiilor să maximizeze beneficiile ambelor soluții și să creeze o infrastructură IT flexibilă și rezilientă** care se poate adapta la nevoile de afaceri în schimbare.

_________

## Concluzie:

În concluzie, organizațiile ar trebui să ia în considerare actualizarea la Server 2019 sau trecerea la Azure, deoarece ambele soluții oferă securitate, performanță, integrare și asistență îmbunătățite. Profitând de scalabilitatea și rentabilitatea Azure sau de securitatea și performanța îmbunătățite ale Server 2019, organizațiile își pot îmbunătăți infrastructura IT și pot rămâne în fața concurenței. În plus, prin adoptarea unei abordări hibride, organizațiile pot profita de avantajele ambelor soluții și pot crea o infrastructură IT flexibilă și rezistentă, care se poate adapta
