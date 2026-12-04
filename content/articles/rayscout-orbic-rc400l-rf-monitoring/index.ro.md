---
title: "RayScout pe Orbic RC400L: monitorizarea Wi-Fi și celulară"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Află cum RayScout combină observațiile Wi-Fi și celulare ale Orbic RC400L cu alertele EFF Rayhunter."
genre: ["Securitate wireless", "Confidențialitate", "Diagnosticare de rețea"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "monitorizare Wi-Fi", "securitate celulară"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "Ilustrație editorială cu un hotspot compact lângă modele distincte de semnal Wi-Fi și celular."
coverCaption: ""
---
RayScout transformă Orbic RC400L într-un tablou de bord local pentru observații Wi-Fi și celulare. Proiectul independent în Go al AnubisDarkwatch rulează alături de EFF Rayhunter și preia alerte selectate de la Rayhunter. Principalul avantaj este contextul. Vezi într-un singur loc mediul wireless din apropiere și constatările Rayhunter, apoi deschizi Rayhunter pentru a examina înregistrarea celulară originală. [Proiectul RayScout](https://github.com/anubisdarkwatch/RayScout)

Pentru cercetarea exclusivă a supravegherii celulare, începe cu Rayhunter. Adaugă RayScout atunci când observațiile Wi-Fi, exporturile cu locație sau senzorii Bluetooth opționali te ajută să răspunzi la o întrebare concretă. Această prezentare descrie RayScout versiunea 1.0.1, publicată la 2 decembrie 2026. Funcțiile de mai jos provin din sursa etichetată și documentația proiectului. [RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Ce observă RayScout

| Intrare | RC400L standard | La ce să te aștepți |
| --- | --- | --- |
| Wi-Fi | Da | Observații ale punctelor de acces de 2,4 și 5 GHz, cu indicii despre producător bazate pe prefixele adreselor MAC. |
| Rețea celulară | Da | Informații despre celulă de la modem și un rezumat separat al alertelor Rayhunter. |
| Bluetooth Low Energy | Adaugă un senzor | Modulul complementar XIAO ESP32-S3 documentat trimite observații Bluetooth către hub. |
| GPS | Adaugă o sursă de locație | Un telefon sau un modul compatibil furnizează poziția pentru înregistrări geografice. |
| LoRa | Adaugă hardware compatibil | Releul opțional Wio-SX1262 transmite alerte prin radio. |

RayScout folosește instrumentele hotspotului pentru scanarea Wi-Fi și interoghează periodic modemul pentru informații despre celule. Scanarea Wi-Fi poate transmite trafic obișnuit de sondare. Releul LoRa transmite când îl folosești pentru alerte. RC400L este un hotspot LTE. Capacitatea RayScout de a interpreta câmpuri celulare mai noi nu adaugă un radio 5G la Orbic. [Documentația RayScout pentru versiune](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Manualul Orbic Speed 4G](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## De ce să păstrezi Rayhunter instalat

**Rayhunter analizează semnalizarea celulară proprie hotspotului** pentru modele asociate cu simulatoare de stații de bază. **RayScout rezumă constatările selectate din Rayhunter** și le afișează alături de propriile observații. Deschide înregistrarea originală în Rayhunter când ai nevoie de numele euristicii, momentul sau captura. O schimbare de celulă în RayScout și o alertă Rayhunter sunt dovezi diferite. Niciuna nu identifică operatorul unui emițător din apropiere. [Prezentarea Rayhunter de la EFF](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [Constatările EFF din primele implementări](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

Să presupunem că punctul tău de acces apare cu o a doua adresă radio după ce adaugi un nod mesh. RayScout îți oferă un loc pentru a compara observațiile. Verifică inventarul radio al routerului înainte să consideri neașteptată noua intrare. Dacă Rayhunter semnalează un eveniment celular în același timp, examinează-l și înregistrează-l separat. O oră comună nu justifică singură asocierea celor două evenimente.

## Citește tabloul de bord și gestionează exporturile

În rețeaua Wi-Fi privată a Orbic, deschide **`http://192.168.1.1:8090`** pentru RayScout și **`http://192.168.1.1:8080`** pentru Rayhunter. Ambele folosesc HTTP. Tratează rețeaua Wi-Fi a hotspotului ca limită de acces și nu expune interfețele în rețele partajate sau publice. Serverul RayScout oferă și setări și acțiuni de export, pe lângă observații. [Documentația tabloului RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Ghidul interfeței web Rayhunter](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScout oferă exporturi **WiGLE CSV, GeoJSON și KML**, cu încărcări opționale către terți. Începe cu un export local. Verifică coordonatele și identificatorii radio înainte de partajare. O urmă colectată lângă echipamentele proprii poate include rețele din apropiere sau poate lega observațiile de locuința ori traseul tău. [Documentația RayScout pentru versiune](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

Pentru lucru **doar local**, lasă necompletate acreditările de încărcare și blochează accesul la internet înainte să deschizi **Live Map & Radar (hartă live și radar)**. Fila afișează implicit Street Map (harta străzilor) și solicită dale cartografice externe când există o locație. Vizualizarea radar RSSI funcționează offline. [Sursa hărții și radarului RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## Alege următorul pas

Începe cu [ghidul de instalare RayScout](/articles/install-rayscout-orbic-rc400l/) pentru a porni un tablou simulat sau a adăuga hubul la un RC400L administrat deja. Consultă [laboratorul de confidențialitate Orbic cu trei tablouri](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) pentru rolul DagShell și ordinea de verificare a serviciilor. [Comparația dispozitivelor Rayhunter](/articles/rayhunter-device-comparison-2026-complete-review/) prezintă opțiunile hardware. [Ghidul de analiză a securității Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) explică examinarea înregistrărilor.

**Informație despre magazin.** Pentru un Orbic pregătit, consultă [listarea STS Collective cu firmware selectabil](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Caută RayScout în listările cu opțiunea DagShell și confirmă firmware-ul înainte de comandă. Folosește **SIMEONONSECURITY** pentru o reducere de până la 20% la articolele eligibile.
