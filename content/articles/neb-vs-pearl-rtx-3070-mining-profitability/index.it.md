---
title: "Redditività del mining di NEB e Pearl con tre RTX 3070"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Confronta gli accrediti del pool NEB con una stima per Pearl sulle stesse schede a $0.115/kWh. Scopri il prezzo di pareggio di NEB e le implicazioni della proposta FP8 di Pearl per le RTX 30 e 40."
genre: ["Mining con GPU", "Criptovalute"]
tags: ["NEB a confronto con Pearl", "Redditività della RTX 3070", "Neural Engine Byte", "FP8 di Pearl", "Costo dell’elettricità delle GPU", "Ada Lovelace"]
cover: "/img/cover/neb-pearl-3070-daily-margin.webp"
coverAlt: "Margini giornalieri di tre GPU RTX 3070, con gli accrediti NEB a sinistra e la stima per Pearl a destra."
coverCaption: ""
---

Sulle nostre tre RTX 3070, Pearl ha registrato il **margine giornaliero stimato più alto al netto dell’elettricità delle GPU**. A $0.115/kWh, la prova di Neural Engine Byte (NEB) ha dato un margine di **$1.01 al giorno al netto dell’elettricità delle GPU**, che salirebbe a **$1.25** se maturassero tutte le ricompense non confermate. Sulle stesse schede, la stima per Pearl (PRL) era di **$2.81 al giorno**. In questa prova NEB ha coperto il costo dell’elettricità assorbita dalle schede, quanto basta per riconsiderarlo se il mining di Pearl diventasse antieconomico. Il margine esclude il prezzo di acquisto delle schede.

## Quanto hanno fruttato tre RTX 3070 con NEB

Alle **19:38 del 28 novembre 2026, ora centrale statunitense**, la prova su Suprnova era in corso da circa 22.13 ore. Un unico worker rappresentava tutte e tre le schede. L’API del conto Suprnova mostrava **3.17454 NEB già pagati, 0.86145 NEB confermati e in attesa di pagamento e 0.51558 NEB non confermati**.

Il valore di `totalBalance` nell’API del pool, pari a 4.03599 NEB, include i pagamenti già effettuati. Aggiungendo gli accrediti non ancora maturati, il totale guadagnato fino a quel momento sul conto del pool sale a 4.55157 NEB. Questi accrediti comprendono anche due brevi prove di configurazione svolte subito prima della sessione cronometrata. [Condizioni di pagamento di Suprnova](https://neb.suprnova.cc/) · [Documentazione dell’API del pool](https://neb.suprnova.cc/API.html)

Abbiamo valutato gli accrediti a **$0.442 per NEB**, in base alla quotazione NEB/USDT di SafeTrade riportata dal pool e assumendo la parità tra USDT e dollaro. Il feed indicava un volume di circa 14 049 USDT nelle ultime 24 ore. Il prezzo dell’ultimo scambio fornisce un valore di riferimento. Il prezzo di vendita ottenibile per una determinata quantità dipende dalle offerte di acquisto, dallo spread e dalle commissioni. Durante la prova non abbiamo effettuato alcuna vendita. [Feed prezzi di Suprnova](https://neb.suprnova.cc/api/pools/neb/price) · [Mercati su cui è quotato NEB](https://hashrate.no/coins/NEB/markets)

| USD al giorno, tre schede | NEB, solo confermati / inclusi i non confermati | Stima per Pearl |
|---|---:|---:|
| **Ricavi lordi prima delle commissioni** | Non misurati | $3.67 |
| **Al netto delle commissioni del pool e del software di mining** | $1.93 / $2.18 | $3.56 |
| **Costo dell’elettricità delle GPU** | $0.93 | $0.75 |
| **Margine al netto dell’elettricità delle GPU** | **$1.01 / $1.25** | **$2.81** |

I calcoli usano valori non arrotondati. **Pearl era in vantaggio di $1.55 al giorno sull’intero impianto di mining** anche includendo i NEB non ancora maturati, con un margine NEB inferiore del 55% rispetto a Pearl. Gli accrediti già pagati e quelli in sospeso tengono già conto della commissione dell’1% applicata dal pool Suprnova. Suprminer applica a NEB una commissione dello 0%. Su 7837 rilevazioni telemetriche, le schede hanno assorbito in media 336.9 W complessivi, pari a circa 8.09 kWh al giorno. Ogni scheda operava con un limite di potenza di 120 W. [Condizioni del pool Suprnova](https://neb.suprnova.cc/)

## Come abbiamo stimato i ricavi di Pearl sulle stesse schede

Subito prima del passaggio a NEB, il software di mining indicava **70.22, 70.25 e 70.23 TH/s**, con potenze assorbite rispettivamente di **89.6, 93.6 e 88.7 W**. Abbiamo moltiplicato il totale di 210.70 TH/s per il ricavo alla quotazione del momento indicato da Hashrate.no, pari a $0.0174 per TH/s al giorno. Abbiamo poi applicato la commissione dell’1% di LuckyPool e quella del 2% destinata agli sviluppatori di SRBMiner 3.9.0 per Pearl, quindi sottratto il costo dell’elettricità. L’unità TH/s si riferisce al carico di lavoro di Pearl. Un confronto diretto tra i TH/s di Pearl e i MH/s di NEB darebbe un rapporto privo di significato. [Ricavo unitario di Pearl](https://hashrate.no/coins/PRL) · [Condizioni di LuckyPool](https://pearl.luckypool.io/) · [Tabella delle commissioni di SRBMiner 3.9.0](https://github.com/doktor83/SRBMiner-Multi/blob/3.9.0/README.md)

| Come riprodurre il confronto | Calcolo |
|---|---|
| **Controvalore giornaliero dei NEB in dollari** | NEB accreditati × 24 ÷ 22.13 ore × $0.442 |
| **Ricavi di Pearl al netto delle commissioni** | 210.70 × $0.0174 × 0.99 × 0.98 |
| **Costo giornaliero dell’elettricità** | Watt assorbiti dalle schede ÷ 1000 × 24 × $0.115 |

**I due valori si basano su dati di natura diversa.** Per NEB abbiamo riportato su base giornaliera gli accrediti osservati nel pool. Per Pearl abbiamo usato le rilevazioni precedenti al passaggio e una quotazione di mercato successiva. Le colonne non riportano pagamenti relativi alle stesse 24 ore, né documentano un sorpasso duraturo o un profitto calcolato sul consumo misurato alla presa. Il margine esclude i consumi del sistema host e del raffreddamento, le perdite dell’alimentatore, i costi dell’hardware e le spese di pagamento e di vendita. Il confronto esclude anche i proventi del mining combinato facoltativo di Pearl. [Opzioni dei pool per Pearl](https://pearl.luckypool.io/) · [Configurazione e redditività del mining di Pearl](/articles/pearl-prl-mining-guide-2026/)

## Cosa comporta il passaggio di Pearl a FP8 per le RTX 30 e 40

Al 28 novembre, **Pearl aveva attivato FP8 sulla rete di prova**. La modifica al consenso integrata il 26 novembre lasciava ancora da definire l’altezza di attivazione sulla rete principale. In questo caso FP8 indica operazioni su matrici in virgola mobile a otto bit con regole di arrotondamento specifiche. Le regole incorporavano due profili aritmetici, H100 e B200. Il fatto che una GPU supporti alcune operazioni FP8 non basta a garantire risultati accettati da uno dei due profili. [Modifica al consenso di Pearl già integrata](https://github.com/pearl-research-labs/pearl/pull/528) · [Profili dei dispositivi nel verificatore](https://github.com/pearl-research-labs/pearl/blob/adbfbbac351311859f7f662060f40ef6e57fe109/zk-pow/src/v4/api/public_params.rs)

- **Serie RTX 30, inclusa la nostra 3070.** Ampere non supporta operazioni FP8 native sui Tensor Core. Se la rete principale attiverà i profili già integrati e non arriverà mai un software di mining compatibile e concretamente utilizzabile, i ricavi attuali di Pearl saranno un indicatore poco attendibile per queste schede. [Tabelle delle capacità di calcolo NVIDIA](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
- **Serie RTX 40.** Ada supporta FP8 in modo nativo, con un comportamento di accumulo diverso. Una proposta separata, ancora aperta, descrive un profilo Ada provato su una RTX 4070 Ti SUPER. Restava ancora del lavoro da fare sul verificatore del consenso e sul sistema di prova. La proposta era ancora aperta il 28 novembre. Non abbiamo provato schede RTX 40. [Proposta per i dispositivi Ada e risultati delle prove](https://github.com/pearl-research-labs/pips/pull/16)

## NEB sarà la prossima criptovaluta redditizia dopo Pearl?

I **4.94 NEB al giorno** della prova comprendono gli accrediti del pool, incluse le ricompense non ancora maturate. Con questa resa, **il prezzo di pareggio per l’elettricità delle GPU era di circa $0.19/NEB**. Per eguagliare il margine di $2.81 di Pearl servivano circa **$0.76/NEB**, a parità di resa, commissioni, costo dell’elettricità e ricavo unitario di Pearl. Considerando solo gli accrediti confermati, i due prezzi salgono a circa $0.21 e $0.85. Per calcolare il prezzo di pareggio dell’elettricità per il tuo impianto, dividi il costo giornaliero dell’elettricità per il numero di monete guadagnate al giorno.

**I nuovi miner si contenderebbero le stesse ricompense.** Se chi faceva mining su Pearl passasse a NEB e il numero di monete che ti vengono accreditate si dimezzasse dopo l’adeguamento della difficoltà, a $0.442/NEB otterresti circa $1.09 di ricavi e **$0.16 al giorno** al netto dell’elettricità assorbita da queste tre schede, includendo gli accrediti non ancora maturati. Altri 60 W di assorbimento alla presa costerebbero circa $0.17 al giorno. Con un margine così ridotto, spegnere l’impianto è un’alternativa concreta. In questo scenario, la quotazione e la potenza assorbita dalle schede restano costanti.

**L’utilità dei risultati offre un motivo a sé per fare una prova.** Il software di Pearl abbina la moltiplicazione di matrici a un software di mining che serve modelli. Un normale pagamento del pool, da solo, non fornisce informazioni sulla domanda di inferenza. NEB produce classificatori astronomici esportabili. L’esperimento di NEB sulle stelle deboli ha evidenziato un limite alla loro utilità al di fuori della distribuzione dei dati di addestramento. I risultati tecnici dei due progetti non dimostrano l’esistenza di acquirenti per ciò che producono. [Architettura di mining di Pearl](https://github.com/pearl-research-labs/pearl) · [Risultati scientifici e sostenibilità a lungo termine di NEB](/articles/neb-blockchain-proof-of-training/)

**Se possiedi già una RTX 3070, considera NEB come alternativa.** Prima di passare a NEB, verifica di nuovo lo stato dell’attivazione sulla rete principale di Pearl, le versioni supportate del software di mining, la difficoltà di NEB e la presenza di un’offerta di acquisto a cui puoi vendere. Per più giorni rileva le ricompense effettivamente liquidate e l’energia assorbita alla presa, tenendo conto anche della potenza a riposo e delle criptovalute concorrenti. Questa prova confronta due criptovalute su un solo modello di GPU. Per riprodurre la prova con NEB, segui la [guida al mining su Suprnova](/articles/how-to-mine-neb/).
