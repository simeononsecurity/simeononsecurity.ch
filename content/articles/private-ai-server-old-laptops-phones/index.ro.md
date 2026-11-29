---
title: "Ce laptopuri, PC-uri și telefoane vechi merită folosite pentru AI în regim privat?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Măsoară performanța unui calculator vechi, decide când să direcționezi sarcinile AI și când să le împarți între dispozitive, apoi verifică protecția datelor, starea bateriei și costul energiei înainte de a porni un server acasă."
genre: ["AI locală", "Laborator IT la domiciliu"]
tags: ["inferență locală", "reutilizarea echipamentelor", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Un telefon trimite o solicitare de chat către un PC desktop, în timp ce un laptop se ocupă separat de o transcriere."
coverCaption: ""
---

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

## Pornește un chat local pe calculatorul cel mai performant

Folosește versiunea oficială llama.cpp pentru sistemul tău de operare și echipamentele tale. Alege un **fișier GGUF de mici dimensiuni, cu un model ajustat pentru a urma instrucțiuni**, a cărui licență permite modul în care vrei să îl folosești. Formatul GGUF împachetează modelul pentru mediile de execuție compatibile. După ce `llama-server` devine disponibil prin variabila PATH, încarcă fișierul local dintr-un terminal. [Documentația serverului llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Cu setările implicite, serverul ascultă pe interfața loopback. Deschide într-un browser **pe același calculator** adresa locală afișată la pornire, apoi trimite o solicitare scurtă. Oprește cu `Ctrl+C` serverul care rulează în prim-plan înainte de a testa performanța aceluiași GPU. Dacă modelul epuizează memoria disponibilă, repornește serverul cu un model mai mic sau limitează contextul la 2 048 de tokenuri cu `llama-server -m /path/to/model.gguf -c 2048`. Lasă loc în această limită atât pentru solicitare, cât și pentru răspuns.

## Măsoară separat viteza în regim interactiv și debitul la procesarea în loturi

Dacă ai deja o versiune compilată de llama.cpp și un model local în format GGUF, instrumentul de măsurare a performanței din proiect testează separat procesarea solicitării și generarea răspunsului. Înlocuiește calea exemplificativă de mai jos. Acest exemplu din documentație folosește 512 tokenuri de intrare, 128 de tokenuri de ieșire și cinci repetări. [Opțiunile llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Notează **rata de procesare a solicitării** (`pp`) și **rata de generare** (`tg`). Apoi cronometrează solicitarea reală de la trimitere până la primul token vizibil și de la trimitere până la finalizarea răspunsului. Un model care generează patru tokenuri pe secundă are nevoie de aproximativ 64 de secunde pentru a scrie un răspuns de 256 de tokenuri *după începerea generării*. O solicitare lungă sau încărcarea modelului de la zero mărește timpul de așteptare până la primul cuvânt. Pentru o coadă de sarcini procesată peste noapte, compară numărul de sarcini finalizate cu rezultate utilizabile pe oră. Chiar și un răspuns rapid trebuie generat din nou dacă include cod care nu funcționează.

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
