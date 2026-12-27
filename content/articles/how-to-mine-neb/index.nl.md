---
title: "NEB minen op Linux met een NVIDIA-GPU en Suprnova"
date: 2026-11-28
lastmod: 2026-12-27
toc: true
draft: false
description: "Mine NEB op Linux met een NVIDIA-GPU. Vergelijk TLS-adressen, poolkosten en uitbetalingsdrempels van Suprnova, HeroMiners, 2Miners en LuckyPool."
genre: ["GPU-mining", "Linux"]
tags: ["NEB minen", "Neural Engine Byte", "Suprminer", "Suprnova", "RTX 3070", "pooluitbetalingen"]
cover: "/img/cover/neb-gpu-pool-payout.webp"
coverAlt: "Drie stappen bij het minen van NEB in een pool, van een GPU-share via bijschrijving bij de pool tot uitbetaling naar een wallet."
coverCaption: ""
---

**Om Neural Engine Byte (NEB) te minen op Linux, geef je Suprminer je openbare NEB-ontvangstadres en maak je verbinding met Suprnova via TLS-poort 7806 voor poolmining.** Het eerste teken dat de configuratie werkt, is een geaccepteerde share in de miner. Het tweede is een worker die bij de pool onder hetzelfde adres verschijnt. Drie GeForce RTX 3070-kaarten doorstonden beide controles in onze test van november 2026. Voor de test gebruikten we Suprminer v1.9.63, vóór de netwerkupgrade van december. [Installatiehandleiding van Suprnova](https://neb.suprnova.cc/StartMining.html)

## Belangrijkste punten

- Geef de pool alleen je **openbare ontvangstadres**. Bewaar het versleutelde walletbestand en het wachtwoord op je vertrouwde computer.
- Controleer of **elke geselecteerde GPU een geaccepteerde share heeft** en of de workernaam op Suprnova verschijnt.
- Vergelijk de [adressen van de NEB-miningpools](#compare-neb-mining-pools) voordat je een reservepool kiest.
- Volg beloningen **van onbevestigd tot uitbetaalbaar** voordat je ze als besteedbare munten meetelt.

## Voor je begint

- **Hardware en tijd.** Deze handleiding gebruikt x86-64 Linux en een NVIDIA RTX 3070. De vastgelegde minerversie ondersteunt de GTX 16-serie en de RTX 20- tot en met 50-series. De aanbevolen NVIDIA-driver is versie 610 of nieuwer. Reken op ongeveer 15 tot 30 minuten voor de installatie als de driver werkt, plus tijd voor shares en uitbetaling. Je hebt toegang nodig tot een shell en tot mappen waarin je als gebruiker mag schrijven. Voer de miner uit als gewone gebruiker.
- **Wallet en software.** Het NEB-project levert de wallet. Suprnova distribueert Suprminer apart. Bewaar de twee downloads in aparte mappen, zodat ook de bestanden met controlesommen gescheiden blijven. [NEB-walletrelease](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) · [Suprminer-versie voor het voorbeeld](https://github.com/ocminer/suprminer/releases/tag/v1.9.120)
- **Kaartselectie.** Voer `nvidia-smi -L` uit en noteer de UUID van elke GPU die je voor deze test reserveert. Stop eerst alle andere taken op die kaarten. Het shellvoorbeeld hieronder gebruikt één GPU. De pool accepteert meerdere GPU’s onder één worker. [NEB-handleiding voor Suprminer](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

## 1. Maak een wallet aan en bewaar het ontvangstadres

Download op een vertrouwde computer het **NEB 1.2.0-walletpakket** voor je besturingssysteem. Voor het Linux-pakket bevat de release een ondertekeningssleutel, een ondertekende lijst met controlesommen en een archiefhandtekening. Vergelijk de vingerafdruk van de sleutel met die in de release-instructies van het project. Verifieer vervolgens de handtekening en het archief en pak daarna het pakket uit. De wallet en de miner mogen op verschillende computers draaien. [Walletrelease en verificatie-instructies](https://github.com/SilasEigen/neb/blob/v1.2.0/README.md#releases)

De gepubliceerde wallet voor x86-64 Linux vereist **glibc 2.34 of nieuwer**. Controleer de versie met `getconf GNU_LIBC_VERSION` op de computer waarop de wallet draait. Plaats voor x86-64 Linux het archief en de bijbehorende bestanden `.sig` en `release-key.asc` uit de [NEB 1.2.0-release](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) in één map. Geef eerst de sleutel weer.

```bash
gpg --show-keys --with-fingerprint release-key.asc
```

Vergelijk de vingerafdruk met **EBF3 A9A0 37BC D121 0464 2A30 D7FC 5241 9E25 BBC4** in de release-instructies van het project. Ga alleen verder als de vingerafdrukken overeenkomen. De volgende stap controleert de losse handtekening van het archief voordat het wordt uitgepakt.

```bash
wallet_archive=neb-1.2.0-linux-x86_64.tar.gz
gpg --import release-key.asc &&
  gpg --verify "$wallet_archive.sig" "$wallet_archive" &&
  tar -xzf "$wallet_archive"
```

Werk vanuit de uitgepakte map waarin `neb-wallet` staat en kies een nieuwe bestandsnaam voor de wallet. Het project documenteert de volgende opdrachten. Sla het aanmaken over als je al een wallet voor het NEB-mainnet hebt.

```bash
umask 077
./neb-wallet --wallet wallet.txt new
./neb-wallet --wallet wallet.txt address
```

**Maak een back-up van het versleutelde walletbestand en het bijbehorende wachtwoord.** Kopieer alleen het openbare adres dat begint met `neb1` naar de miningrig. Suprnova gebruikt het adres als je account. De pool gebruikt `x` hieronder als invulwaarde voor het miningwachtwoord. [Documentatie van de NEB-wallet](https://github.com/SilasEigen/neb/blob/v1.2.0/docs/testnet.md#wallet) · [Suprnova instellen](https://neb.suprnova.cc/StartMining.html)

## 2. Verifieer Suprminer en controleer de dataset

Gebruik op het huidige netwerk met NVIDIA **Suprminer v1.9.79 of nieuwer**. Sinds blok 30420 van 9 december 2026 gebruikt elke NEB-miningpoging beide modellen, Kepler en TESS. [Suprminer-toelichting bij de netwerkupgrade](https://github.com/ocminer/suprminer/releases/tag/v1.9.79)

Download `suprminer-1.9.120-linux-x86_64.tar.gz` van de [downloadpagina van Suprminer v1.9.120](https://github.com/ocminer/suprminer/releases/tag/v1.9.120) naar een lege map op de miningrig. De onderstaande controlehash geldt **uitsluitend voor deze Linux-build voor NVIDIA**. Als de controle mislukt, stop dan voordat je het archief uitpakt. Haal voor een andere release de controlehash van het specifieke downloadbestand op. [Gepubliceerde SHA-256-controlesom](https://github.com/ocminer/suprminer/releases/download/v1.9.120/suprminer-1.9.120-linux-x86_64.tar.gz.sha256)

```bash
archive=suprminer-1.9.120-linux-x86_64.tar.gz
printf '%s  %s\n' \
  dfd8e43ec85fb52f838008e9ed9acb2d28e5f7f80bd1b03468758d0adfc16362 \
  "$archive" | sha256sum --check --strict - &&
  tar -xzf "$archive" &&
  cd suprminer-1.9.120
```

Stel de GPU-UUID in op basis van de uitvoer van `nvidia-smi -L`. Suprminer v1.9.120 downloadt en verifieert `neb-datasets.bin` bij het eerste gebruik. Kopieer voor een offline installatie de **mainnetdataset van 16.087.037 bytes** naar de map met het uitvoerbare bestand, of geef `--neb-dataset /path/to/neb-datasets.bin` mee. De zelftest vergelijkt voor beide soorten taken de GPU-resultaten met de CPU-referentieresultaten en sluit daarna af. [Datasetrelease](https://github.com/SilasEigen/neb/releases/tag/v1.0.1) · [Zelftest en offline opties van de miner](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

```bash
export CUDA_VISIBLE_DEVICES='GPU-REPLACE-WITH-YOUR-UUID'
./suprminer-neptune -a neb -d 0 --neb-test
```

## 3. Maak verbinding met de pool en controleer de worker

Vervang het adres hieronder door je eigen ontvangstadres en behoud het achtervoegsel `.rig01` als workernaam. Start de miner op de voorgrond, zodat je verbindingsfouten ziet. **Poort 7806 dient voor versleuteld minen in de pool. Via poort 7807 kies je voor solomining**, met een ander uitbetalingspatroon. [Poorten en instellingen van Suprnova](https://neb.suprnova.cc/StartMining.html)

```bash
./suprminer-neptune -a neb -d 0 \
  -o stratum+ssl://neb.suprnova.cc:7806 \
  -u YOUR_NEB_ADDRESS.rig01 -p x
```

Hier selecteert `-a` NEB, selecteert `-d` de zichtbare GPU, stelt `-o` het verbindingsadres van de pool in en geeft `-u` het adres en de workernaam door. Bij een geslaagde test met één kaart zie je dat GPU 0 werk accepteert en dat onder je adres een worker met de naam `rig01` verschijnt.

Voor de praktijktest met drie kaarten maakten we drie geselecteerde GPU’s zichtbaar door hun UUID’s als kommagescheiden lijst in `CUDA_VISIBLE_DEVICES` op te geven. We gebruikten daarbij `-d 0,1,2`. Deze nummers verwijzen naar de GPU’s in de volgorde waarin ze in de lijst met zichtbare GPU’s staan. Alle drie de kaarten dienden shares in die de pool accepteerde. **Controleer per kaart het aantal geaccepteerde shares** en plak daarna het openbare adres *zonder* het workerachtervoegsel in [het workerdashboard van Suprnova](https://neb.suprnova.cc/YourStats.html).

### NEB-miningpools vergelijken {#compare-neb-mining-pools}

Kies een TLS-server in de buurt voor gezamenlijk minen. De instellingen komen uit de documentatie van de pools per 27 december 2026. Op alle vier de voorbeeldpoorten was de TLS-verbinding succesvol. De test in november draaide op Suprnova. Of de andere pools shares accepteren en uitbetalen, moet een miningtest nog uitwijzen.

| Pool | TLS-adres voor gezamenlijk minen | Poolkosten | Uitbetalingsdrempel in NEB |
|---|---|---|---|
| [Suprnova instellen](https://neb.suprnova.cc/StartMining.html) | `stratum+ssl://neb.suprnova.cc:7806` | 1% | 0.01 NEB |
| [HeroMiners instellen](https://neb.herominers.com/how-to-mine-neb/) | `stratum+ssl://us2.neb.herominers.com:1120` | 1% | 1 NEB |
| [2Miners instellen](https://neb.2miners.com/help#servers-ssl) | `stratum+ssl://us-neb.2miners.com:19494` | 1% | [1 NEB](https://neb.2miners.com/) |
| [LuckyPool instellen](https://neb.luckypool.io/how-to-mine) | `stratum+ssl://eu.lproute.com:3370` | 1% | [1 NEB](https://luckypool.io/neb) |

Bij HeroMiners werkt je NEB-adres als gebruikersnaam zonder registratie. De dienst ondersteunt gezamenlijk en solo minen. Zodra het uitbetaalbare saldo 1 NEB bereikt, volgt uitbetaling in een uurlijkse betaalronde. Kies gezamenlijk minen om te vergelijken met de tabel. [Kosten en uitbetalingen van HeroMiners](https://neb.herominers.com/)

Stop de miner om handmatig naar een andere pool over te stappen. Als de nieuwe pool Suprminer ondersteunt, vervang je de waarde van `-o` door het TLS-adres van de pool. Volg de poolhandleiding voor de notatie van het adres, het workersuffix en het wachtwoord. Noemt de aanbieder een andere miner, kies dan een versie die werkt met de decemberupgrade. Wacht na het herstarten op een geaccepteerde share in het minerlogboek en zoek je openbare adres op het dashboard van de nieuwe pool. Elke pool houdt een eigen saldo bij. Controleer vóór de overstap of je oude saldo de uitbetalingsdrempel haalt.

## 4. Volg de eerste share tot aan de uitbetaling

Deze uitbetalingsstappen gelden voor Suprnova.

| Wat je ziet | Wat je controleert |
|---|---|
| **Aantal geaccepteerde shares stijgt, saldo nog leeg** | Een share legt verricht rekenwerk vast. Suprnova kent beloningen toe wanneer de pool blokken vindt, volgens het principe van betalen op basis van de laatste N shares (PPLNS). |
| **De hashrate wijkt af van de resultaten uit november** | Vóór blok 30420 draaiden Kepler en TESS in afwisselende blokken op verschillende snelheden. Vergelijk tests met dezelfde netwerkregels of volg de bijschrijvingen over veel blokken. |
| **GPU-zelftest mislukt of de pool wijst elke share af** | Controleer de geselecteerde GPU en de dataset. Lees de eerste gemelde afwijking voordat je verdergaat. |
| **Saldo toont onbevestigde NEB** | Suprnova schrijft de blokbeloning bij één bevestiging bij en maakt het tegoed bij 101 bevestigingen uitbetaalbaar. |
| **Uitbetaalbaar saldo bereikt 0.01 NEB** | Kijk bij de standaardinstellingen uit naar de volgende uitbetalingsronde, die elk uur volgens UTC plaatsvindt. De ontvangers delen de netwerkkosten. |

Suprnova vermeldt een **poolvergoeding van 1%** en een **NEB-ontwikkelaarsvergoeding van 0%** voor Suprminer. Tijdens de eerste periode van de bloksubsidie gaan 19 van de 20 nieuw uitgegeven NEB per blok naar de miner of pool. Volgens de consensusregels gaat één NEB naar het project. Suprnova houdt de transactiekosten van het blok. [Poolkosten, bevestigingen en uitbetalingsvoorwaarden](https://neb.suprnova.cc/)

## Beslis of je doorgaat met minen

Stop een test op de voorgrond met **Ctrl+C**. Noteer de meettijdstippen, het begin- en eindsaldo, de uitbetalingen en het energieverbruik. Een energiemeter aan het stopcontact meet ook het verbruik van de ventilatoren en de verliezen in de voeding. Die kosten wegen vooral mee als de dagelijkse marge klein is. Zie voor een uitgewerkt rekenvoorbeeld [de winstgevendheid van NEB tegenover Pearl op drie RTX 3070-kaarten](/articles/neb-vs-pearl-rtx-3070-mining-profitability/). Lees voor achtergrond over Kepler en TESS [wat het trainingsbewijs van NEB oplevert](/articles/neb-blockchain-proof-of-training/).
