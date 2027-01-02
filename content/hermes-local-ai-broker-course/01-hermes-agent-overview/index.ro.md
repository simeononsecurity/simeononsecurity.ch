---
title: "Lecția 1: Hermes Agent pentru securitate și automatizare: profiluri, skilluri și boți explicați"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "Înțelegeți Hermes Agent și componentele sale: profiluri, skilluri, memorie, boți, gateway-ul și board-ul kanban. Aflați când modelul persistent depășește un agent CLI de codare per proiect."
genre: ["Inteligență artificială", "Automatizare", "Auto-găzduit", "Securitatea IA"]
tags: ["hermes agent", "profiluri hermes", "boți hermes", "modul bot", "orchestrare agenți ia", "sisteme cu mai mulți agenți", "dispecer kanban", "skilluri de agent", "divulgare progresivă", "memorie persistentă", "agenți ia locali", "endpoint compatibil openai", "ollama", "vllm", "llama.cpp", "tailscale", "margine privată", "broker ia", "agent cli de codare", "automatizare de securitate", "profiluri de agent", "gateway de agent", "agenți programați", "agenți cron", "delegare sarcină", "subagenți", "ia auto-găzduită", "agentskills.io", "model context protocol", "ia pentru home lab"]
cover: "/img/cover/hermes-agent-overview-security-automation.webp"
coverAlt: "Ilustrație cu mai multe profiluri de agent etichetate, legate la un board comun de coordonare și la un endpoint de model local, pe fundal întunecat"
coverCaption: ""
archive-tags: ["multi-agent"]
---
[Reveniți la cursul Hermes Agent și IA locală (în engleză)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Hermes Agent este o platformă de agenți persistentă, nu o singură fereastră de chat.** Oferă fiecărui asistent propriul director home cu configurație, memorie, skilluri, credențiale și lucrări programate separate. O singură instalare rulează mai mulți agenți numiți simultan și îi coordonează printr-un board comun.

**Un agent de codare CLI per proiect trăiește într-un singur depozit pentru o singură sesiune.** Hermes păstrează starea între sesiuni și între proiecte, livrează mesaje pe platformele de chat și rulează singur sarcini programate. Această pagină definește componentele, mapează termenii și arată când modelul persistent merită configurarea suplimentară. Afirmațiile de aici provin din documentația Hermes revizuită la **21 octombrie 2026**.

<!--more-->

## Concluzii cheie

- **Un profil este un home separat pentru agent**, cu propria configurație, chei, memorie, skilluri, sarcini cron și bază de date.
- **Skillurile se încarcă la cerere**, astfel încât cunoștințele procedurale intră în prompt doar când lucrarea are nevoie de ele.
- **Memoria rămâne mică și mereu prezentă**, în timp ce căutarea în sesiuni gestionează reamintirea nelimitată.
- **Gateway-ul găzduiește un singur dispatcher**, care direcționează cardurile board-ului către profilul numit pe fiecare card.
- **Alegeți Hermes în locul unui agent CLI per proiect** când lucrarea se întinde pe sesiuni, proiecte, programări sau mai mulți agenți coordonați.

## Înainte de a începe

**Cerințe preliminare:** o instalare Hermes funcțională și confort la linia de comandă. Aveți nevoie de un furnizor de model, local sau găzduit, accesibil printr-un endpoint compatibil OpenAI. Nu este necesară experiență cu kanban sau cu mai mulți agenți.

**Timp estimat:** aproximativ 15 minute pentru citire și circa o oră pentru a ridica un al doilea profil și un prim card pe board. **Dificultate:** începător spre intermediar.

**Domeniu:** aceasta este prima pagină din seria **Hermes Agent și IA locală: un flux de lucru brokerizat**. Acoperă stratul de agenți. Paginile ulterioare acoperă marginea privată, brokerul și backendurile.

## Ce este Hermes Agent?

**Hermes Agent** este produsul. **Agentul** este asistentul care rulează și vă răspunde. **Un profil** este home-ul persistent pe care agentul îl citește și îl scrie. Separarea acestor trei termeni înlătură cea mai mare parte a confuziei din jurul configurațiilor cu mai mulți agenți.

Un profil este un director home Hermes separat, sub **`~/.hermes/profiles/<name>/`**. Fiecare conține propriile **`config.yaml`**, **`.env`**, **`SOUL.md`**, memorii, sesiuni, skilluri, sarcini cron și baza de date de stare. Hermes tratează un director ca profil doar când acesta conține un fișier de identitate precum `config.yaml`, `.env`, `SOUL.md`, `profile.yaml`, `auth.json` sau `state.db`. Un folder gol rămas de la logare este ignorat.

Cuvintele din jurul profilurilor au sensuri precise. Folosiți tabelul de mai jos ca glosar pentru restul paginii.

| Termen | Sens |
|---|---|
| **profil** | Un home Hermes persistent cu propria configurație, chei, memorie, sesiuni, skilluri, cron și stare |
| **agent** | Asistentul în execuție care folosește un profil. Numele produsului este Hermes Agent |
| **Bot** | Un profil afișat în lista Bot Mode, cu avatar și un chat fixat |
| **bot de mesagerie** | Un cont Telegram, Discord sau Slack conectat la gateway prin tokenul său de bot |
| **subagent** | Un copil `delegate_task` cu o conversație nouă, generat pentru o subsarcină de raționament |

*Fiecare Bot este un profil. Nu fiecare profil este un Bot.* [Documentația oficială a profilurilor](https://hermes-agent.nousresearch.com/docs/user-guide/profiles) enunță direct fiecare dintre aceste definiții.

## Profiluri: un director separat pentru fiecare agent {#profiluri-un-home-per-agent}

**Creați un profil și acesta devine propriul alias de comandă.** Un profil numit `coder` vă oferă imediat `coder chat`, `coder setup` și `coder gateway start`. Aliasul ține agenții separați departe de starea celuilalt.

Comenzile următoare ridică un al doilea profil. Sunt exemple ilustrative netestate, preluate din quick start-ul documentat.

```bash
hermes profile create researcher
researcher setup
researcher chat
```

**Folosiți un profil separat pentru fiecare agent.** Direcționarea a două procese de agent către același profil face ca ambele să scrie automat în memorie, iar fiecare încarcă scrierile celuilalt în promptul de sistem la începutul sesiunii. Cele două procese își amestecă astfel înregistrările în memoria profilului. Dacă agenții trebuie să partajeze memorie, folosiți profiluri separate și un serviciu extern de memorie.

**De ce îi pasă unui cititor de securitate sau automatizare:** profilurile separate oferă credențiale separate și piste de audit separate. Un agent de cercetare cu chei doar pentru citire și un agent de implementare cu chei de scriere nu împart niciodată un `.env`, așa că o greșeală într-unul nu ajunge la celălalt.

## Skilluri: cunoștințe la cerere

**Skillurile sunt documente de cunoștințe încărcate la cerere, cu divulgare progresivă.** Agentul listează mai întâi skillurile, deschide unul când o sarcină se potrivește și citește un fișier legat doar când are nevoie de detaliu. Conținutul complet intră în prompt doar la ultimul pas, ceea ce menține consumul de tokeni scăzut.

Tiparul de încărcare are trei niveluri:

- **`skills_list()`** returnează catalogul de nume și declanșatoare de o linie, în jur de 3.000 de tokeni.
- **`skill_view(name)`** încarcă întregul corp `SKILL.md` al unui skill când lucrarea o cere.
- **`skill_view(name, path)`** deschide o referință, un șablon sau un script legat din interiorul skillului.

Skillurile se află în **`~/.hermes/skills/`**, sursa de adevăr. Skillurile incluse sunt inițializate la instalare și la fiecare `hermes update`. Skillurile instalate din hub și cele create de agent ajung în același loc, iar un profil renunță la ele cu un marker `.no-bundled-skills`. Formatul urmează [standardul deschis agentskills.io](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), așa că un skill scris pentru un host se citește pe altul.

> **Concluzie cheie:** skillurile scalează cunoștințele fără a umfla fiecare prompt. Agentul plătește costul în tokeni al unei proceduri doar când rulează procedura.

## Memoria și procedurile încărcate la nevoie {#memorie-versus-skilluri}

**Memoria este un depozit mic de fapte, mereu prezent. Skillurile sunt proceduri la cerere.** Amestecarea celor două este o greșeală frecventă, așa că separarea de mai jos contează. Memoria călătorește în promptul de sistem la fiecare tură, așa că rămâne minusculă. Skillurile se încarcă doar când sunt relevante, așa că găzduiesc materialul lung.

| Depozit | Ce conține | Dimensiune și încărcare |
|---|---|---|
| **`MEMORY.md`** | Fapte despre mediu, convenții, lecții | 2.200 de caractere (~800 de tokeni), mereu în prompt |
| **`USER.md`** | Identitatea și preferințele utilizatorului | 1.375 de caractere (~500 de tokeni), mereu în prompt |
| **skilluri** | Cunoștințe procedurale | Încărcate la cerere, fără cost de prompt până la deschidere |
| **căutare în sesiuni** | reamintirea întrebării „am discutat despre X” | Nelimitată, căutare full-text peste sesiunile anterioare |

Ambele fișiere de memorie se află în **`~/.hermes/memories/`** și sunt injectate ca un instantaneu înghețat la începutul sesiunii. **Memoria nu se compactează automat.** O scriere peste limita de caractere returnează o eroare în loc să elimine intrări în tăcere, așa că agentul consolidează sau elimină intrări în aceeași tură și reîncearcă. Căutarea în sesiuni, susținută de căutare full-text peste baza de date de stare, este instrumentul separat pentru reamintire nelimitată. [Documentația memoriei persistente](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory) descrie ambele comportamente.

## Boți și boți de mesagerie

**Un Bot este un profil, fără nicio primitivă nouă de învățat.** Bot Mode este o interfață desktop peste profil, așa că un Bot are propriul rol, model, memorie, skilluri și avatar, toate stocate sub `~/.hermes/profiles/<name>/`. CLI-ul ajunge la același agent cu `hermes -p <bot> chat`, iar rutinele unui Bot apar în `hermes cron list`.

Cuvântul „bot” are două sensuri, așa că țineți-le separate:

- Un **Bot** este un profil afișat în lista Bot Mode. Construiți un specialist o dată și acesta rămâne disponibil.
- Un **bot de mesagerie** este un cont de platformă, precum un cont Telegram sau Discord, conectat prin gateway și identificat prin tokenul său de bot.

Un **subagent** nu este niciuna dintre acestea. Este un copil `delegate_task` cu o conversație nouă, generat pentru o subsarcină de raționament și dispărut când subsarcina se termină. [Documentația Bot Mode](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode) confirmă echivalența dintre un Bot și profilul din spatele lui.

## Livrarea mesajelor și repartizarea sarcinilor {#gateway-ul-și-dispatcher-ul}

**Gateway-ul este procesul gazdă de lungă durată.** Livrează mesajele platformei, rulează cron și rutine și găzduiește implicit **dispatcher-ul** kanban. Un singur gateway deține dispatcher-ul, așa că gateway-urile nu concurează niciodată pentru a genera aceeași lucrare. Alte gateway-uri per profil dezactivează dispatcher-ul și păstrează livrarea mesajelor în proprietatea profilului.

Dispatcher-ul este o buclă, implicit la fiecare 60 de secunde, cu un set constant de atribuții:

- **Promovează** sarcinile gata și recuperează revendicările învechite sau blocate.
- **Revendică** o sarcină atomic, astfel încât doi workeri să nu prindă niciodată același card.
- **Generează** profilul numit pe card ca propriul proces de sistem de operare.

**Responsabil necunoscut înseamnă abandon silențios.** Un card al cărui responsabil nu este un nume real de profil nu este niciodată dispecerizat și rămâne în așteptare fără eroare. Fundamentați fiecare card pe un profil din `hermes profile list` înainte de a-l crea. Acest singur mod de eșec cauzează mai multe board-uri blocate decât oricare altul.

## Coordonează sarcinile pe un tablou Kanban {#board-ul-kanban-lucru-coordonat}

**Tabloul permite coordonarea mai multor profiluri.** Fiecare unitate de lucru este un **card**, cu un responsabil, o stare, părinți, copii, comentarii și o predare. Dispatcher-ul potrivește responsabilul unui card cu un profil și rulează profilul potrivit în spațiul de lucru fixat al cardului, cu identitatea sarcinii setată în mediul său și un bloc de îndrumare adăugat în promptul de sistem.

Dependențele controlează fluxul. Un card copil așteaptă în backlog până când fiecare părinte ajunge la **done**, apoi este promovat la **ready**. Sarcina descompusă inițial rămâne activă ca părinte, astfel încât orchestratorul ei se trezește să judece rezultatul după ce copiii se termină.

Ciclul de viață documentat mută o revendicare printr-un set fix de stări:

| Etapă | Sens |
|---|---|
| **ready** | Promovat și în așteptarea unui worker liber |
| **running** | Revendicat, un proces worker este activ |
| **review** | Predat pentru o a doua verificare înainte de done |
| **blocked** | În așteptarea inputului uman sau a unei dependențe externe |
| **done / archived** | Terminal, rezultat înregistrat |

Workerii conduc board-ul printr-un **set de instrumente `kanban_*`** dedicat, nu prin apeluri shell la `hermes kanban`. Rezumatul de finalizare al unui worker este o autodeclarare, nu un fapt verificat. Pentru orice cu efecte secundare, precum fișiere scrise sau încărcări, orchestratorul sau o linie de revizuire reverifică independent rezultatul înainte ca lucrarea să fie finală. [Referința Kanban](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban) documentează board-ul, ciclul de viață și setul de instrumente.

## Când Hermes Agent depășește un agent CLI per proiect {#când-hermes-depășește-un-agent-cli-per-proiect}

**Un agent de codare CLI per proiect este limitat la un singur depozit pentru o singură sesiune.** Este instrumentul potrivit pentru editări focalizate într-un checkout. Hermes adaugă persistență, programare, mesagerie și coordonare între agenți, cu costul unei configurări mai mari. Alegeți după forma lucrării, nu după marcă.

| Volum de lucru | Potrivire mai bună | De ce |
|---|---|---|
| **Editări unice într-un singur depozit** | Agent CLI per proiect | Limitat la sesiune, fără infrastructură permanentă |
| **Lucru reluat între sesiuni** | Profil Hermes | Memoria și skillurile persistă în home-ul profilului |
| **Mai mulți agenți pe o sarcină comună** | Board kanban Hermes | Carduri durabile, părinți și dispecerizare cu un singur proprietar |
| **Sarcini programate sau recurente** | Cron și rutine Hermes | Sarcinile rulează sub gateway fără prezența unui om |
| **Livrare pe platforme de chat** | Bot de mesagerie Hermes | Gateway-ul rutează Telegram, Discord sau Slack |
| **Credențiale separate per rol** | Profiluri Hermes | Fiecare home are propriul `.env` și propria pistă de audit |

*Pentru o perspectivă centrată pe model asupra software-ului din jurul unui apel de model, consultați ghidul companion despre harness-uri de agenți din [Pașii următori](#pașii-următori).* Regula scurtă: alegeți Hermes când starea, programarea, izolarea sau coordonarea depășesc o singură sesiune. Păstrați un agent CLI per proiect pentru sarcini delimitate, în interiorul depozitului.

## Unde se potrivesc modelele locale

**Un profil își rezolvă modelul din `config.yaml`, așa că endpointul este configurație, nu cod.** Hermes vorbește cu orice endpoint compatibil OpenAI prin `provider: "custom"`, iar aliasurile `ollama`, `vllm` și `llamacpp` mapează la aceeași cale custom cu un `base_url`. Un singur base URL servește fiecare model pe care îl listează endpointul.

Seria stivește patru straturi. Agentul stă în vârf, iar fiecare strat de dedesubt ascunde o preocupare față de cel de deasupra:

- **Agenții** sunt profilurile și Boții Hermes descriși pe această pagină.
- **Marginea privată** este **Tailscale Aperture**, un gateway de identitate tailnet fără porturi publice, așa că doar dispozitivele din tailnet ajung la el.
- **Brokerul** este un endpoint compatibil OpenAI, independent de backend, în fața mai multor servere de modele.
- **Backendurile** sunt procesele de servire, precum Ollama, vLLM, llama.cpp sau Strata, fiecare cu un endpoint.

O margine publică precum LiteLLM este în afara domeniului acestei serii, care folosește în schimb calea privată, doar în tailnet. Fragmentul de profil următor îndreaptă un agent către o margine privată. Este un exemplu ilustrativ netestat, iar fiecare valoare din paranteze unghiulare este un substituent.

```yaml
model:
  default: "<MODEL_ID>"
  provider: "custom"
  base_url: "https://<APERTURE_HOST>/v1"
  api_mode: chat_completions

model_overrides:
  custom:
    "<MODEL_ID>":
      context_window: 131072
```

**Fixați valorile reale când endpointul le raportează incomplet.** O margine compatibilă OpenAI anunță uneori o fereastră de context greșită sau așteaptă `/v1/chat/completions`, în timp ce un profil folosește implicit un API de mesaje. Setați `model_overrides.<provider>.<model>.context_window` și `model.api_mode: chat_completions` pentru a elimina ghicitul. Un card kanban care transmite `model=` sau `provider=` suprascrie profilul pentru acel card.

## Exemplu practic: distribuiți lucrul către două profiluri

**Tiparul este un card părinte și un copil condiționat.** Un profil de cercetare adună surse, apoi un profil de scriere redactează pe baza cercetării finalizate. Copilul rămâne în backlog până când părintele ajunge la done.

Aceste comenzi sunt exemple ilustrative netestate. Înlocuiți fiecare substituent și nu lipiți niciodată un host, o cheie sau o cale de utilizator reale într-un card.

```bash
hermes kanban create "Cercetare: sursele corpusului de recuperare" \
  --assignee researcher

hermes kanban create "Redactare: ghid de ingestie a corpusului" \
  --assignee writer \
  --parents <PARENT_TASK_ID>
```

În interiorul unui agent orchestrator, același flux rulează ca apeluri de instrumente, nu ca verbe CLI. Agentul apelează `kanban_create` pentru părinte, capturează id-ul returnat, apoi apelează `kanban_create` pentru copil cu id-ul capturat în `parents`. Scriitorul citește cercetarea prin propriul `kanban_show`, care returnează predarea părintelui de tratat ca adevăr de referință.

Porniți hostul care rulează board-ul cu comenzile următoare. Sunt exemple ilustrative netestate.

```bash
hermes kanban init
hermes gateway start
hermes kanban watch
```

> **Rezultat așteptat:** cardul scriitorului rămâne în backlog, apoi este promovat la ready în momentul în care cardul cercetătorului ajunge la done, iar dispatcher-ul generează profilul scriitorului în spațiul de lucru al cardului.

### Verifică prima predare

Fișele de cercetare și redactare de mai sus formează o **succesiune**. La început, doar o fișă este gata de lucru. Pentru a reprezenta pe hârtie distribuirea în paralel, desenează lângă verificarea sursei o a doua fișă de cercetare independentă pentru condițiile licenței. Redactorul trebuie să aștepte ambele rezultate. Dacă verificarea sursei se termină prima, încă lipsesc detaliile privind permisiunile.

Înainte de redactare, asociază fiecare predare cu un pasaj din sursă. Dacă fișa este marcată ca finalizată, dar documentul nu este accesibil, afirmația corespunzătoare rămâne neverificată.

## Depanare

Moduri frecvente de eșec, fiecare formulat astfel încât să îl recunoașteți înainte să vă coste o oră.

- **Responsabil necunoscut, card blocat.** Un card al cărui responsabil nu este un profil real nu este niciodată dispecerizat și nu afișează nicio eroare. Verificați numele față de `hermes profile list` înainte de a crea cardul.
- **Linia de stare rămâne în urma realității.** Un gateway raportează idle în timp ce un worker își termină ultima tură, iar dispatcher-ul recuperează un worker terminat doar după o scurtă întârziere. Citiți evenimentul terminal al sarcinii, nu linia de stare, pentru a confirma că o rulare s-a încheiat.
- **Finalizarea autodeclarată nu este verificare.** Un rezumat `kanban_complete` este o afirmație. Pentru efecte secundare externe, cereți o cale, un URL sau un id și inspectați-l înainte de a declara lucrarea terminată.
- **Solicitări de aprobare pe fișiere protejate.** Scrierea în `.env` sau în configurația furnizorului declanșează o solicitare de aprobare a comenzii, iar un worker fără interfață se blochează. Țineți workerii departe de fișierele protejate dacă sarcina nu le cere și nu lăsați niciodată un worker să tasteze un secret.
- **Doi agenți, un home.** Partajarea unui profil între procese combină memoria scrisă automat într-o stare pe care nu a creat-o nimeni. Dați fiecărui agent propriul profil.
- **Endpointul raportează incomplet contextul sau un mod API greșit.** O margine compatibilă OpenAI anunță o fereastră greșită sau așteaptă o rută diferită, producând fallback silențios sau erori 404. Fixați explicit `context_window` și `api_mode`.
- **Scriere în memorie respinsă.** O scriere în memorie peste limită returnează o eroare în loc să elimine intrări. Consolidați sau eliminați intrări în aceeași tură, apoi reîncercați.

## Pașii următori

Acum cunoașteți componentele Hermes Agent și punctul în care modelul persistent merită configurarea. Continuați cu restul seriei și cu ghidurile conexe de mai jos.

- Construiți o listă și distribuiți lucrul în [Boții și profilurile Hermes: un flux de lucru fan-out (în engleză)](https://simeononsecurity.com/hermes-local-ai-broker-course/07-bot-profiles-fan-out/).
- Puneți un endpoint în fața mai multor servere de modele în [Brokerul de IA compatibil OpenAI (în engleză)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
- Adăugați marginea privată doar în tailnet în [Tailscale Aperture ca gateway de IA local (în engleză)](https://simeononsecurity.com/hermes-local-ai-broker-course/05-tailscale-aperture-private-edge/).
- Citiți arhitectura completă în [Hermes Agent și IA locală: un flux de lucru brokerizat (în engleză)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/).
- Comparați software-ul din jurul unui apel de model în [Cele mai bune harness-uri de agenți IA](/articles/best-ai-agent-harnesses/).
- Scrieți regulile depozitului pe care le citesc agenții în [Scrieți AGENTS.md și CLAUDE.md pentru agenții de codare](/articles/effective-ai-agents-md-context/).
- Începeți de la elementele de bază în [Cursul practic de fluxuri de lucru cu IA](/effective-ai-course-start/).

Continuați cu [Lecția 2: Alegeți un backend](/hermes-local-ai-broker-course/02-choose-a-backend/).
