---
title: "Teste de performanță NVIDIA RTX PRO Blackwell pentru IA locală: de la 16 la 96 GB"
date: 2026-11-29
lastmod: 2026-11-29
toc: true
draft: false
description: "Compară cinci GPU-uri RTX PRO Blackwell în conversații rulate local, generare video și execuția simultană a agenților de programare. Vezi când contează cei 24, 32, 48 și 96 GB de VRAM."
genre: ["Hardware pentru IA", "IA locală"]
tags: ["NVIDIA RTX PRO Blackwell", "Teste de performanță GPU", "VRAM", "agenți de programare", "generare video", "timp până la primul token", "Qwen", "vLLM"]
cover: "/img/cover/rtx-pro-blackwell-local-ai-benchmarks.webp"
coverAlt: "Comparație între cinci plăci RTX PRO Blackwell după capacitatea memoriei, de la 16 GB pe 2000 la 96 GB pe 6000."
coverCaption: ""
---

Pentru o stație de lucru pe care aș rula conversații locale și generare video, m-aș opri la **RTX PRO 4500 cu 32 GB**. Placa de 24 GB a rulat deja un model cu 27 de miliarde de parametri la precizie de 4 biți. Pe placa de 32 GB a încăput versiunea pe 8 biți și s-au finalizat toate cele nouă sarcini video. După trecerea la 48 GB, niciun model suplimentar din cele opt testate nu a încăput în întregime în memoria GPU, dar a crescut numărul de agenți de programare care rulează simultan de la **nouă la 16**. [Testele de performanță ale lui Alex Ziskind](#references)

Alegerea plăcii depinde de ce trebuie să încapă simultan în memorie. Pentru un singur utilizator, dimensionează placa după model sau după cea mai solicitantă randare. Pentru un server partajat, rezervă memorie atât pentru conversații, cât și pentru ponderi. Un server care rulează un model folosește o singură copie a ponderilor pentru toți utilizatorii. Fiecare conversație activă are totuși nevoie de memorie pentru propriul prompt și propriul răspuns.

## De câtă memorie are nevoie un agent de programare?

Un agent de programare citește fișiere, apelează instrumente și folosește rezultatele în schimburile ulterioare. Fiecare sesiune deschisă păstrează starea conversației în memoria GPU. Testul **Agent Headroom** a reluat o sesiune de programare înregistrată, inclusiv apelurile la instrumente, folosind același model 9B pe cinci plăci. Fiecărui agent i s-a alocat spațiu pentru până la 64.000 de tokenuri de context. Un agent a fost numărat numai dacă a finalizat fiecare schimb. [Testul agenților de programare](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

De la placa cu cea mai mică memorie la cea cu cea mai mare, o capacitate totală de șase ori mai mare a permis rularea unui **număr de agenți de 19 ori mai mare**. Fiecare placă a găzduit o singură copie a modelului. Memoria disponibilă peste acest necesar fix a permis deschiderea mai multor sesiuni. Sesiunile au continuat să împartă resursele de calcul și lățimea de bandă a memoriei. La nivelurile de încărcare testate pentru cele două plăci, un agent de pe 4500 a generat text mai repede decât unul de pe 6000, dar 6000 a deservit simultan cu 29 mai mulți agenți.

| Model RTX PRO și VRAM | Agenți care au finalizat fiecare schimb | Viteză de generare per agent la sarcina respectivă |
|---|---:|---:|
| **2000 · 16 GB** | 2 | Neraportată |
| **4000 · 24 GB** | 5 | Neraportată |
| **4500 · 32 GB** | 9 | Aproximativ 61 tokenuri/s |
| **5000 · 48 GB** | 16 | Neraportată |
| **6000 Max-Q · 96 GB** | 38 | Aproximativ 19 tokenuri/s |

{{< figure src="agent-capacity.webp" alt="Numărul agenților care au rulat simultan și au finalizat toate schimburile crește de la 2 la 5, 9, 16 și 38 pe cele cinci plăci RTX PRO." caption="Sesiuni finalizate cu un singur model 9B partajat și o fereastră de context de 64K per agent." >}}

## De ce utilizatorii așteaptă chiar dacă modelul este deja încărcat

**Timpul până la primul token** măsoară cât aștepți de la trimiterea unei cereri până la primirea primei părți a răspunsului. În testul cu 64 de cereri simultane către vLLM, fiecare utilizator a trimis 1.024 de tokenuri și a cerut 256 în răspuns. Cu Gemma 4 31B, timpul până la primul token a scăzut de la **29 de secunde pe 5000 cu 48 GB la 2,3 secunde pe 6000 cu 96 GB**. Pentru o echipă care așteaptă în terminal, aceste 26,7 secunde contează mai mult decât viteza cu care sosește restul unui răspuns scurt. [Testul pe server partajat](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

Placa de 32 GB ilustrează formarea cozii de așteptare cu un alt model. După încărcarea modelului 27B, pe 4500 mai era loc pentru aproximativ **65.000 de tokenuri** în memoria cache cheie-valoare (KV). Aceasta stochează cheile și valorile tokenurilor anterioare, astfel încât modelul să nu le recalculeze la fiecare pas. Dacă toate cele 64 de cereri ar ajunge simultan la lungimea maximă, ar însuma **81.920 de tokenuri**, adică 64 × (1.024 + 256). Numai prompturile însumau 65.536 de tokenuri, deja aproape de capacitatea estimată și rotunjită a cache-ului. Timpul până la primul token a ajuns la **24,2 secunde**. Gradul de ocupare a cache-ului explică în parte întârzierea, însă plăcile diferă și ca putere de calcul și lățime de bandă. Folosește acești timpi ca exemple pentru sarcinile respective. Testul nu precizează statistica exactă folosită pentru latență, numărul de rulări sau setările cache-ului. [Explicația vLLM despre memoria cache KV](https://docs.vllm.ai/en/latest/design/paged_attention/)

Pentru o comparație directă, tabelul și graficul de mai jos folosesc **Gemma 4 31B** pe ambele plăci.

| Model RTX PRO și VRAM | Timp până la primul token la 64 de cereri |
|---|---:|
| **5000 · 48 GB** | 29 de secunde |
| **6000 Max-Q · 96 GB** | 2,3 secunde |

{{< figure src="first-token-wait.webp" alt="Timpul până la primul token cu Gemma 4 31B la 64 de cereri este de 29 de secunde pe PRO 5000 și de 2,3 secunde pe PRO 6000." caption="Ambele plăci au rulat același model cu aceleași lungimi ale cererilor. Barele mai scurte indică timpi de așteptare mai mici." >}}

## Când contează 24 GB sau 32 GB pentru o singură sarcină

Pentru conversații interactive, verifică mai întâi dacă modelul **încape integral în memoria GPU**. Toate cele cinci plăci au fost testate pe aceeași stație de lucru Dell Precision cu procesor Xeon și 128 GB de RAM. Placa de 96 GB a fost RTX PRO 6000 Blackwell Max-Q Workstation Edition. Rularea modelului Qwen 27B la 4 biți a necesitat aproximativ 16,6 GB. Pe RTX PRO 2000 cu 16 GB, procesorul a preluat o parte din calcule. Pe RTX PRO 4000 cu 24 GB, modelul a încăput integral. Viteza de generare a crescut de la **12,9 la 32,3 tokenuri pe secundă**, adică de aproximativ 2,5 ori. Placa de 96 GB a atins aproximativ 80 de tokenuri pe secundă în aceeași sarcină de conversație. [Testul cu un singur utilizator](https://www.youtube.com/watch?v=TX-9duOkdIg&t=193s)

| Model RTX PRO și VRAM | Unde a rulat modelul pe 4 biți | Viteza de generare a modelului Qwen 27B |
|---|---|---:|
| **2000 · 16 GB** | GPU și CPU | 12,9 tokenuri/s |
| **4000 · 24 GB** | Doar GPU | 32,3 tokenuri/s |
| **6000 Max-Q · 96 GB** | Doar GPU | Aproximativ 80 de tokenuri/s |

{{< figure src="chat-output.webp" alt="Cu un singur utilizator, Qwen 27B atinge 12,9, 32,3 și aproximativ 80 de tokenuri pe secundă pe trei GPU-uri RTX PRO." caption="O singură sesiune de conversație la precizie de 4 biți. Placa de 16 GB a avut nevoie și de CPU." >}}

### Ce câștigi dacă treci de la 32 GB la 48 GB?

În comparația cu **llama.cpp**, pe ambele plăci au încăput aceleași șase dintre cele opt modele testate. Placa 5000 cu 48 GB a fost mai rapidă atât la procesarea promptului, cât și la generarea răspunsului. Testul nu precizează ce model stă la baza fiecărui procent. Următorul model din setul de test necesita aproximativ 60 GB. O sarcină ipotetică de 40 GB ar avantaja clar placa de 48 GB prin capacitatea sa de memorie. Pentru detalii despre precizie și context, consultă [ghidul hardware pentru Qwen pe 32 GB](/articles/32gb-vram-qwen-27b-hardware-guide/).

| Etapa de inferență | Creșterea vitezei pe 5000 față de 4500 |
|---|---:|
| **Procesarea promptului** | Aproximativ 30% |
| **Generarea răspunsului** | Aproximativ 44% |

{{< figure src="phase-speed.webp" alt="PRO 5000 cu 48 GB procesează prompturile cu aproximativ 30% mai repede și generează răspunsurile cu aproximativ 44% mai repede decât PRO 4500 cu 32 GB." caption="Fiecare procent compară aceeași etapă pe cele două plăci. O creștere de 44% a vitezei de generare nu scurtează sarcina cu 44%." >}}

### Ce placă finalizează toate cele nouă clipuri video?

La generarea video, criteriul de reușită e mai clar. Testul cu **LTX 2.5** în ComfyUI a combinat trei rezoluții cu durate de 5, 10 și 20 de secunde. Un clip a fost numărat numai dacă întreaga sarcină a rulat pe placă. Inițial, placa de 16 GB a generat un clip la 720p prin transferul continuu de date din memoria RAM a sistemului. Dezactivarea acestui mecanism a scos la iveală limita de memorie. [Testul de generare video](https://www.youtube.com/watch?v=TX-9duOkdIg&t=341s)

| RTX PRO Blackwell | Clipuri finalizate exclusiv pe GPU | Rezultat |
|---|---:|---|
| **2000 · 16 GB** | 0 din 9 | Chiar și cea mai mică sarcină a depășit memoria disponibilă pe GPU. |
| **4000 · 24 GB** | 6 din 9 | Trei sarcini au depășit în continuare limita. |
| **4500 · 32 GB** | 9 din 9 | Generarea unui clip de 20 de secunde la 1080p a durat aproape nouă minute. |

{{< figure src="gpu-only-clips.webp" alt="Din nouă sarcini video, PRO 2000 a finalizat zero exclusiv pe GPU, 4000 a finalizat șase, iar 4500 a finalizat nouă." caption="Trei rezoluții și trei durate în ComfyUI. Un clip a fost numărat numai dacă generarea a rulat integral pe GPU." >}}

Dacă produci frecvent clipuri de 20 de secunde, folosește unul dintre ele pentru a testa placa înainte de cumpărare. Durata de nouă minute se referă la un singur clip. Numărul de clipuri finalizate arată ce plăci au terminat întregul set, însă testul nu oferă timpi pentru celelalte combinații de rezoluție și durată.

{{< youtube id="TX-9duOkdIg" enable="true" uploadDate="2026-11-28T08:53:46-08:00" title="5 NVIDIA GPUs… Where I’d Stop Spending" >}}

## Câtă energie consumă o sarcină finalizată?

Indicatorul **tokenuri pe joule** măsoară cât text generează un GPU cu o anumită cantitate de energie. În testul de conversație cu modelul 9B și un singur utilizator, cele patru plăci mai mici au generat **între 76 și 79 de tokenuri pe joule**, față de **51** pe 6000. La aceste valori, generarea a 1.000 de tokenuri consumă aproximativ **13 jouli** pe plăcile mai mici și **20 de jouli** pe 6000. Cifrele reflectă energia consumată de placa grafică, măsurată cu NVIDIA SMI. Un contor la priză ar include și consumul procesorului și al ventilatoarelor, precum și pierderile sursei de alimentare. [Testul de eficiență energetică](https://www.youtube.com/watch?v=TX-9duOkdIg&t=777s) · [Definițiile NVIDIA pentru puterea plăcii grafice](https://docs.nvidia.com/deploy/nvidia-smi/index.html)

La sarcina cu 64 de utilizatori, cele patru plăci mai mici au generat aproximativ 15 tokenuri pe joule, față de aproximativ 10 pe 6000. Placa 4500 a avut cel mai mic consum de energie la nivelul plăcii grafice dintre valorile raportate per imagine sau clip finalizat. Placa 2000 nu a finalizat niciun clip exclusiv pe GPU, așa că o comparație în jouli între toate cele cinci plăci pentru același clip generat exclusiv pe GPU ar fi înșelătoare.

| Eficiența energetică a plăcii grafice | De la RTX PRO 2000 la 5000 | RTX PRO 6000 Max-Q |
|---|---:|---:|
| **Conversație cu modelul 9B și un singur utilizator** | 76–79 tokenuri/J | 51 de tokenuri/J |
| **Deservirea a 64 de utilizatori** | Aproximativ 15 tokenuri/J | Aproximativ 10 tokenuri/J |

{{< figure src="energy-efficiency.webp" alt="Eficiența energetică a plăcilor grafice în conversații cu un singur utilizator și la deservirea a 64 de utilizatori, măsurată în tokenuri generate pe joule pentru fiecare grup de plăci." caption="Valorile mai mari indică mai mult text generat per joule consumat de placa grafică. Intervalul 76–79 acoperă cele patru plăci mai mici." >}}

Pentru un serviciu partajat, judecă energia consumată per răspuns în funcție de cât sunt dispuși să aștepte utilizatorii. Un clip care se finalizează peste noapte și un asistent de programare care blochează lucrul în editor au termene diferite.

## Ce mai rezultă din măsurători?

**Estimarea pentru două plăci de 48 GB este de 32 de sesiuni cu agenți. O singură placă de 96 GB a finalizat 38.** Presupunem că fiecare 5000 rulează o copie proprie a modelului 9B și că cererile se împart egal între cele două plăci. Dublând cele 16 sesiuni măsurate, obținem o estimare de 32 de sesiuni finalizate pe cele două plăci. Placa 6000 a finalizat singură 38, cu șase mai multe, adică aproximativ 19% peste estimare. Sesiunea înregistrată a fost reluată numai pe configurații cu o singură placă. O pereche de plăci pe care rulează un singur model împărțit între ele reprezintă o configurație diferită.

| Configurație pentru reluarea sesiunii cu modelul 9B | Sesiuni | Baza rezultatului |
|---|---:|---|
| **O placă 5000 cu 48 GB** | 16 | Măsurare |
| **Două plăci 5000 cu 48 GB** | 32 | Estimare, 16 per copie independentă a modelului |
| **O placă 6000 Max-Q cu 96 GB** | 38 | Măsurare |

{{< figure src="agent-deployment-options.webp" alt="Pe o placă de 48 GB au terminat 16 agenți, iar pe o placă de 96 GB au terminat 38. Estimarea pentru două plăci independente de 48 GB este de 32 de agenți." caption="Bara hașurată reprezintă o estimare. Pentru configurația cu două plăci, timpii de așteptare în coadă, puterea consumată și viteza per agent trebuie încă măsurate." >}}

**O viteză de generare cu 44% mai mare îți economisește mai puțin de 44% din timp.** Presupunem că pe 4500 o sarcină durează 50 de secunde pentru procesarea promptului și 50 de secunde pentru generarea răspunsului. Dacă ambele creșteri măsurate ale vitezei, de 30% și 44%, se aplică modelului tău, aceeași sarcină durează aproximativ **73 de secunde** pe 5000 (50 ÷ 1,30 pentru prompt plus 50 ÷ 1,44 pentru răspuns). Economia este de aproximativ 27 de secunde, fără a pune la socoteală așteptarea în coadă sau încărcarea modelului. Cronometrează ambele etape ale sarcinii tale înainte de a evalua costul trecerii la placa mai performantă.

**Pentru aceste sarcini de generare de text, ia în calcul un consum de energie per token cu aproximativ jumătate mai mare pe 6000.** Energia per token este inversul numărului de tokenuri pe joule. Pentru un răspuns de aceeași lungime generat cu modelul 9B, raportul dintre 76–79 și 51 indică un **consum de energie al plăcii grafice cu 49–55% mai mare** pe 6000. Cifrele pentru 64 de utilizatori dau o estimare similară, 15 ÷ 10, adică aproximativ **50% în plus**. Un timp mai scurt până la primul token contează în continuare pentru o echipă cu multe cereri. Calculul nu include costul electricității sau orele de inactivitate.

## Ce placă RTX PRO aș alege?

Pentru **o singură sesiune de conversație cu un model 27B la precizie de 4 biți**, aș alege 4000 cu 24 GB. Pentru **conversații la 8 biți și întregul set de sarcini video**, aș alege 4500 cu 32 GB. Placa 5000 cu 48 GB are sens când o anumită sarcină depășește limita de 32 GB sau când între zece și 16 agenți trebuie să finalizeze simultan reluarea sesiunii folosite în test. În acest grup, placa 6000 cu 96 GB și-a justificat alegerea în testul Gemma cu 64 de utilizatori și pentru modele prea mari ca să încapă în 48 GB.

Înainte să cumperi, notează lungimea în tokenuri a celui mai lung prompt, numărul maxim de sesiuni simultane și câte secunde sunt dispuși utilizatorii să aștepte până apare primul text. Reprodu aceste condiții cu modelul și precizia pe care vrei să le folosești. Pentru video, include cel mai lung clip și verifică dacă motorul de randare a folosit memoria RAM a sistemului. Păstrează același fișier de model, aceeași versiune a mediului de rulare și aceeași precizie a cache-ului la fiecare repetare. Comparația celor cinci plăci nu oferă aceste detalii și nici variația de la o rulare la alta. Alege placa cu cea mai mică memorie care îți respectă termenul.

### Modelele de GPU testate, pe Amazon

Verifică în pagina produsului capacitatea VRAM și ediția, mai ales pentru **5000 cu 48 GB** și **6000 Max-Q**. Ca afiliat Amazon, câștig comisioane din achizițiile eligibile.

| RTX PRO Blackwell | Pagina produsului pe Amazon SUA |
|---|---|
| **2000** | [RTX PRO 2000, 16 GB](https://www.amazon.com/dp/B0GLHTR212?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4000** | [RTX PRO 4000, 24 GB](https://www.amazon.com/dp/B0GLJYHH7W?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4500** | [RTX PRO 4500, 32 GB](https://www.amazon.com/dp/B0FJQHCPPS?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **5000** | [RTX PRO 5000, 48 GB](https://www.amazon.com/dp/B0GLHLSYPC?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **6000 Max-Q** | [RTX PRO 6000 Max-Q Workstation Edition, 96 GB](https://www.amazon.com/dp/B0FPZMMB23?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |

## Referințe {#references}

- [Alex Ziskind, *5 NVIDIA GPUs… Where I’d Stop Spending*](https://www.youtube.com/watch?v=TX-9duOkdIg). Publicat la 28 noiembrie 2026. Configurația stației de lucru, sarcinile testate și măsurătorile folosite în tabele și grafice. PNY a furnizat echipamentele pentru comparație.
- [Specificațiile GPU-urilor NVIDIA RTX PRO pentru sisteme desktop](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/). Gama de produse și capacitățile de memorie.
- [vLLM, *Paged Attention*](https://docs.vllm.ai/en/latest/design/paged_attention/). Cum organizează mecanismul de atenție cheile și valorile în memoria GPU.
- [NVIDIA System Management Interface](https://docs.nvidia.com/deploy/nvidia-smi/index.html). Definițiile valorilor raportate pentru puterea consumată de placa grafică.
