---
title: "Rentabilitatea minării NEB și Pearl pe trei plăci RTX 3070"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Compară recompensele NEB creditate de pool cu estimarea pentru Pearl pe aceleași plăci, la $0.115/kWh. Vezi la ce preț NEB se acoperă costul electricității și ce înseamnă propunerea FP8 a Pearl pentru RTX 30 și 40."
genre: ["Minare cu GPU", "Criptomonede"]
tags: ["NEB comparat cu Pearl", "Rentabilitatea RTX 3070", "Neural Engine Byte", "Pearl FP8", "Costul electricității pentru GPU", "Ada Lovelace"]
cover: "/img/cover/neb-pearl-3070-daily-margin.webp"
coverAlt: "Marjele zilnice pentru trei plăci RTX 3070, calculate pe baza recompenselor NEB creditate, în stânga, și a estimării pentru Pearl, în dreapta."
coverCaption: ""
---

Pearl a avut **marja zilnică estimată mai mare după costul electricității plăcilor video** pe cele trei plăci RTX 3070 ale noastre. La $0.115/kWh, testul Neural Engine Byte (NEB) a dat o marjă de **$1.01 pe zi după scăderea costului electricității consumate de plăci** sau de **$1.25** dacă toate recompensele neconfirmate ajungeau la maturitate. Pentru aceleași plăci, estimarea la minarea Pearl (PRL) a fost de **$2.81 pe zi**. În acest test, NEB a acoperit costul electricității consumate de plăci, suficient cât să merite reevaluat dacă minarea Pearl devine nerentabilă. Marja exclude prețul de achiziție al plăcilor.

## Cât au produs trei plăci RTX 3070 la minarea NEB

La **7:38 seara, ora centrală a SUA, pe 28 noiembrie 2026**, trecuseră aproximativ 22.13 ore de la începutul testului Suprnova. Toate cele trei plăci figurau sub un singur worker. API-ul de cont Suprnova indica **3.17454 NEB plătiți, 0.86145 NEB confirmați și în așteptarea plății și 0.51558 NEB neconfirmați**.

Valoarea de 4.03599 NEB din câmpul `totalBalance` al API-ului poolului include plățile anterioare. Cu recompensele care încă nu ajunseseră la maturitate, totalul câștigat până atunci în contul de la pool ajunge la 4.55157 NEB. Aceste recompense includ și sumele obținute în două rulări scurte de configurare, imediat înaintea sesiunii cronometrate. [Condițiile de plată Suprnova](https://neb.suprnova.cc/) · [Documentația API-ului poolului](https://neb.suprnova.cc/API.html)

Am evaluat recompensele la **$0.442 per NEB**, cotația SafeTrade pentru perechea NEB/USDT afișată de pool, considerând USDT la paritate cu dolarul. Fluxul de date indica un volum de aproximativ 14 049 USDT în ultimele 24 de ore. Prețul ultimei tranzacții servește la evaluare. Prețul la care se poate vinde o anumită cantitate depinde de ofertele de cumpărare, de diferența dintre cotațiile de cumpărare și de vânzare și de comisioane. Testul nu a inclus nicio vânzare. [Fluxul de cotații Suprnova](https://neb.suprnova.cc/api/pools/neb/price) · [Piețele pe care este listat NEB](https://hashrate.no/coins/NEB/markets)

| USD pe zi, trei plăci | NEB, recompense confirmate / cu cele neconfirmate incluse | Estimare Pearl |
|---|---:|---:|
| **Venit brut înainte de comisioane** | Nemăsurat | $3.67 |
| **După comisioanele poolului și ale programului de minare** | $1.93 / $2.18 | $3.56 |
| **Costul electricității consumate de plăci** | $0.93 | $0.75 |
| **Marjă după scăderea costului electricității consumate de plăci** | **$1.01 / $1.25** | **$2.81** |

Calculele folosesc valori de intrare nerotunjite. **Pearl a avut un avans de $1.55 pe zi pentru întregul sistem de minare**, chiar și cu recompensele NEB care încă nu ajunseseră la maturitate. Marja NEB a fost cu 55% mai mică decât cea estimată pentru Pearl. Comisionul de 1% al poolului Suprnova este deja dedus din recompensele plătite și din cele creditate, dar încă neplătite. Suprminer percepe un comision de 0% pentru NEB. Din 7 837 de citiri de telemetrie a rezultat o putere medie totală de 336.9 W pentru plăci, echivalentă cu aproximativ 8.09 kWh pe zi. Fiecare placă a funcționat cu o limită de putere de 120 W. [Condițiile poolului Suprnova](https://neb.suprnova.cc/)

## Cum am făcut estimarea pentru Pearl pe aceleași plăci

Imediat înainte de trecerea la NEB, programul de minare a raportat **70.22, 70.25 și 70.23 TH/s**, la puteri de **89.6, 93.6 și 88.7 W**, în aceeași ordine. Am înmulțit totalul de 210.70 TH/s cu venitul la cotația de moment publicat de Hashrate.no, de $0.0174 per TH/s pe zi, am aplicat comisionul de 1% al LuckyPool și comisionul de dezvoltator de 2% perceput de SRBMiner 3.9.0 pentru Pearl, apoi am scăzut costul electricității. Unitatea TH/s se referă la sarcina de calcul a Pearl. Compararea directă a valorilor în TH/s pentru Pearl cu cele în MH/s pentru NEB ar da un raport fără relevanță. [Venitul unitar pentru Pearl](https://hashrate.no/coins/PRL) · [Condițiile LuckyPool](https://pearl.luckypool.io/) · [Tabelul de comisioane SRBMiner 3.9.0](https://github.com/doktor83/SRBMiner-Multi/blob/3.9.0/README.md)

| Cum refaci comparația | Calcul |
|---|---|
| **Echivalentul zilnic pentru NEB** | NEB creditați × 24 ÷ 22.13 ore × $0.442 |
| **Venitul Pearl după comisioane** | 210.70 × $0.0174 × 0.99 × 0.98 |
| **Costul zilnic al electricității** | Puterea plăcilor în wați ÷ 1 000 × 24 × $0.115 |

**Cifrele provin din tipuri diferite de date.** Pentru NEB, am extrapolat la o zi recompensele observate în contul de la pool. Pentru Pearl, am folosit citirile de dinaintea trecerii la NEB și un venit unitar de piață de la un moment ulterior. Niciuna dintre coloane nu indică o plată pentru același interval de 24 de ore, o inversare de durată a clasamentului sau un profit calculat pe baza consumului măsurat la priză. Marja exclude consumul sistemului gazdă, răcirea, pierderile sursei de alimentare, costurile hardware, taxele de plată a recompenselor și costurile de vânzare. Comparația exclude și veniturile opționale ale Pearl din minarea combinată. [Opțiuni de minare Pearl în pool](https://pearl.luckypool.io/) · [Configurarea și rentabilitatea minării Pearl](/articles/pearl-prl-mining-guide-2026/)

## Ce înseamnă trecerea Pearl la FP8 pentru RTX 30 și 40

La 28 noiembrie, **Pearl activase FP8 pe rețeaua de testare**. Modificarea regulilor de consens integrată pe 26 noiembrie a lăsat nefixată înălțimea blocului de activare pe rețeaua principală. În acest context, FP8 înseamnă operații cu matrice în virgulă mobilă pe opt biți, cu reguli specifice de rotunjire. Regulile au inclus două profiluri aritmetice, H100 și B200. Simplul fapt că un GPU execută unele calcule FP8 nu garantează rezultate acceptate de vreunul dintre cele două profiluri. [Modificarea integrată a regulilor de consens Pearl](https://github.com/pearl-research-labs/pearl/pull/528) · [Profilurile de dispozitiv ale verificatorului](https://github.com/pearl-research-labs/pearl/blob/adbfbbac351311859f7f662060f40ef6e57fe109/zk-pow/src/v4/api/public_params.rs)

- **Seria RTX 30, inclusiv modelul nostru 3070.** Nucleele Tensor Core din arhitectura Ampere nu execută nativ operații FP8. Dacă rețeaua principală activează profilurile integrate și nu apare niciodată un program de minare compatibil și practic, venitul Pearl actual este un reper slab pentru aceste plăci. [Tabelele NVIDIA cu nivelurile de capabilitate de calcul](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
- **Seria RTX 40.** Ada acceptă nativ FP8, cu un comportament diferit la acumulare. O propunere separată, încă deschisă, descrie un profil Ada testat pe un RTX 4070 Ti SUPER. Mai erau necesare lucrări la verificatorul de consens și la sistemul de dovezi. Propunerea era încă deschisă pe 28 noiembrie. Nu am testat nicio placă RTX 40. [Propunerea de profil pentru dispozitivele Ada și rezultatele testelor](https://github.com/pearl-research-labs/pips/pull/16)

## Este NEB următoarea monedă rentabilă după Pearl?

Cei **4.94 NEB/zi** din test includ recompensele creditate de pool care încă nu ajunseseră la maturitate. La acest randament, **costul electricității consumate de plăci era acoperit la aproximativ $0.19/NEB**. Pentru a egala marja Pearl de $2.81, era nevoie de aproximativ **$0.76/NEB**, cu randamentul, comisioanele, costul electricității și venitul unitar pentru Pearl menținute constante. Dacă iei în calcul doar recompensele confirmate, aceste prețuri urcă la aproximativ $0.21 și $0.85. Pentru sistemul tău de minare, împarte costul zilnic al electricității la numărul de monede câștigate pe zi ca să afli prețul la care acoperi costul electricității.

**Minerii nou-veniți ar concura pentru aceleași recompense.** Dacă foștii mineri Pearl trec la NEB și numărul de monede care îți sunt creditate se înjumătățește după ajustarea dificultății, la $0.442/NEB ai obține aproximativ $1.09 venit și o marjă de **$0.16/zi** după costul electricității consumate de cele trei plăci, incluzând recompensele care încă nu au ajuns la maturitate. Un consum suplimentar de 60 W la priză ar costa aproximativ $0.17/zi. La o marjă atât de mică, oprirea sistemului este o opțiune plauzibilă. Scenariul presupune o cotație constantă și o putere constantă a plăcilor tale.

**Utilitatea rezultatelor oferă un motiv distinct pentru a face un test.** Software-ul Pearl combină înmulțirea matricelor cu un program de minare care rulează modele pentru inferență. O plată obișnuită de la pool, luată separat, nu oferă informații despre cererea de inferență. NEB produce clasificatoare exportabile pentru astronomie. Experimentul proiectului cu stele de luminozitate aparentă scăzută a arătat o limită a utilității lor pentru date din afara distribuției de antrenare. Rezultatele tehnice ale celor două proiecte nu demonstrează existența unui cumpărător pentru rezultatele produse. [Arhitectura de minare Pearl](https://github.com/pearl-research-labs/pearl) · [Rezultatele științifice și viabilitatea pe termen lung a NEB](/articles/neb-blockchain-proof-of-training/)

**Dacă ai deja un RTX 3070, merită să păstrezi NEB printre opțiunile de rezervă.** Înainte să schimbi moneda minată, verifică din nou stadiul activării pe rețeaua principală Pearl, versiunile compatibile ale programelor de minare, dificultatea NEB și existența unei oferte de cumpărare la care poți vinde. Timp de câteva zile, măsoară recompensele decontate și energia consumată la priză. Include în comparație puterea în repaus și rezultatele pentru monedele concurente. Testul compară două monede pe un singur model de GPU. Pentru a reproduce testul NEB, urmează [ghidul de minare în poolul Suprnova](/articles/how-to-mine-neb/).
