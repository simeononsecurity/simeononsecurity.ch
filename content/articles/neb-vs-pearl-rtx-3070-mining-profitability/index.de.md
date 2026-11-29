---
title: "NEB und Pearl im Vergleich: Mining-Rentabilität auf drei RTX 3070"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Vergleiche NEB-Poolgutschriften mit einer Pearl-Schätzung für dieselben Karten bei $0.115/kWh. Erfahre, ab welchem NEB-Kurs die GPU-Stromkosten gedeckt sind und was Pearls FP8-Vorschlag für RTX 30 und 40 bedeutet."
genre: ["GPU-Mining", "Kryptowährung"]
tags: ["NEB und Pearl im Vergleich", "Rentabilität der RTX 3070", "Neural Engine Byte", "Pearl FP8", "GPU-Stromkosten", "Ada Lovelace"]
cover: "/img/cover/neb-pearl-3070-daily-margin.webp"
coverAlt: "Tagesmargen der drei RTX 3070 nach GPU-Stromkosten, links die NEB-Gutschriften und rechts die Pearl-Schätzung."
coverCaption: ""
---

Pearl erzielte auf unseren drei RTX 3070 die **höhere geschätzte Tagesmarge nach GPU-Stromkosten**. Bei $0.115/kWh ergab der Test mit Neural Engine Byte (NEB) **$1.01 pro Tag nach Abzug der GPU-Stromkosten**. Falls alle unbestätigten Vergütungen auszahlungsreif würden, wären es **$1.25**. Für Pearl (PRL) ergab die Modellrechnung auf denselben Karten **$2.81 pro Tag**. NEB deckte im Test die Stromkosten der Grafikkarten. Sollte sich das Mining von Pearl nicht mehr rechnen, lohnt es sich deshalb, NEB erneut zu prüfen. Der Kaufpreis der Karten fließt nicht in die Marge ein.

## Was drei RTX 3070 mit NEB erwirtschafteten

Am **28. November 2026 um 19:38 Uhr (Central Time)** lief der Suprnova-Test seit etwa 22.13 Stunden. Alle drei Karten liefen unter einem gemeinsamen Worker. Die Konto-API von Suprnova wies **3.17454 NEB als ausgezahlt, 0.86145 NEB als bestätigt und zur Auszahlung ausstehend sowie 0.51558 NEB als unbestätigt** aus.

Der von der Pool-API gemeldete Wert `totalBalance` von 4.03599 NEB enthält frühere Auszahlungen. Einschließlich der noch nicht auszahlungsreifen Gutschriften waren bis dahin insgesamt 4.55157 NEB auf dem Poolkonto verbucht. In den Gutschriften stecken auch zwei kurze Einrichtungsläufe unmittelbar vor dem Start der Zeitmessung. [Auszahlungsbedingungen von Suprnova](https://neb.suprnova.cc/) · [Dokumentation der Pool-API](https://neb.suprnova.cc/API.html)

Wir bewerteten die Gutschriften mit **$0.442 pro NEB**. Dazu verwendeten wir den vom Pool gemeldeten NEB/USDT-Kurs von SafeTrade und setzten USDT mit dem US-Dollar gleich. Der Kursfeed meldete für die vorangegangenen 24 Stunden ein Handelsvolumen von etwa 14.049 USDT. Der Preis des letzten Handels dient als Bewertungsgrundlage. Welcher Verkaufspreis sich für eine bestimmte Menge erzielen lässt, hängt von den Kaufgeboten, der Geld-Brief-Spanne und den Gebühren ab. Im Rahmen des Tests fand kein Verkauf statt. [Kursfeed von Suprnova](https://neb.suprnova.cc/api/pools/neb/price) · [Handelsplätze für NEB](https://hashrate.no/coins/NEB/markets)

| USD pro Tag, drei Karten | NEB, bestätigt / inkl. unbestätigter Gutschriften | Pearl-Schätzung |
|---|---:|---:|
| **Bruttoerlös vor Gebühren** | Nicht gemessen | $3.67 |
| **Nach Pool- und Minergebühren** | $1.93 / $2.18 | $3.56 |
| **GPU-Stromkosten** | $0.93 | $0.75 |
| **Marge nach GPU-Stromkosten** | **$1.01 / $1.25** | **$2.81** |

Die Berechnungen basieren auf ungerundeten Werten. **Pearl lag für den gesamten Mining-Rechner um $1.55 pro Tag vorn**, selbst unter Einrechnung der noch nicht auszahlungsreifen NEB. Damit lag NEB 55% unter Pearl. Bei ausgezahlten und noch ausstehenden Gutschriften ist die Poolgebühr von Suprnova in Höhe von 1% bereits berücksichtigt. Suprminer erhebt für NEB eine Gebühr von 0%. Über 7.837 Telemetriemessungen lag die mittlere Leistungsaufnahme der Karten zusammen bei 336.9 W, entsprechend etwa 8.09 kWh pro Tag. Für jede Karte galt ein Leistungslimit von 120 W. [Poolbedingungen von Suprnova](https://neb.suprnova.cc/)

## Wie wir den Pearl-Ertrag auf denselben Karten geschätzt haben

Unmittelbar vor dem Wechsel meldete der Miner **70.22, 70.25 und 70.23 TH/s** bei einer Leistungsaufnahme von jeweils **89.6, 93.6 und 88.7 W**. Wir multiplizierten die gesamten 210.70 TH/s mit dem von Hashrate.no angegebenen aktuellen Erlös von $0.0174 pro TH/s und Tag, berücksichtigten die Gebühr von LuckyPool in Höhe von 1% und die Pearl-Entwicklergebühr von SRBMiner 3.9.0 in Höhe von 2% und zogen anschließend die Stromkosten ab. Die Einheit TH/s bezieht sich auf die Berechnungen für Pearl. Ein direkter Vergleich der TH/s bei Pearl mit den MH/s bei NEB ergäbe kein aussagekräftiges Verhältnis. [Ertragssatz für Pearl](https://hashrate.no/coins/PRL) · [Bedingungen von LuckyPool](https://pearl.luckypool.io/) · [Gebührentabelle für SRBMiner 3.9.0](https://github.com/doktor83/SRBMiner-Multi/blob/3.9.0/README.md)

| Vergleich nachrechnen | Berechnung |
|---|---|
| **NEB auf einen Tag hochgerechnet** | Gutgeschriebene NEB × 24 ÷ 22.13 Stunden × $0.442 |
| **Pearl-Erlös nach Gebühren** | 210.70 × $0.0174 × 0.99 × 0.98 |
| **Stromkosten pro Tag** | Leistungsaufnahme der Grafikkarten in Watt ÷ 1.000 × 24 × $0.115 |

**Die Zahlen beruhen auf unterschiedlichen Datengrundlagen.** Für NEB haben wir beobachtete Poolgutschriften auf einen Tag hochgerechnet. Für Pearl haben wir Messwerte von vor dem Wechsel mit einem späteren Marktertragssatz kombiniert. Keine der beiden Spalten weist eine Auszahlung für denselben 24-Stunden-Zeitraum, eine dauerhafte Umkehr des Rentabilitätsverhältnisses oder einen anhand des Stromverbrauchs an der Steckdose berechneten Gewinn aus. Der Strombedarf des Hostsystems und der Kühlung, Netzteilverluste, Hardwarekosten sowie Auszahlungs- und Verkaufskosten fließen nicht in die Marge ein. Auch mögliche Erlöse aus Pearls optionalem Merged Mining bleiben beim Vergleich außen vor. [Pooloptionen für Pearl](https://pearl.luckypool.io/) · [Einrichtung und Wirtschaftlichkeit des Pearl-Minings](/articles/pearl-prl-mining-guide-2026/)

## Was Pearls Umstellung auf FP8 für RTX 30 und 40 bedeutet

Am 28. November war **FP8 bei Pearl im Testnet bereits aktiviert**. Die am 26. November übernommene Änderung der Konsensregeln ließ die Blockhöhe für die Aktivierung im Mainnet offen. FP8 bezeichnet hier Matrixoperationen mit 8-Bit-Gleitkommazahlen und einem vorgegebenen Rundungsverhalten. Die Regeln enthielten zwei Rechenprofile, H100 und B200. Die Fähigkeit einer GPU, bestimmte FP8-Berechnungen auszuführen, reicht allein nicht aus, um Ergebnisse zu erzeugen, die eines der beiden Profile akzeptiert. [Übernommene Änderung der Pearl-Konsensregeln](https://github.com/pearl-research-labs/pearl/pull/528) · [Geräteprofile des Verifizierers](https://github.com/pearl-research-labs/pearl/blob/adbfbbac351311859f7f662060f40ef6e57fe109/zk-pow/src/v4/api/public_params.rs)

- **RTX-30-Serie, einschließlich unserer 3070.** Ampere unterstützt keine nativen FP8-Operationen auf den Tensor Cores. Falls das Mainnet die übernommenen Profile aktiviert und kein praxistauglicher kompatibler Miner erscheint, taugt der heutige Pearl-Erlös kaum als Prognose für diese Karten. [NVIDIA-Tabellen zur Compute Capability](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
- **RTX-40-Serie.** Ada unterstützt FP8 nativ, weist aber ein anderes Akkumulationsverhalten auf. Ein separater offener Vorschlag beschreibt ein Ada-Profil, das anhand einer RTX 4070 Ti SUPER getestet wurde. Arbeiten am Konsensverifizierer und am Beweissystem standen noch aus. Der Vorschlag war am 28. November weiterhin offen. Wir haben keine RTX-40-Karte getestet. [Vorschlag für das Ada-Geräteprofil und Testergebnisse](https://github.com/pearl-research-labs/pips/pull/16)

## Ist NEB nach Pearl der nächste rentable Coin?

Die auf einen Tag hochgerechneten **4,94 NEB** umfassen Poolgutschriften einschließlich noch nicht auszahlungsreifer Vergütungen. Bei diesem Ertrag **deckte ein Kurs von rund $0.19/NEB die GPU-Stromkosten**. Um Pearls Marge von $2.81 zu erreichen, wären bei konstantem Ertrag, unveränderten Gebühren und Stromkosten sowie gleichbleibendem Pearl-Ertragssatz etwa **$0.76/NEB** nötig gewesen. Berücksichtigt man nur bestätigte Gutschriften, steigen diese Kurse auf etwa $0.21 und $0.85. Teile für deinen Mining-Rechner die täglichen Stromkosten durch die Zahl der pro Tag erwirtschafteten Coins. So erhältst du den Kurs, ab dem die Stromkosten gedeckt sind.

**Neue Miner würden um dieselben Vergütungen konkurrieren.** Wenn ehemalige Pearl-Miner zu NEB wechseln und sich dein gutgeschriebener Ertrag in NEB nach der Anpassung der Mining-Schwierigkeit halbiert, ergeben sich bei $0.442/NEB auf diesen drei Karten einschließlich der noch nicht auszahlungsreifen Gutschriften rund $1.09 Erlös und **$0.16 pro Tag** nach Abzug der Stromkosten der Grafikkarten. Zusätzliche 60 W an der Steckdose würden etwa $0.17 pro Tag kosten. Bei einer so geringen Marge ist Abschalten eine plausible Alternative. In diesem Szenario bleiben der Kurs und die Leistungsaufnahme deiner Grafikkarten konstant.

**Der praktische Nutzen ist ein eigener Grund für einen Test.** Pearls Software verbindet Matrixmultiplikation mit einem Miner, der Modelle für Inferenzanfragen bereitstellt. Aus einer herkömmlichen Poolauszahlung allein lässt sich keine Nachfrage nach Inferenzleistungen ableiten. NEB erzeugt exportierbare Klassifikatoren für astronomische Daten. Das eigene Experiment mit lichtschwachen Sternen zeigte, dass ihr Nutzen außerhalb der Verteilung der Trainingsdaten begrenzt ist. Die technischen Ergebnisse beider Projekte liefern keinen Nachweis für einen Käufer ihrer Arbeitsergebnisse. [Mining-Architektur von Pearl](https://github.com/pearl-research-labs/pearl) · [Wissenschaftliche Ergebnisse und langfristige Tragfähigkeit von NEB](/articles/neb-blockchain-proof-of-training/)

**Wer bereits eine RTX 3070 besitzt, sollte NEB als Ausweichoption im Blick behalten.** Prüfe vor dem Wechsel erneut den Stand der Pearl-Aktivierung im Mainnet, die unterstützten Miner-Versionen, die Mining-Schwierigkeit von NEB und ein Kaufgebot, zu dem du verkaufen kannst. Erfasse über mehrere Tage die endgültig abgerechneten Vergütungen und den Energieverbrauch an der Steckdose. Vergleiche die Werte mit dem Verbrauch im Leerlauf und den Ergebnissen anderer Coins. Dieser Test vergleicht zwei Coins auf einem GPU-Modell. Wenn du den NEB-Teil des Tests nachvollziehen willst, folge der [Anleitung zum Mining bei Suprnova](/articles/how-to-mine-neb/).
