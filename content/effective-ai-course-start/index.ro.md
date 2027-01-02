---
title: "Curs practic de fluxuri cu IA: programare, testare și predarea lucrului"
date: 2026-10-10
lastmod: 2027-01-02
toc: true
draft: false
description: "Folosește ChatGPT și agenți de programare pentru a delimita o sarcină, a testa local o modificare și a verifica predarea către o sesiune nouă pe baza sursei și a rezultatelor."
educationallevel: "Începător"
genre: ["Inteligență artificială", "Inginerie software", "Productivitate"]
tags: ["curs de flux de lucru AI", "cum să folosești AI eficient", "curs ChatGPT", "curs Claude", "Codex CLI", "Claude Code", "OpenCode", "server MCP", "agenți AI", "gestionarea ferestrei de context"]
course_landing: true
course_keywords: ["flux de lucru AI", "ChatGPT", "Claude Code", "server MCP", "gestionarea ferestrei de context"]
cover: "/img/cover/effective-ai-course-start.webp"
coverAlt: "Un traseu practic de curs AI care leagă un proiect de chat, un depozit de cod, un instrument, o revizuire și un rezultat final"
coverCaption: ""
---

**Învață un singur flux de lucru de încredere pentru munca asistată de AI.** Începe cu o sarcină de chat inofensivă. Apoi folosește același proiect fictiv de atelier pentru a configura contextul, a edita un program mic, a verifica informații externe, a delega o revizuire și a verifica un rezultat final.

## Cui se adresează acest curs

**Începe aici dacă folosești ChatGPT sau Claude și vrei să lucrezi mai fiabil.** Lecțiile 1 și 2 nu necesită cod sau terminal. Un agent de codare este un asistent AI cu acces la fișierele proiectului și la instrumente. Lecția 0 pregătește laboratorul local înainte de lecțiile despre depozit. [Lecția de configurare](/articles/effective-ai-course-setup/) oferă comenzi și o cale de resetare.

**Planifică șapte până la zece ore** pentru toate lecțiile și exercițiile, plus 90 până la 120 de minute pentru proiectul final. Folosește date sintetice. Un cont de chat și un agent de codare disponibil susțin traseul practic. Nu ai nevoie de conturi la fiecare produs menționat în curs.

**Traseul de studiu** folosește un cont de chat, Python și Git local, surse din browser și conversații separate în locul subagenților nativi. Marchează pașii MCP și de agent de codare ca nerulați atunci când accesul lipsește. Acest traseu predă metoda și verificările locale fără a pretinde utilizarea practică a instrumentelor absentă din înregistrare.

| Traseu | De unde să începi | Înregistrare de finalizare |
|---|---|---|
| **Introducere în browser** | Lecțiile 1 și 2 | Doar artefacte de chat, nu finalizarea completă a cursului |
| **Curs de studiu** | Lecția 0, apoi lecțiile 1 până la 10 și 12 | Verificări manuale de laborator, sursă din browser, lucrător simulat, instrumente indisponibile marcate ca nerulate |
| **Curs conectat** | Lecția 0, apoi lecțiile 1 până la 10 și 12 | Editare observată a agentului de codare, citire MCP, sesiune de lucrător și verificări locale |

**Lecția 11 este opțională pe ambele trasee complete.** Finalizează lecția 0 înainte de lecția 3 chiar dacă ai început în browser. O înregistrare de studiu și una conectată descriu dovezi diferite, nu scoruri de promovare diferite.

## Ce vei construi

**Proiectul comun de practică** este un atelier fictiv. Un proiect de chat păstrează programul aprobat. Un laborator Python descărcabil raportează numărul de sarcini ale atelierului. Lecția 5 adaugă un filtru de stare. Proiectul final pornește de la un laborator nou și adaugă un raport JSON pe care îl citește alt program. Python 3.10 sau o versiune mai nouă susține soluția de referință din lecția 5. [Arhiva laboratorului de pornire](/downloads/effective-ai-course-lab.zip) conține fișiere sursă, teste, două cerințe separate și instrucțiuni de resetare.

| Etapă | Artefact pentru cititor |
|---|---|
| **Chat** | Program sintetic, instrucțiuni de proiect, memento corectat |
| **Depozit** | `AGENTS.md` scurt, indicator opțional `CLAUDE.md`, pachet de sarcini |
| **Instrumente** | Înregistrare de citire MCP sau verificare etichetată a sursei din browser |
| **Agenți** | Raport scurt al lucrătorului și decizie de integrare |
| **Livrare** | Diff de raport JSON, teste, înregistrare de utilizare, predare către o sesiune nouă |

## Lecțiile cursului

| # | Lecție | Cu ce termini |
|---|---|---|
| **0** | [Configurează laboratorul cursului](/articles/effective-ai-course-setup/) | Un dosar sigur de practică și o linie de bază care trece |
| **1** | [Folosește AI cu un flux de lucru de încredere](/articles/effective-ai-workflow-foundations/) | E-mail corectat și înregistrare a revizuirii |
| **2** | [Proiecte ChatGPT și Claude: testează contextul și accesul](/articles/effective-ai-chat-projects/) | Sursele proiectului, probă într-o conversație nouă și verificarea accesului |
| **3** | [Scrie contextul depozitului cu AGENTS.md](/articles/effective-ai-agents-md-context/) | Harta proiectului și granița surselor |
| **4** | [Scrie pachete de sarcini](/articles/effective-ai-task-packets/) | Cerere limitată de sarcină de cod |
| **5** | [Rulează prima sarcină a agentului de codare](/articles/effective-ai-coding-agent-first-task/) | Editare delimitată, diff și rezultat al testelor |
| **6** | [Controlează ferestrele de context](/articles/effective-ai-context-window-management/) | Predare compactă testată într-o sesiune nouă |
| **7** | [Conectează și testează MCP](/articles/effective-ai-mcp-server-setup/) | Înregistrare de citire și de eliminare a instrumentului |
| **8** | [Verifică rezultatul AI](/articles/effective-ai-output-verification/) | Înregistrare de sursă, diff, test, confidențialitate și cost |
| **9** | [Delegă către agenți](/articles/effective-ai-agent-delegation/) | Un raport independent de lucrător și o notă de integrare |
| **10** | [Rulează bucle de obiective delimitate](/articles/effective-ai-bounded-agent-loops/) | Contract de reîncercare și predare la eșec · [Verifică ce comandă s-a încheiat cu succes](/articles/effective-ai-bounded-agent-loops/#check-the-program-exit-status) |
| **11** | [Evaluează agenți specializați](/articles/effective-ai-specialized-agent-evaluation/) | Fișă opțională de acces și decizie de pilot |
| **12** | [Finalizează proiectul final](/articles/effective-ai-capstone/) | Raport JSON verificat și predare către o sesiune nouă · [Testează o stare absentă din datele inițiale](/articles/effective-ai-capstone/#verify-unfamiliar-status-counts) · [Verifică tipurile numărătorilor JSON](/articles/effective-ai-capstone/#verify-json-count-types) |

**Urmează ordinea la prima parcurgere.** Lecția opțională despre agenți specializați te ajută să evaluezi instrumente persistente precum OpenClaw și Hermes Agent. Nu este necesară pentru a rula proiectul final.

## Instrumente acoperite

**ChatGPT și Claude** apar în lecțiile despre proiect și surse. **Codex în aplicația desktop ChatGPT, Codex CLI, Claude Code CLI și OpenCode** apar în prima sarcină de codare. Lecțiile ulterioare acoperă `AGENTS.md`, `CLAUDE.md`, servere MCP, agenți lucrători, ferestre de context, bucle de obiective și platforme de agenți specializați.

| Suprafață | Rulează sarcina de practică | Cel mai potrivit în acest curs |
|---|---|---|
| **Proiect de chat ChatGPT sau Claude** | Chat cu surse de proiect încărcate | Schiță de atelier și verificări de surse |
| **Codex desktop sau CLI** | Sarcină de agent într-un spațiu de lucru local sau găzduit selectat | Editare de depozit, diff și teste |
| **Claude Code CLI** | Sesiune de agent deschisă din dosarul laboratorului | Editare de depozit și revizuire de lucrător |
| **OpenCode TUI** | Sesiune de agent folosind un furnizor ales și proiect local | Editare de depozit cu alegerea furnizorului |
| **OpenClaw sau Hermes Agent** | Mediu de execuție persistent separat pentru agenți, în funcție de gazda configurată | Evaluare opțională de declanșare, memorie și acces |

**Alege o singură suprafață de codare pentru laborator.** Verifică spațiul de lucru activ, furnizorul, setările de permisiuni și execuția locală sau la distanță înainte de a partaja fișiere. [Prima sarcină de codare](/articles/effective-ai-coding-agent-first-task/) oferă calea de lansare. [Lecția despre agenți specializați](/articles/effective-ai-specialized-agent-evaluation/) tratează mediile de execuție persistente.

**Selecția detaliată a produselor are deja propriile ghiduri.** Folosește [comparația agenților de codare CLI](/articles/cli-coding-agents-comparison/) și [comparația agenților de codare GUI](/articles/gui-coding-agents-comparison/) dacă ai nevoie de o alegere de produs mai amplă. Acest curs menține traseul principal concentrat pe un singur proiect mic.

## Standard de finalizare

**Finalizează artefactul fiecărei lecții și verifică-l.** Proiectul final cere șapte puncte de control: rezumatul proiectului, harta depozitului, sursa externă, revizuirea lucrătorului, editarea delimitată, testele independente și predarea către o sesiune nouă. Înregistrează rezultatele observate separat de exemplele așteptate. Marchează un pas ca nerulat atunci când folosești un traseu de rezervă.

**Un rezultat conectat complet** include un diff de cod limitat la fișierele permise, teste care trec, un număr implicit de 4, JSON valid cu două sarcini deschise și două finalizate, o eroare pentru un format invalid și o sesiune nouă care numește sursa și rezultatul. Un instrument configurat sau un mesaj de agent singur nu trece un punct de control.

La predarea lucrării către o sesiune nouă, cere-i să identifice fișierul de laborator și cerința înainte de a deschide modificarea. Compară răspunsul cu cerința consemnată, apoi verifică cele trei rezultate ale proiectului final folosind ieșirile salvate ale comenzilor. Dacă o funcție nu era disponibilă, prezintă dovezile alternative și indică punctul de control din traseul conectat care mai trebuie verificat.

**Verifică din nou predarea după o modificare.** Înregistrarea predării arată că verificarea JSON a trecut, dar jurnalul de comenzi este anterior ultimei editări. Lasă verificarea deschisă. Repetă același control pe revizia finală și consemnează comanda și codul de ieșire. Actualizează înregistrarea, astfel încât sesiunea următoare să știe ce revizie a trecut verificarea.

## Continuă după acest curs

**Acest curs predă operarea de nivel începător într-un singur depozit mic.** [Cursul de implementare a colaborării cu AI](/ai-collaboration-course-start/) acoperă autoritatea echipei și publicarea în GitHub, Confluence și Jira. Laboratorul său de retenție, permisiunile și munca de recuperare încep după ce cunoști fluxul de lucru de aici. [Cadrul de colaborare cu AI](/articles/one-source-many-tools-ai-collaboration-framework/) explică proprietatea mai largă asupra surselor.

**Începe cu [Configurarea cursului](/articles/effective-ai-course-setup/)**. Revino la [Cursuri și ghiduri (în engleză)](https://simeononsecurity.com/courses-and-playbooks/) pentru alte trasee de studiu.

{{< centerbutton href="/articles/effective-ai-course-setup/" >}}
  Începe configurarea cursului
{{< /centerbutton >}}
