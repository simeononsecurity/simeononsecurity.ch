---
title: "Cum să minezi NEB pe Linux cu un GPU NVIDIA și Suprnova"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Configurează un portofel NEB, verifică Suprminer, conectează un GPU NVIDIA la Suprnova prin TLS și urmărește prima contribuție acceptată până la plată."
genre: ["Minare cu GPU", "Linux"]
tags: ["Minare NEB", "Neural Engine Byte", "Suprminer", "Suprnova", "RTX 3070", "Plăți din pool"]
cover: "/img/cover/neb-gpu-pool-payout.webp"
coverAlt: "Trei etape ale minării NEB în pool, de la contribuția unui GPU până la creditarea în pool și plata în portofel."
coverCaption: ""
---

**Pentru a mina Neural Engine Byte (NEB) pe Linux, furnizează programului Suprminer adresa ta publică de primire NEB și conectează-te la portul TLS 7806 al Suprnova pentru minare în pool.** Primul indiciu util este o contribuție marcată ca acceptată în programul de minare. Al doilea este apariția unui worker la aceeași adresă în pool. Trei plăci GeForce RTX 3070 au trecut ambele verificări în testul nostru din noiembrie 2026. [Ghid de configurare Suprnova](https://neb.suprnova.cc/StartMining.html)

## Idei principale

- Furnizează poolului doar **adresa ta publică de primire**. Păstrează fișierul criptat al portofelului și parola pe un calculator de încredere.
- Verifică dacă **fiecare GPU selectat are o contribuție acceptată** și dacă numele workerului apare pe Suprnova.
- Urmărește recompensele **de la starea neconfirmată până când devin eligibile pentru plată**, înainte de a le lua în calcul ca monede disponibile pentru cheltuire.

## Înainte să începi

- **Echipament și timp.** Acest ghid folosește Linux pe x86-64 și o placă NVIDIA RTX 3070. Versiunea de Suprminer folosită în ghid acceptă seria GTX 16 și seriile RTX de la 20 la 50 și recomandă driverul NVIDIA 610 sau o versiune mai nouă. Rezervă aproximativ 15 până la 30 de minute pentru configurare dacă driverul funcționează, plus timpul necesar pentru contribuții și plată. Ai nevoie de acces la un shell și la directoare în care ai drept de scriere. Rulează programul de minare ca utilizator obișnuit.
- **Portofel și software.** Proiectul NEB furnizează portofelul. Suprnova distribuie separat Suprminer. Păstrează cele două pachete în directoare diferite pentru a ține separat fișierele cu sumele de control. [Versiunea publicată a portofelului NEB](https://github.com/SilasEigen/neb/releases/tag/v1.0.11) · [Versiunea testată a Suprminer](https://github.com/ocminer/suprminer/releases/tag/v1.9.63)
- **Selectarea plăcilor.** Rulează `nvidia-smi -L` și notează UUID-ul fiecărui GPU rezervat pentru acest test. Oprește mai întâi celelalte sarcini care rulează pe plăcile respective. Exemplul de comenzi shell de mai jos folosește un singur GPU. Poolul acceptă mai multe GPU-uri sub același worker. [Ghidul Suprminer pentru NEB](https://github.com/ocminer/suprminer/blob/v1.9.63/docs/NEB_RELEASE_GUIDE.md)

## 1. Creează un portofel și salvează adresa de primire

Pe un calculator de încredere, descarcă **pachetul portofelului NEB 1.0.11** pentru sistemul tău de operare. Pentru pachetul Linux, versiunea publicată include o cheie de semnare, o listă semnată cu sumele de control și o semnătură a arhivei. Compară amprenta cheii cu cea din instrucțiunile de publicare ale proiectului, verifică semnătura și arhiva, apoi extrage conținutul pachetului. Portofelul și programul de minare pot rula pe calculatoare diferite. [Versiunea portofelului și instrucțiuni de verificare](https://github.com/SilasEigen/neb/blob/v1.0.11/README.md#releases)

Versiunea publicată a portofelului pentru Linux pe x86-64 necesită **glibc 2.34 sau o versiune mai nouă**. Verifică versiunea cu `getconf GNU_LIBC_VERSION` pe calculatorul pe care vei folosi portofelul. Pentru Linux pe x86-64, pune în același director arhiva și fișierele `.sig` și `release-key.asc` aferente din [versiunea NEB 1.0.11](https://github.com/SilasEigen/neb/releases/tag/v1.0.11). Afișează mai întâi cheia.

```bash
gpg --show-keys --with-fingerprint release-key.asc
```

Compară amprenta cu **EBF3 A9A0 37BC D121 0464 2A30 D7FC 5241 9E25 BBC4** din instrucțiunile de publicare ale proiectului. Continuă numai dacă amprentele coincid. Comenzile de mai jos verifică semnătura detașată a arhivei înainte de extragere.

```bash
wallet_archive=neb-1.0.11-linux-x86_64.tar.gz
gpg --import release-key.asc &&
  gpg --verify "$wallet_archive.sig" "$wallet_archive" &&
  tar -xzf "$wallet_archive"
```

Din directorul extras care conține `neb-wallet`, folosește un nume de fișier nou pentru portofel. Documentația proiectului prezintă comenzile de mai jos. Sari peste etapa de creare dacă ai deja un portofel pentru rețeaua principală NEB.

```bash
umask 077
./neb-wallet --wallet wallet.txt new
./neb-wallet --wallet wallet.txt address
```

**Fă o copie de rezervă a fișierului criptat al portofelului și a parolei.** Copiază pe sistemul de minare doar adresa publică ce începe cu `neb1`. Suprnova folosește adresa drept cont. Parola de minare `x` din exemplul de mai jos este o valoare generică pentru pool. [Documentația portofelului NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/README.md) · [Configurarea Suprnova](https://neb.suprnova.cc/StartMining.html)

## 2. Verifică Suprminer și setul de date

Într-un director gol de pe sistemul de minare, descarcă `suprminer-1.9.63-linux-x86_64.tar.gz` de pe [pagina de descărcare Suprminer v1.9.63](https://github.com/ocminer/suprminer/releases/tag/v1.9.63). Valoarea hash de mai jos este valabilă **doar pentru acest pachet Linux destinat plăcilor NVIDIA**. Dacă verificarea eșuează, oprește-te înainte de extragere. Pentru altă versiune, obține valoarea hash a fișierului exact pe care îl descarci. [Metadatele versiunii Suprminer v1.9.63](https://api.github.com/repos/ocminer/suprminer/releases/tags/v1.9.63)

```bash
archive=suprminer-1.9.63-linux-x86_64.tar.gz
printf '%s  %s\n' \
  b22c8c879953ce95fd938d73321cb52952f259dcd018fc7a5ed37f8d280cd951 \
  "$archive" | sha256sum --check --strict - &&
  tar -xzf "$archive" &&
  cd suprminer-1.9.63
```

Setează UUID-ul GPU-ului pe baza rezultatului comenzii `nvidia-smi -L`. La prima utilizare, Suprminer v1.9.63 descarcă și verifică `neb-datasets.bin`. Pentru o instalare fără conexiune la internet, copiază **setul de date de 16 087 037 de octeți al rețelei principale** în directorul care conține executabilul sau specifică `--neb-dataset /path/to/neb-datasets.bin`. Autotestul compară rezultatele GPU-ului cu cele de referință ale procesorului pentru ambele tipuri de sarcini, apoi se încheie. [Versiunea publicată a setului de date](https://github.com/SilasEigen/neb/releases/tag/v1.0.1) · [Autotestul programului de minare și opțiunile de instalare fără internet](https://github.com/ocminer/suprminer/blob/v1.9.63/docs/NEB_RELEASE_GUIDE.md)

```bash
export CUDA_VISIBLE_DEVICES='GPU-REPLACE-WITH-YOUR-UUID'
./suprminer-neptune -a neb -d 0 --neb-test
```

## 3. Conectează-te la pool și verifică workerul

Înlocuiește adresa de mai jos cu adresa ta de primire și păstrează sufixul `.rig01` drept nume al workerului. Pornește programul în prim-plan ca să vezi erorile de conectare. **Portul 7806 folosește o conexiune criptată pentru minarea în pool. Portul 7807 selectează minarea individuală**, care are un alt model de plată. [Porturile și setările Suprnova](https://neb.suprnova.cc/StartMining.html)

```bash
./suprminer-neptune -a neb -d 0 \
  -o stratum+ssl://neb.suprnova.cc:7806 \
  -u YOUR_NEB_ADDRESS.rig01 -p x
```

Aici, `-a` selectează NEB, `-d` selectează GPU-ul vizibil, `-o` stabilește adresa de conectare la pool, iar `-u` transmite adresa de primire și numele workerului. Dacă rularea cu o singură placă reușește, vei vedea că GPU 0 acceptă sarcini și că la adresa ta apare un worker numit `rig01`.

În testul cu trei plăci, am specificat în `CUDA_VISIBLE_DEVICES` UUID-urile celor trei plăci selectate, separate prin virgule, și am folosit `-d 0,1,2`. Aceste numere indică pozițiile din lista GPU-urilor vizibile, în ordinea afișată. Toate cele trei plăci au trimis contribuții acceptate. **Verifică numărul de contribuții acceptate pentru fiecare placă**, apoi introdu adresa publică *fără* sufixul workerului în [panoul Suprnova pentru workeri](https://neb.suprnova.cc/YourStats.html).

## 4. Urmărește prima contribuție până la plată

| Ce vezi | Ce să verifici |
|---|---|
| **Numărul de contribuții acceptate crește, dar soldul rămâne gol** | O contribuție înregistrează munca efectuată. Suprnova distribuie recompensele când poolul găsește blocuri, după metoda de plată în funcție de ultimele N contribuții (PPLNS). |
| **Rata de hash variază de la un bloc la altul** | Sarcinile Kepler și TESS au costuri de calcul diferite. Compară sarcini de același tip sau urmărește sumele creditate pe parcursul mai multor blocuri. |
| **Autotestul GPU eșuează sau poolul respinge toate contribuțiile** | Verifică GPU-ul selectat și setul de date. Citește prima neconcordanță raportată înainte de a continua. |
| **Soldul afișează NEB neconfirmați** | Suprnova creditează inițial recompensa unui bloc la prima confirmare. Suma devine eligibilă pentru plată la 101 confirmări. |
| **Soldul eligibil pentru plată ajunge la 0.01 NEB** | Cu setările implicite, urmărește următoarea rundă de plăți, care are loc din oră în oră după ora UTC. Destinatarii împart comisionul de rețea. |

Pentru Suprminer, Suprnova afișează un **comision de pool de 1%** și un **comision de 0% pentru dezvoltatorii NEB**. În perioada inițială a recompensei de bloc, din cei 20 NEB nou emiși pentru fiecare bloc, 19 revin minerului sau poolului, iar unul revine proiectului, conform regulilor de consens. Suprnova păstrează comisioanele tranzacțiilor din bloc. [Comisioanele poolului, maturizarea recompenselor și condițiile de plată](https://neb.suprnova.cc/)

## Decide dacă să continui minarea

Oprește testul care rulează în prim-plan cu **Ctrl+C**. Notează orele observațiilor, soldurile inițiale și finale, plățile și consumul de energie. Un contor la priză măsoară și consumul ventilatoarelor, și pierderile sursei de alimentare. Aceste costuri contează cel mai mult când marja zilnică este mică. Pentru un exemplu cu calcule, vezi [rentabilitatea minării NEB comparativ cu Pearl pe trei plăci RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/). Pentru a afla de ce alternează cele două tipuri de sarcini, vezi [ce produce dovada de antrenare din NEB](/articles/neb-blockchain-proof-of-training/).
