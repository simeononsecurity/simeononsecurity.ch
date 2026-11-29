---
title: "Ce laptopuri, PC-uri și telefoane vechi merită folosite pentru AI în regim privat?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Folosește llama.cpp RPC pentru a încadra un model în memoria a două calculatoare, compară opțiunile de rulare cu Ollama și măsoară viteza de procesare a prompturilor, memoria rămasă disponibilă și puterea electrică absorbită de echipamentele pe care le ai de rezervă."
genre: ["AI locală", "Laborator IT la domiciliu"]
tags: ["inferență locală", "reutilizarea echipamentelor", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Un telefon trimite o solicitare de chat către un PC desktop, în timp ce un laptop se ocupă separat de o transcriere."
coverCaption: ""
---

**Un singur model pe două calculatoare?** Rulează `llama-server` pe calculatorul care găzduiește fișierul modelului și un worker llama.cpp RPC pe celălalt. Workerul păstrează o parte din model și efectuează calculele cu propriile resurse hardware. Cu versiunea standard a Ollama, un al doilea server îți oferă o altă destinație pentru o cerere întreagă. Alege în funcție de resursa care îți lipsește: spațiu pentru un singur model, timp pentru procesarea unui prompt lung sau capacitate pentru un al doilea utilizator.

**Începe cu cel mai rapid calculator pe care îl ai deja.** Încearcă o solicitare reală pe un model local, apoi stabilește ce problemă ar rezolva un al doilea dispozitiv. Consumul unui laptop de rezervă se justifică dacă acesta termină transcrierile în timp ce PC-ul desktop se ocupă de chat. Merită să împarți un model între cele două calculatoare dacă niciunul nu are suficientă memorie disponibilă și dacă, după împărțire, modelul răspunde suficient de repede pentru sarcina ta. Un telefon vechi își găsește adesea utilitatea ca dispozitiv client.

## Verifică ce încape pe un singur dispozitiv

Trei telefoane cu câte 8 GB și un laptop cu 16 GB însumează **40 GB de RAM instalată**. O aplicație de pe laptop vede doar memoria laptopului. Sistemul de operare și celelalte programe au nevoie de o parte din ea. Mediul de execuție al modelului are nevoie de spațiu pentru ponderi, zone tampon temporare și o memorie cache cheie-valoare, care păstrează informații despre tokenurile anterioare. Conversațiile mai lungi și un număr mai mare de utilizatori simultani cresc necesarul de memorie. Chiar dacă fișierul modelului este mai mic decât memoria RAM instalată, testează încărcarea la lungimea de context pe care o vei folosi. [Dimensiunea modelului, contextul și memoria](/articles/local-ai-model-gpu-context-guide/)

| Echipamente pe care le ai deja | Prima sarcină de încercat |
|---|---|
| **PC sau laptop vechi de birou** | Încarcă local un model cuantizat de mici dimensiuni. Cronometrează rezumarea unui document pe care îl folosești frecvent. |
| **PC desktop pentru jocuri** | Verifică dacă mediul de execuție instalat recunoaște GPU-ul. Urmărește memoria GPU și memoria RAM a sistemului în timpul încărcării modelului. |
| **Telefon de rezervă** | Folosește browserul drept client de chat sau rulează o sarcină simplă fără conexiune la internet. Verifică starea bateriei înainte de a lăsa dispozitivul conectat la încărcător. |
| **Al doilea calculator cu resurse suficiente** | Dă-i o sarcină proprie, precum transcrierea, generarea de reprezentări vectoriale pentru căutare sau rularea unei a doua copii a modelului de chat. |

Cuantizarea stochează ponderile la o precizie mai mică pentru a reduce memoria ocupată. Un model de tip amestec de experți folosește, pentru fiecare token, ponderile unui subset de experți, dar mediul de execuție trebuie să aibă acces și la ceilalți experți. Mutarea unei părți a sarcinii pe CPU sau încărcarea din stocare reduce necesarul de memorie GPU în schimbul timpului de transfer. Testează exact fișierul modelului, versiunea compilată a mediului de execuție și dimensiunea contextului înainte de a cumpăra un adaptor, un switch de rețea sau un GPU. [Inferența și backendurile hardware din llama.cpp](https://github.com/ggml-org/llama.cpp)

### Câtă memorie în plus îți oferă un al doilea calculator?

Ia **Qwen2.5-14B-Instruct** ca exemplu pentru estimarea necesarului de memorie. Fișierul său GGUF în format Q4_K_M ocupă 8,99 GB pe disc, adică aproximativ 8,37 GiB. Un GPU cu 8 GiB nu are suficientă memorie nici măcar pentru fișier. Începe prin a măsura separat memoria VRAM liberă și memoria RAM de sistem liberă pe fiecare calculator. Pe un dispozitiv cu memorie unificată, procesorul și GPU-ul folosesc aceeași memorie. Dacă le-ai aduna, capacitatea aparentă s-ar dubla. [Dimensiunile fișierelor cuantizate](https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF)

Lungimea contextului schimbă necesarul de memorie. Acest model are 48 de straturi, opt capete pentru chei și valori și 128 de valori pe cap (5.120 de dimensiuni ascunse împărțite la 40 de capete de atenție). Cu chei și valori pe 16 biți, memoria cache pentru un token ocupă aproximativ **192 KiB**: două tablouri × 48 de straturi × opt capete × 128 de valori × doi octeți. Pentru o singură secvență, 2.048 de tokenuri necesită aproximativ 0,375 GiB de memorie cache. La 8.192 de tokenuri, memoria cache necesită 1,5 GiB. Adaugă dimensiunea fișierului și obții estimări de lucru de **8,75 GiB și 9,87 GiB**, înainte de a lua în calcul bufferele de calcul, alocările de memorie și sistemul de operare. Calculul diferă pentru alte modele și formate de cache. [Configurația modelului Qwen](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/config.json)

Un PC cu 6 GiB liberi pe GPU și un worker cu 4 GiB liberi mai au împreună doar aproximativ 0,13 GiB liberi în exemplul cu contextul mai lung. Încearcă un context mai scurt sau plasează câteva straturi în memoria RAM a gazdei, apoi măsoară. Un ThinkPad W530 cu 32 GB de DDR3, un Quadro K2000M cu 2 GB și un SSD ridică o altă întrebare. Începe cu inferența pe CPU și notează viteza de procesare a promptului și viteza de generare. Verifică dacă mediul de rulare afișează placa Quadro înainte de a include vreo cantitate de VRAM în calcul. Dacă procesorul citește documentele lungi prea lent pentru o conversație, încearcă să generezi un rezumat peste noapte înainte de a adăuga laptopul ca worker RPC. [Configurația ThinkPad a unui cititor](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgwZYb8YZC2moIbSHPV4AaABAg)

{{< figure src="qwen-14b-context-memory.webp" alt="Ponderile Qwen2.5-14B și memoria cache F16 necesită aproximativ 8,75 GiB la 2.048 de tokenuri și 9,87 GiB la 8.192 de tokenuri, fără bufferele de calcul." >}}

## Pornește un chat local pe calculatorul cel mai performant

Folosește versiunea oficială llama.cpp pentru sistemul tău de operare și echipamentele tale. Alege un **fișier GGUF de mici dimensiuni, cu un model ajustat pentru a urma instrucțiuni**, a cărui licență permite modul în care vrei să îl folosești. Formatul GGUF împachetează modelul pentru mediile de execuție compatibile. După ce `llama-server` devine disponibil prin variabila PATH, încarcă fișierul local dintr-un terminal. [Documentația serverului llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Cu setările implicite, serverul ascultă pe interfața loopback. Deschide într-un browser **pe același calculator** adresa locală afișată la pornire, apoi trimite o solicitare scurtă. Oprește cu `Ctrl+C` serverul care rulează în prim-plan înainte de a testa performanța aceluiași GPU. Dacă modelul epuizează memoria disponibilă, repornește serverul cu un model mai mic sau limitează contextul la 2 048 de tokenuri cu `llama-server -m /path/to/model.gguf -c 2048`. Lasă loc în această limită atât pentru solicitare, cât și pentru răspuns.

### Conectează un al doilea calculator la llama-server

Folosește două calculatoare de încredere, cu aceeași revizie llama.cpp. Comenzile de mai jos urmează revizia proiectului original verificată la 28 noiembrie 2026. Sunt exemple din documentație. Compilează pe ambele calculatoare cu `-DGGML_RPC=ON` și cu backendul potrivit fiecăruia, de exemplu `-DGGML_CUDA=ON` pentru un GPU NVIDIA compatibil. Executabilul workerului în această revizie este `ggml-rpc-server`. În mod implicit, pune la dispoziție acceleratoarele compatibile sau, dacă nu există niciunul, un dispozitiv CPU. Folosește workerul pe CPU pentru a testa memoria RAM de sistem disponibilă. Păstrează fișierul GGUF pe gazda principală. [Ghidul de compilare și utilizare RPC pentru această revizie](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/rpc/README.md)

**Pe worker**, rulează comanda de mai jos din directorul de compilare. Verifică în jurnalul de pornire dacă serviciul ascultă pe interfața loopback și dacă numele dispozitivului și memoria liberă corespund așteptărilor. Opțiunea `-c` a workerului salvează tensorii mari în memoria cache de pe discul acestuia pentru încărcările ulterioare. Folosește un calculator de încredere, cu spațiu pentru cache.

```bash
./bin/ggml-rpc-server -c
```

**Pe gazda principală**, redirecționează un port local prin SSH. Înlocuiește `user@worker.example` cu datele tale de conectare prin SSH la worker. Lasă terminalul deschis. În acest experiment, conexiunea SSH transportă traficul prin TCP. Serviciul RPC continuă să asculte pe interfața loopback a workerului. Proiectul RPC descrie backendul ca experimental și nepotrivit pentru rețele deschise sau medii sensibile. [Redirecționarea porturilor locale prin SSH](https://man.openbsd.org/ssh.1#L)

```bash
ssh -NT -o ExitOnForwardFailure=yes \
  -L 127.0.0.1:50053:127.0.0.1:50052 user@worker.example
```

**Într-un al doilea terminal de pe gazda principală**, pornește serverul cu RPC activat, folosind același fișier GGUF pe care l-ai testat local. Aici, `-c 2048` stabilește lungimea contextului. Modul de distribuire pe straturi (layer mode) plasează porțiuni consecutive ale modelului pe dispozitivele selectate. Gazda principală pune la dispoziție interfața de chat.

```bash
llama-server -m /path/to/model.gguf -c 2048 -ngl 99 \
  --split-mode layer --rpc 127.0.0.1:50053
```

Caută în jurnalele de pornire alocări de buffere pe dispozitivul la distanță și verifică dacă memoria ocupată pe worker crește la încărcarea modelului. Trimite același prompt ca la rularea pe o singură gazdă. Dacă dispozitivul la distanță nu apare, verifică tunelul, ambele versiuni compilate și jurnalul de pornire al workerului. Dacă un worker lent primește prea multe straturi, verifică ordinea dispozitivelor și testează alte proporții cu `--tensor-split`. În mod implicit, memoria disponibilă determină cât primește fiecare dispozitiv. Compară viteza de procesare a promptului și viteza de generare după fiecare modificare. Dacă ponderile se află deja în memoria cache a workerului, eviți transferul lor la încărcare. Fiecare token generat depinde în continuare de straturile de la distanță. [Opțiunile serverului pentru dispozitive și distribuirea modelului](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/server/README.md)

### Ce se schimbă dacă preferi Ollama?

| Echipamentul sau sarcina ta | Configurația de comparat |
|---|---|
| **Două GPU-uri într-un singur calculator** | Versiunea standard a Ollama preferă un singur GPU când modelul încape și distribuie modelele mai mari pe GPU-urile disponibile pe aceeași gazdă. Rulează `ollama ps` cât timp modelul este încărcat pentru a verifica distribuția pe CPU și GPU. |
| **Două calculatoare, două cereri independente** | Rulează un model complet pe fiecare server Ollama. Direcționează conversațiile către PC și trimite sarcinile de rezumare către laptop sau folosește același model pe ambele servere pentru utilizatori simultani. Dacă configurezi un client să se conecteze la celălalt server, se schimbă gazda care răspunde. |
| **Două calculatoare, un model prea mare pentru unul singur** | Distribuirea pe mai multe GPU-uri documentată pentru versiunea standard a Ollama se limitează la un singur server. Folosește llama.cpp RPC ca să distribui un model GGUF sau evaluează un fork Ollama de la terți, cu suport pentru clustere, comparându-l cu rezultatele locale de referință. Proiectul original urmărește separat solicitarea privind inferența pe mai multe gazde. |

Diferența se vede în testele unui fork Ollama cu suport pentru clustere, realizate pe două sisteme GX10 cu câte 128 GB, conectate printr-o legătură de 200 Gb/s. GPT-OSS 120B a încăput pe un singur sistem. Cu 512 tokenuri în prompt, 128 de tokenuri generate și o lungime de context configurată la 32.768 de tokenuri, echipa care întreține forkul a măsurat **42,7 tokenuri generate/s pe o singură gazdă, 33,8 cu distribuirea pe straturi și 58,1 cu paralelism tensorial**. Încărcările la rece au durat 18, 78 și, respectiv, 86 de secunde. Un model DeepSeek de 156 GB a depășit memoria unei singure gazde și a atins 14,5 tokenuri generate/s cu straturile distribuite pe cele două sisteme. Aceste viteze după încălzire sunt medii din trei rulări, cu o altă sarcină în execuție pe primul sistem. O rețea Ethernet de acasă și GPU-urile de modele diferite trebuie testate în configurația lor. [Întrebări frecvente Ollama despre distribuirea modelelor](https://docs.ollama.com/faq) · [Solicitarea din proiectul original pentru inferență pe mai multe gazde](https://github.com/ollama/ollama/issues/4643) · [Forkul pentru clustere și condițiile de testare](https://github.com/shadoq/ollama-cluster/blob/51dce676d5f6792aa86a1c3d7bfdad9c05184e7e/docs/cluster.md)

## Măsoară separat viteza în regim interactiv și debitul la procesarea în loturi

Dacă ai deja o versiune compilată de llama.cpp și un model local în format GGUF, instrumentul de măsurare a performanței din proiect testează separat procesarea solicitării și generarea răspunsului. Înlocuiește calea exemplificativă de mai jos. Acest exemplu din documentație folosește 512 tokenuri de intrare, 128 de tokenuri de ieșire și cinci repetări. [Opțiunile llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Notează **rata de procesare a solicitării** (`pp`) și **rata de generare** (`tg`). Apoi cronometrează solicitarea reală de la trimitere până la primul token vizibil și de la trimitere până la finalizarea răspunsului. Un model care generează patru tokenuri pe secundă are nevoie de aproximativ 64 de secunde pentru a scrie un răspuns de 256 de tokenuri *după începerea generării*. O solicitare lungă sau încărcarea modelului de la zero mărește timpul de așteptare până la primul cuvânt. Pentru o coadă de sarcini procesată peste noapte, compară numărul de sarcini finalizate cu rezultate utilizabile pe oră. Chiar și un răspuns rapid trebuie generat din nou dacă include cod care nu funcționează.

### Măsoară cât așteaptă utilizatorii

Păstrează neschimbate fișierul modelului, cuantizarea, lungimea contextului, promptul și lungimea cerută a răspunsului. Rulează aceeași sarcină pe o singură gazdă, apoi prin rețea. Repetă cu un prompt nou de lungime comparabilă, astfel încât memoria cache a prompturilor să nu ascundă costul procesării unui text nou. Înregistrează separat o rulare la rece, apoi calculează mediana a cinci rulări la cald. Pentru mai mulți utilizatori, notează atât debitul total, cât și timpul de așteptare al fiecărui utilizator. [Observația unui cititor despre procesarea prompturilor](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxqQhXdpZdENMwp0EN4AaABAg)

| Măsurătoare | Cum o interpretezi |
|---|---|
| **Timpul până la primul token** | Timpul scurs de la trimiterea cererii până la primirea primei porțiuni de text prin streaming. Încărcarea la rece, așteptarea la coadă și un prompt lung prelungesc fiecare așteptarea. |
| **Tokenuri de intrare și de ieșire pe secundă** | În Ollama, pentru un prompt fără niciun token în memoria cache, împarte `prompt_eval_count` la `prompt_eval_duration`. Pentru ieșire, împarte `eval_count` la `eval_duration`. Înmulțește fiecare raport cu un miliard, deoarece duratele sunt exprimate în nanosecunde. |
| **Vârful de utilizare a memoriei și activitatea swap** | Notează valorile maxime de utilizare a memoriei RAM și VRAM pe fiecare dispozitiv, precum și activitatea swap în timpul generării. PhoneBorg a raportat un necesar de 14,5 GB, față de 15,1 GB liberi în total pe două telefoane. Când unul dintre telefoane a mutat în swap între 1 și 2,5 GB, viteza de generare a scăzut de la 2,4 la 0,26 tokenuri/s. |
| **Încărcarea la rece, reîncărcarea la cald și energia** | Notează separat timpii de încărcare, în secunde. La 1 Gb/s, transferul a 8 GiB durează aproximativ 69 de secunde chiar și la viteza nominală a legăturii, înainte de a lua în calcul traficul suplimentar al protocolului. Pentru energia consumată per sarcină finalizată, măsoară consumul la priză pentru ambele calculatoare pe durata aceleiași sarcini. |

Să presupunem că un document aduce 4.000 de tokenuri noi în prompt, iar răspunsul are 200 de tokenuri. La 100 de tokenuri de intrare/s și 10 tokenuri generate/s, citirea durează 40 de secunde, iar scrierea 20 de secunde. Dublarea vitezei de generare economisește 10 secunde. Dublarea vitezei de procesare a promptului economisește 20 de secunde. Niciuna dintre estimări nu include timpul petrecut la coadă sau încărcarea. În Ollama, `load_duration` indică durata încărcării. Măsoară în client timpul până la primul token pentru o cerere cu răspuns în streaming. [Câmpurile Ollama pentru măsurarea duratelor](https://docs.ollama.com/api/generate) · [Măsurătorile PhoneBorg în condiții de memorie limitată](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-draft-on-the-host)

## Direcționezi sarcini independente sau împarți un singur model?

{{< youtube id="HacERJp2D9o" enable="true" title="Nu arunca telefonul vechi, folosește-l în sistemul tău local de IA" >}}

**Direcționarea solicitărilor** trimite fiecare sarcină în întregime către un singur dispozitiv. De exemplu, un laptop vechi transcrie un interviu în timp ce PC-ul desktop rezumă înregistrarea anterioară. Pentru utilizatorii care folosesc chatul simultan, Open WebUI acceptă mai multe servere Ollama. Dacă identificatorii modelului coincid, Open WebUI alege un backend pentru fiecare solicitare. Folosește aceeași versiune a modelului și aceeași cuantizare pe ambele servere dacă utilizatorii se așteaptă la răspunsuri consecvente. Direcționarea crește capacitatea de a procesa sarcini simultan. Fiecare răspuns este generat la viteza backendului ales pentru solicitarea respectivă. [Conexiunile Open WebUI la Ollama](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-ollama/)

**Împărțirea pe straturi** distribuie un singur model între mai multe calculatoare. Pentru un singur răspuns, valorile intermediare trec prin rețea pe măsură ce grupuri succesive de straturi procesează fiecare token. Un nod lent sau o legătură cu latență mare prelungește așteptarea utilizatorului la fiecare transfer. **Paralelismul pe tensori** împarte operațiile din interiorul straturilor între noduri și necesită comunicare frecventă. Procesoarele cu performanțe similare și conexiunile stabile prin cablu oferă un punct de plecare mai bun pentru această arhitectură. [Backendul RPC din llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/rpc/README.md) · [Distributed Llama](https://github.com/b4rtaz/distributed-llama)

Testele de performanță ale celor două proiecte arată de ce numărul de dispozitive spune puține de unul singur. Compară rezultatele *în cadrul* fiecărui test. Proiectele au folosit modele, motoare de inferență și echipamente diferite.

| Proiect și model | Tokenuri generate pe secundă |
|---|---|
| **PhoneBorg**, Qwen3-30B-A3B-Instruct-2507, UD-Q3_K_XL, prin USB | Două telefoane: **2.57**. Cinci telefoane: **1.66**. Dispozitivele suplimentare au mărit și timpul de încărcare de la zero de la 6.6 la 10.7 minute. |
| **Distributed Llama v0.12.3**, Llama 3.2 3B Instruct Q40 pe plăci Raspberry Pi 5 cu 8 GB | O placă: **5.95**. Două: **10.33**. Patru: **13.68**. Fiecare rulare a procesat 19 tokenuri de intrare și a generat 77 de tokenuri. |

Configurația cu cinci telefoane a pus la dispoziția modelului mai multă memorie în total și a redus viteza de generare cu aproximativ 35% față de perechea mai rapidă. Patru plăci Pi identice au atins o rată de generare de aproximativ 2.3 ori mai mare decât cea a unei singure plăci. Dacă modelul încape în memoria celui mai rapid calculator, testează mai întâi o a doua sarcină independentă. Dacă modelul nu se încarcă, compară împărțirea lui între dispozitive conectate prin cablu cu rularea unui model mai mic sau mutarea unei părți a sarcinii pe CPU, pe cel mai rapid calculator. [Măsurătorile PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-one-model-across-phones) · [Măsurătorile Distributed Llama](https://github.com/b4rtaz/distributed-llama/discussions/165)

### Trei moduri de a folosi echipamentele pe care le ai de rezervă

**Un GPU mai vechi într-un al doilea PC.** Un utilizator a rulat Qwen2.5-72B-Instruct Q3_K_M folosind un RTX 3090 și un RTX 3060 pe două calculatoare conectate prin Ethernet gigabit. A raportat un consum de memorie de 20,7 GB pe RTX 3090, 10,5 GB pe RTX 3060 și aproximativ 4,3 GB în memoria RAM de sistem, precum și o viteză de 3,76 tokenuri generate/s. După începerea generării, scrierea a 200 de tokenuri durează astfel aproximativ 53 de secunde. În postarea principală, utilizatorul nu a precizat lungimea promptului sau o revizie a serverului care să permită reproducerea testului. Folosește acest caz ca exemplu de încadrare a modelului în memoria disponibilă pe echipamente diferite. [Configurația utilizatorului cu RTX 3090 și RTX 3060](https://www.reddit.com/r/LocalLLaMA/comments/1rml1x2/running_a_72b_model_across_two_machines_with/)

Un model de tip amestec de experți (MoE) oferă o altă variantă de distribuire pe care o poți testa. Păstrează mecanismul de atenție și memoria sa cache pe gazda mai rapidă. Dacă versiunea compilată permite plasarea tensorilor pe dispozitive alese, testează mutarea ponderilor unor experți pe workerul mai lent. Folosește aceleași prompturi și notează atât viteza de procesare a promptului, cât și viteza de generare. Sugestia nu a fost însoțită de măsurători ale vreunui câștig de viteză sau de o repartizare verificată a tensorilor pentru un anumit fișier GGUF. [Discuția despre distribuirea experților](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxFVFtBn78UzURVopd4AaABAg)

**Un telefon ca worker pentru model.** Versiunea PrivateLM cu suport pentru clustere folosește un coordonator Android și conectează telefoane sau tablete compatibile ca workeri. Dezvoltatorul raportează aproximativ 4–5 tokenuri/s pentru un model de 26B distribuit pe patru dispozitive. Memoria RAM a telefonului, limitele aplicației și cuantizarea aleasă determină ce încape. Pentru un telefon cu doar 1 GB de RAM, începe prin a măsura separat o sarcină vocală sau una care folosește camera. Un utilizator a raportat că sarcinile respective ocupau deja aproape toată memoria disponibilă. [Versiunea PrivateLM cu suport pentru clustere](https://github.com/orailnoor/cross-platform-llm-client/releases/tag/1.0.7-cluster) · [Relatarea utilizatorului unui telefon cu puțină memorie](https://www.youtube.com/watch?v=HacERJp2D9o&lc=Ugy7u4VW2ByjXSTon5t4AaABAg)

Pentru a încerca această configurație pe două telefoane Android, urmează [ghidul PrivateLM pentru asociere, încărcare și verificarea părții alocate fiecărui telefon](/articles/run-one-llm-on-two-android-phones/).

**Un telefon pentru procesarea mai rapidă a prompturilor.** Forkul specializat Backburner a conectat un Mac cu M4 Pro și 24 GB de memorie la un iPhone 17 Pro Max prin USB-C la 10 Gb/s. Cu un context salvat de 16.000 de tokenuri, echipa proiectului a măsurat 18,8 secunde pentru ca Mac-ul să proceseze o completare de 2.000 de tokenuri și 13,1 secunde cu telefonul conectat. Într-un test separat de generare, la un context de 27.000–33.000 de tokenuri, vitezele au fost de 25,0 și 25,1 tokenuri/s. Când revizuiești un document lung, avantajul este că aștepți mai puțin până apare primul cuvânt. [Condițiile și rezultatele testelor Backburner](https://github.com/StayLameBro/backburner#results)

## Păstrează accesul privat și calculează consumul de energie la priză

**Verifică cine are acces la fiecare serviciu.** În mod implicit, Ollama ascultă pe adresa loopback, iar API-ul său local nu cere autentificare. Pe Linux, verifică socketurile care ascultă cu `ss -ltnp`. Pentru acces din afara locuinței, oferă acces printr-un VPN privat la o interfață care cere autentificare și restricționează accesul la backendurile care rulează modelele. Ține nodurile experimentale llama.cpp RPC departe de rețelele deschise și de datele sensibile. Verifică modelul selectat, recurgerea automată la servicii cloud, extensiile și jurnalele înainte de a trimite documente private. [Setările de rețea implicite ale Ollama](https://docs.ollama.com/faq) · [Autentificarea pentru API-ul Ollama](https://docs.ollama.com/api/authentication) · [Listă de verificare pentru confidențialitatea în AI locală](/articles/local-ai-privacy-boundary/)

**Încearcă telefonul ca dispozitiv client.** Configurează pe calculatorul gazdă o interfață HTTPS cu autentificare și lasă serverul modelului să asculte pe interfața loopback. Conectează telefonul la rețeaua ta privată, deschide interfața în browser, autentifică-te și selectează același model local. Trimite o solicitare inofensivă, cum ar fi „Numește trei arbori”. Verifică dacă solicitarea apare în jurnalul calculatorului gazdă și dacă răspunsul apare pe telefon. [Configurarea accesului privat la un server AI local (în engleză)](https://simeononsecurity.com/local-ai-secure-server-course/04-secure-server/)

**Măsoară la priză puterea absorbită în repaus și în sarcină.** La un tarif orientativ de $0.115/kWh, energia electrică pentru un calculator de 20 W care funcționează permanent costă aproximativ **$20.15 pe an**. Un sistem care absoarbe în medie 4 W la priză și generează 4.5 tokenuri pe secundă ar avea nevoie de aproximativ **62 de ore și $0.03** pentru a genera un milion de tokenuri de ieșire. Exemplul presupune generare continuă și exclude încărcarea modelului și timpul de repaus. Dacă sistemul rămâne pornit pentru câteva solicitări pe seară, consumul în repaus contează mai mult decât un cost mic pe token.

Pe un telefon scos din uz, testează o sarcină de durată cu ecranul stins. Când memoria disponibilă scade, Android eliberează memorie prin oprirea proceselor cu prioritate mai mică. Dacă un nod de lucru se oprește în mijlocul sarcinii, un rezultat bun într-un test scurt devine mai puțin relevant. [Gestionarea memoriei în Android](https://developer.android.com/topic/performance/memory-management)

Starea bateriei influențează și durata de funcționare fără întreruperi. Dacă bateria s-a umflat sau ecranul începe să se desprindă, apelează la service-ul producătorului sau reciclează dispozitivul în mod responsabil. Google Research a descris un **proiect-pilot cu 20 de telefoane**, pentru notarea lucrărilor studenților, precum și o instalație planificată la UC San Diego, cu 2 000 de telefoane. Pentru utilizarea în centrul de date, cercetătorii au folosit plăcile de bază extrase din telefoane și au îndepărtat bateriile. Proiectul-pilot de notare oferă date despre reutilizarea componentelor. Rezultatele spun puține despre viteza unui model lingvistic pe un telefon intact. [Proiectul Google Research de reutilizare a telefoanelor scoase din uz](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/) · [Recomandările Google în cazul unei baterii umflate](https://support.google.com/pixelphone/answer/15738128?hl=en)

**Păstrează dispozitivul suplimentar dacă modelul încape acum în memorie, dacă termini mai repede două sarcini sau dacă dispozitivul mai mic preia sarcinile ușoare în timp ce calculatorul mai mare rămâne în modul de repaus.** Înainte și după schimbare, notează aceeași solicitare, lungimea răspunsului și valoarea afișată de contor. Aceste trei verificări îți arată dacă următoarea îmbunătățire utilă înseamnă un cablu, mai multă memorie sau dacă echipamentul actual este deja suficient.

## Referințe

- [RepoChad, „Nu arunca telefonul vechi, adaugă-l la sistemul tău AI local” (YouTube)](https://www.youtube.com/watch?v=HacERJp2D9o)
- [Metodologia și rezultatele testelor de performanță PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md)
- [Testul Distributed Llama cu una, două și patru plăci](https://github.com/b4rtaz/distributed-llama/discussions/165)
- [Documentația testelor de performanță llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
- [Google Research, „O platformă de calcul cu emisii reduse de carbon, construită din telefoane scoase din uz”](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/)
