---
title: "Sfârșitul asistenței pentru Dev Home și configurarea Dev Drive în Windows 11"
date: 2023-06-15
lastmod: 2026-12-31
toc: true
draft: false
description: "Microsoft a încheiat asistența pentru Dev Home în mai 2025. Creează un volum Dev Drive din Setări în Windows 11."
tags: ["Dev Home", "Dev Drive", "Dezvoltare Windows", "fluxul de dezvoltare", "widget-uri personalizabile", "configurația mașinii", "Integrarea GitHub", "stocare optimizată", "Dezvoltatorii Windows", "flux de lucru simplificat", "gestionarea codului", "monitorizarea proiectului", "optimizarea stocării", "instrumente de dezvoltare", "productivitatea dezvoltatorilor", "Mediu Windows", "Formatul de volum ReFS", "optimizarea performanțelor", "performanța sistemului de fișiere", "Depozite GitHub", "soluție de stocare", "Windows 11", "gestionarea stocării", "colaborare eficientă", "active de dezvoltare", "instrumente de productivitate", "Documente de dezvoltare Windows", "eficiența dezvoltării", "optimizarea fluxului de lucru", "Mediu de dezvoltare Windows"]
cover: "/img/cover/A_cartoon_illustration_depicting_a_developer_working.webp"
coverAlt: "Ilustrație cu un dezvoltator care lucrează la calculator."
coverCaption: ""
---

Microsoft a încheiat asistența pentru Dev Home în mai 2025. Dev Drive este încă disponibil în Windows 11. Poți crea un astfel de volum din **Setările Windows**, fără să instalezi Dev Home.

{{< section-alias "dev-drive-stocare-îmbunătățită-pentru-dezvoltatorii-windows" "caracteristici-cheie-ale-dev-drive" >}}

## Configurează Dev Drive în Windows 11

Dev Drive este un volum de stocare bazat pe sistemul de fișiere rezilient (ReFS), optimizat pentru activități de dezvoltare. Ai nevoie de Windows 11, versiunea de compilare 22621.2338 sau mai recentă, drepturi de administrator local și cel puțin 50 GB de spațiu liber pe disc. Microsoft indică minimum 8 GB de memorie și recomandă 16 GB.

1. Deschide **Setări** (Settings) > **Sistem** (System) > **Stocare** (Storage) > **Setări avansate de stocare** (Advanced storage settings) > **Discuri și volume** (Disks & volumes). Selectează **Creează un volum Dev Drive** (Create dev drive).
2. Selectează **Creează un VHD nou** (Create new VHD) pentru a configura un hard disk virtual fără să redimensionezi o partiție. Introdu un nume, alege un folder din profilul tău de utilizator și setează o capacitate de cel puțin 50 GB. Microsoft recomandă formatul **VHDX** și opțiunea **Extindere dinamică** (Dynamically expanding). Urmează instrucțiunile rămase pentru a crea volumul.
3. Deschide **Acest PC** (This PC) în Explorer și verifică dacă apare unitatea nouă. Folosește-o pentru depozitele de cod sursă, memoria cache a pachetelor și fișierele rezultate din compilare. Păstrează aplicațiile, cum ar fi editorul, pe unitatea obișnuită.

Pentru a folosi o partiție fizică, alege **Redimensionează un volum existent** (Resize an existing volume) pentru a elibera spațiu sau alege opțiunea pentru spațiul nealocat pe disc dacă apare. Ai nevoie de cel puțin 50 GB de spațiu nealocat. Creează o copie de rezervă înainte de redimensionare. Stabilește eticheta, litera unității și dimensiunea volumului nou. Windows desemnează volumul drept Dev Drive când îl formatează. Windows nu acceptă conversia directă a unui volum existent. Reformatarea unui volum îi șterge conținutul.

Dacă nu apare opțiunea **Creează un volum Dev Drive** (Create dev drive), verifică actualizările Windows și repornește calculatorul. Dacă organizația ta gestionează calculatorul, întreabă administratorul dacă politica permite folosirea Dev Drive.

{{< section-alias "dev-home-centrul-de-control-pentru-dezvoltatorii-windows" "caracteristici-cheie-ale-dev-home" >}}

## La ce servea Dev Home

Dev Home era un panou de control pentru dezvoltatorii care lucrau în Windows. Widgeturile afișau date despre procesor, GPU, memorie și rețea, precum și activitatea din GitHub. Instrumentele de configurare îi ajutau pe dezvoltatori să instaleze aplicații, să cloneze depozite, să aplice o configurație WinGet și să creeze un volum Dev Drive. [Videoclipul de lansare din 2023](https://www.youtube.com/watch?v=bC-60KNgLuE) prezintă fosta aplicație Dev Home.

{{< youtube id="bC-60KNgLuE" >}}

{{< section-alias "concluzie" >}}

## Referințe

- [Microsoft Learn: documentația arhivată pentru Dev Home](https://learn.microsoft.com/en-us/previous-versions/windows/dev-home/setup)
- [Microsoft Learn: configurarea unui volum Dev Drive în Windows 11](https://learn.microsoft.com/en-us/windows/dev-drive/)
