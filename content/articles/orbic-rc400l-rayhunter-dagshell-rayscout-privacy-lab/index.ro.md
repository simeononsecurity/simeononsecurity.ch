---
title: "Laborator de confidențialitate Orbic RC400L cu Rayhunter, DagShell și RayScout"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Configurează un laborator de confidențialitate Orbic RC400L și testează tablourile locale Rayhunter, DagShell și RayScout."
genre: ["Securitate wireless", "Confidențialitate", "Diagnosticare de rețea"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "laborator de confidențialitate"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "Ilustrație editorială cu un hotspot compact în centrul a trei panouri distincte de tablou de bord."
coverCaption: ""
---

Un Orbic RC400L reunește trei funcții într-un hotspot LTE de buzunar. **EFF Rayhunter** semnalează activitate celulară neobișnuită. **DagShell** afișează interfețele, rutele și starea conexiunii hotspotului. **RayScout** adaugă observații Wi-Fi și despre celula deservitoare, apoi rezumă alertele Rayhunter. Pe o stație privată de testare a penetrării, cele trei vizualizări te ajută să-ți documentezi echipamentul și să înțelegi ce nivel a produs o constatare.

Începe cu o unitate pregătită sau cu acces autorizat deja disponibil. Verifică câte un serviciu și notează ce funcționează după repornire. Administratorul RayScout documentează funcționarea alături de Rayhunter și, opțional, DagShell. Configurația cu trei instrumente descrisă aici a fost verificată în raport cu documentația și codul sursă al proiectelor. Performanța și stabilitatea pe o singură unitate necesită încă un test hardware. [Documentația RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## Trei instrumente și trei tablouri locale

Conectează-te la rețeaua Wi-Fi privată a dispozitivului Orbic și introdu adresa completă, inclusiv schema și portul. Adresele de mai jos presupun gateway-ul implicit al hotspotului și portul implicit de ascultare al fiecărui serviciu.

| Instrument | Tablou de bord | Utilizare |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | Pornește sau verifică o înregistrare celulară, inspectează euristicile și descarcă o captură. |
| DagShell | `https://192.168.1.1:8443/` | Verifică timpul de funcționare, interfețele hotspotului, rutele și conexiunile active. |
| RayScout | `http://192.168.1.1:8090` | Vezi observațiile Wi-Fi și ale celulei, starea Rayhunter și exportă o sesiune locală. |

Rayhunter și RayScout oferă tablourile prin HTTP. DagShell folosește HTTPS cu un certificat local. Un avertisment al browserului înseamnă că acesta nu a stabilit încrederea în certificat. Verifică certificatul sau autoritatea de certificare semnatară în evidența de aprovizionare înainte să ai încredere în tablou. Păstrează interfețele administrative pe o conexiune privată de management. [Documentația EFF despre interfața web](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Accesarea tabloului DagShell](https://github.com/dagnazty/DagShell#accessing) · [Accesarea tabloului RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Pornește câte un serviciu

1. **Începe cu Rayhunter.** Verifică dacă eticheta hardware indică RC400L. Introdu un SIM compatibil pentru monitorizarea celulară. EFF precizează că Rayhunter nu necesită un plan de servicii plătit. Utilizarea obișnuită a hotspotului pentru Internet ține de cerințe separate ale operatorului. Deschide Rayhunter și verifică existența unei înregistrări cu un marcaj temporal plauzibil. Salvează o captură de bază mică. [Întrebări frecvente EFF despre Rayhunter](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [Asistență Verizon pentru Orbic](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **Verifică DagShell pe o unitate pregătită sau deja administrată.** Deschide tabloul HTTPS, verifică timpul de funcționare și compară vizualizările IP și de rutare cu configurația cunoscută a stației. Consultă notele de aprovizionare pentru versiunea instalată și certificat. Limitează exercițiul la diagnosticare cu acces doar pentru citire. [Documentația proiectului DagShell](https://dagnazty.github.io/DagShell/) · [Ghidul DagShell și Rayhunter](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#capacități-complementare)
3. **Adaugă RayScout prin accesul administrativ USB autorizat deja disponibil.** Folosește [ghidul de instalare RayScout](/articles/install-rayscout-orbic-rc400l/) pentru hubul ARMv7 și un tablou accesibil doar prin USB. Configurația se deschide la `http://127.0.0.1:8090` pe computerul conectat. Un serviciu RayScout obișnuit, legat de Wi-Fi, folosește adresa din tabel. Citește [prezentarea RayScout](/articles/rayscout-orbic-rc400l-rf-monitoring/) înainte să adaugi un senzor Bluetooth sau o sursă GPS.
4. **Repornește și repetă verificările.** Verifică pagina administrativă standard, înregistrarea Rayhunter și starea DagShell. Repornește manual RayScout dacă ai folosit ghidul exclusiv USB. Un tablou accesibil arată că serviciul web răspunde. Un marcaj temporal mai nou al înregistrării, starea de rețea actualizată și observațiile noi verifică cele trei fluxuri de date.

**Păstrează clar domeniul instalării.** Fluxurile documentate ale proiectelor folosesc căi de acces privilegiat la Orbic. O unitate preconfigurată cu Rayhunter și DagShell oferă o referință pentru primele două tablouri. Procedura USB RayScout pornește de la acces administrativ USB existent. Dacă unitatea nu are acel acces, începe cu demonstrația simulată.

## Verifică serviciile la o încărcare redusă

Folosește propriul punct de acces și o topologie de rețea cunoscută. În RayScout, caută o observație recentă pentru acel punct de acces. În DagShell, verifică ruta și starea hotspotului. În Rayhunter, notează ora înregistrării active și eventualele avertismente euristice numite. Compară rezultatele cu configurația cunoscută fără să schimbi setările în timpul testului.

**Porturile diferite nu izolează radiourile.** RayScout interoghează interfețele AT ale modemului și citește Rayhunter prin interfața HTTP locală. Unele interfețe ale modemului se suprapun cu DagShell. Dacă rezultatele se blochează sau devin neconcordante, oprește interogările suplimentare ale modemului și verifică din nou Rayhunter separat. Compară după fiecare schimbare și notează versiunile și simptomele. [Colectorul celular RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [Configurația dispozitivului DagShell](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

Dacă toate cele trei tablouri nu funcționează, redeschide pagina administrativă standard Orbic la `http://192.168.1.1` și verifică Wi-Fi-ul și gateway-ul. Dacă nu funcționează doar unul, verifică schema și portul, apoi verifică dacă serviciul rulează. [Instrucțiunile standard Verizon de administrare](https://www.verizon.com/support/knowledge-base-232789/)

Folosește [FAQ-ul de compatibilitate a dispozitivelor Rayhunter](/articles/how-to-flash-rayhunter-devices-complete-guide/#întrebări-despre-dispozitive-și-compatibilitate) pentru identificarea unui hotspot, [ghidul de depanare Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) pentru eșecuri de înregistrare și [ghidul de analiză a securității Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) pentru interpretarea constatărilor. O alertă este un indiciu de investigat. O sesiune fără alerte nu exclude supravegherea. [Constatările EFF din primele implementări](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## Comandă o configurație de bază pregătită, dacă este nevoie

STS Collective oferă trei opțiuni relevante pentru comandarea unui Orbic. Alege RayScout când este disponibilă o opțiune DagShell și confirmă firmware-ul, eticheta hardware și accesoriile incluse înainte de comandă. Folosește **SIMEONONSECURITY** pentru o reducere de până la 20% la articolele eligibile.

- [Orbic RC400L pregătit cu Rayhunter și DagShell](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [Orbic cu opțiuni de stare și firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [Orbic RC400L cu ambalaj deschis și opțiuni de firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

Construiește o configurație de bază în jurul primei întrebări la care vrei să răspunzi. Folosește Rayhunter pentru semnalizare celulară, DagShell pentru configurația hotspotului și RayScout pentru observații despre rețelele wireless apropiate. Păstrează înregistrările și datele de localizare local până când le verifici conținutul.
