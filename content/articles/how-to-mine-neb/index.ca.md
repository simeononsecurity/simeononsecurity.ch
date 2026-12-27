---
title: "Com minar NEB a Linux amb una GPU NVIDIA i Suprnova"
date: 2026-11-28
lastmod: 2026-12-27
toc: true
draft: false
description: "Mina NEB a Linux amb una GPU NVIDIA. Compara les adreces TLS, les comissions i els mínims de pagament de Suprnova, HeroMiners, 2Miners i LuckyPool."
genre: ["Mineria amb GPU", "Linux"]
tags: ["mineria de NEB", "Neural Engine Byte", "Suprminer", "Suprnova", "RTX 3070", "pagaments de grups de mineria"]
cover: "/img/cover/neb-gpu-pool-payout.webp"
coverAlt: "Tres passos de la mineria de NEB en un grup, des d’una contribució de la GPU fins a l’abonament al saldo del grup i el pagament a la cartera."
coverCaption: ""
---

**Per minar Neural Engine Byte (NEB) a Linux, indica a Suprminer la teva adreça pública de recepció de NEB i connecta’t al port TLS 7806 del grup de mineria de Suprnova.** El primer senyal útil és que el programa de mineria mostri una contribució acceptada. El segon és que al grup hi aparegui un treballador associat a la mateixa adreça. Tres GeForce RTX 3070 van superar totes dues comprovacions en la nostra prova del novembre de 2026. La prova va utilitzar Suprminer v1.9.63 abans de l’actualització de la xarxa del desembre. [Guia de configuració de Suprnova](https://neb.suprnova.cc/StartMining.html)

## Punts clau

- Dona al grup només la teva **adreça pública de recepció**. Desa el fitxer xifrat de la cartera i la contrasenya en un ordinador de confiança.
- Comprova que hi hagi **una contribució acceptada per cada GPU seleccionada** i verifica el nom del treballador a Suprnova.
- Compara les [adreces dels pools de NEB](#compare-neb-mining-pools) abans de triar-ne un de reserva.
- Segueix les recompenses **des que estan pendents de confirmació fins que queden disponibles per al pagament** abans de comptar les monedes que pots gastar.

## Abans de començar

- **Maquinari i temps.** Aquesta guia fa servir Linux x86-64 i una NVIDIA RTX 3070. La versió concreta del programa de mineria és compatible amb les GTX de la sèrie 16 i les RTX de les sèries 20 a 50 i recomana el controlador NVIDIA 610 o posterior. Si el controlador funciona, preveu entre 15 i 30 minuts per a la configuració, més el temps necessari per obtenir contribucions i rebre el pagament. Necessites accés a un intèrpret d’ordres i a directoris on tinguis permís d’escriptura. Executa el programa de mineria com a usuari sense privilegis.
- **Cartera i programari.** El projecte NEB proporciona la cartera. Suprnova distribueix Suprminer per separat. Desa les dues descàrregues en directoris diferents per mantenir separats els fitxers de sumes de verificació. [Versió publicada de la cartera NEB](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) · [Versió de Suprminer utilitzada a continuació](https://github.com/ocminer/suprminer/releases/tag/v1.9.120)
- **Selecció de targetes.** Executa `nvidia-smi -L` i anota l’UUID de cada GPU reservada per a aquesta prova. Atura abans les altres càrregues de treball d’aquestes targetes. L’exemple d’ordres de més avall fa servir una sola GPU. El grup admet diverses GPU sota un mateix treballador. [Guia de NEB per a Suprminer](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

## 1. Crea una cartera i desa l’adreça de recepció

En un ordinador de confiança, baixa el **paquet de la cartera NEB 1.2.0** per al teu sistema operatiu. Per al paquet de Linux, la publicació inclou una clau de signatura, una llista signada de sumes de verificació i una signatura de l’arxiu. Compara l’empremta digital de la clau amb la de les instruccions de publicació del projecte, verifica la signatura i l’arxiu i, després, extreu el contingut del paquet. La cartera i el programa de mineria poden funcionar en ordinadors diferents. [Versió de la cartera i instruccions de verificació](https://github.com/SilasEigen/neb/blob/v1.2.0/README.md#releases)

La versió publicada de la cartera per a Linux x86-64 requereix **glibc 2.34 o posterior**. Comprova-ho amb `getconf GNU_LIBC_VERSION` a l’ordinador de la cartera. Per a Linux x86-64, posa l’arxiu, el fitxer `.sig` corresponent i `release-key.asc` de la [versió NEB 1.2.0](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) en un mateix directori. Mostra primer la clau.

```bash
gpg --show-keys --with-fingerprint release-key.asc
```

Compara l’empremta digital amb **EBF3 A9A0 37BC D121 0464 2A30 D7FC 5241 9E25 BBC4**, que figura a les instruccions de publicació del projecte. Continua només si coincideixen. Les ordres següents verifiquen la signatura separada de l’arxiu abans d’extreure’n el contingut.

```bash
wallet_archive=neb-1.2.0-linux-x86_64.tar.gz
gpg --import release-key.asc &&
  gpg --verify "$wallet_archive.sig" "$wallet_archive" &&
  tar -xzf "$wallet_archive"
```

Des del directori extret que conté `neb-wallet`, fes servir un nom de fitxer de cartera que encara no existeixi. El projecte documenta les ordres següents. Omet la creació si ja tens una cartera de la xarxa principal de NEB.

```bash
umask 077
./neb-wallet --wallet wallet.txt new
./neb-wallet --wallet wallet.txt address
```

**Fes una còpia de seguretat del fitxer xifrat de la cartera i de la contrasenya.** Copia a l’equip de mineria només l’adreça pública que comença per `neb1`. Suprnova fa servir l’adreça com a compte. La contrasenya de mineria `x` que apareix més avall és un valor de farciment per al grup. [Documentació de la cartera NEB](https://github.com/SilasEigen/neb/blob/v1.2.0/docs/testnet.md#wallet) · [Configuració de Suprnova](https://neb.suprnova.cc/StartMining.html)

## 2. Verifica Suprminer i comprova el conjunt de dades

Fes servir **Suprminer v1.9.79 o posterior** amb NVIDIA a la xarxa actual. A partir del bloc 30420, el 9 de desembre de 2026, cada intent de minatge de NEB utilitza els dos models, Kepler i TESS. [Notes de Suprminer sobre l’actualització de la xarxa](https://github.com/ocminer/suprminer/releases/tag/v1.9.79)

En un directori buit de l’equip de mineria, baixa `suprminer-1.9.120-linux-x86_64.tar.gz` de la [pàgina de descàrrega de Suprminer v1.9.120](https://github.com/ocminer/suprminer/releases/tag/v1.9.120). La suma de verificació de més avall correspon **només a aquesta compilació per a Linux amb NVIDIA**. Si la verificació falla, atura’t abans d’extreure el contingut. Si fas servir una altra versió, obtén la suma de verificació del fitxer concret que hagis baixat. [Suma de comprovació SHA-256 publicada](https://github.com/ocminer/suprminer/releases/download/v1.9.120/suprminer-1.9.120-linux-x86_64.tar.gz.sha256)

```bash
archive=suprminer-1.9.120-linux-x86_64.tar.gz
printf '%s  %s\n' \
  dfd8e43ec85fb52f838008e9ed9acb2d28e5f7f80bd1b03468758d0adfc16362 \
  "$archive" | sha256sum --check --strict - &&
  tar -xzf "$archive" &&
  cd suprminer-1.9.120
```

Configura l’UUID de la GPU que mostra `nvidia-smi -L`. Suprminer v1.9.120 baixa i verifica `neb-datasets.bin` el primer cop que s’executa. Per fer una instal·lació sense connexió, copia el **conjunt de dades de la xarxa principal de 16 087 037 bytes** al directori que conté el binari o passa l’opció `--neb-dataset /path/to/neb-datasets.bin`. La prova d’autodiagnòstic compara els resultats de la GPU amb els resultats de referència de la CPU per a totes dues càrregues de treball i, tot seguit, finalitza. [Publicació del conjunt de dades](https://github.com/SilasEigen/neb/releases/tag/v1.0.1) · [Prova d’autodiagnòstic del programa de mineria i opcions sense connexió](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

```bash
export CUDA_VISIBLE_DEVICES='GPU-REPLACE-WITH-YOUR-UUID'
./suprminer-neptune -a neb -d 0 --neb-test
```

## 3. Connecta’t al grup i verifica el treballador

Substitueix l’adreça de més avall per la teva adreça de recepció i conserva el sufix `.rig01` com a etiqueta del treballador. Inicia el programa en primer pla per veure els errors de connexió. **El port 7806 serveix per minar en grup amb una connexió xifrada. El port 7807 selecciona la mineria en solitari**, que segueix un patró de pagaments diferent. [Ports i configuració de Suprnova](https://neb.suprnova.cc/StartMining.html)

```bash
./suprminer-neptune -a neb -d 0 \
  -o stratum+ssl://neb.suprnova.cc:7806 \
  -u YOUR_NEB_ADDRESS.rig01 -p x
```

Aquí `-a` selecciona NEB, `-d` selecciona la GPU visible, `-o` indica el punt de connexió del grup i `-u` especifica l’adreça i el nom del treballador. Si la prova amb una sola targeta funciona, veuràs que la GPU 0 accepta feina i que apareix un treballador anomenat `rig01` associat a la teva adreça.

Per a la prova amb tres targetes, vam fer visibles els tres UUID seleccionats mitjançant una llista separada per comes a `CUDA_VISIBLE_DEVICES` i vam fer servir `-d 0,1,2`. Aquests números corresponen, en ordre, a les posicions de la llista visible. Totes tres targetes van enviar contribucions que el grup va acceptar. **Comprova el recompte de contribucions acceptades de cada targeta** i, després, enganxa l’adreça pública *sense* el sufix del treballador al [tauler de treballadors de Suprnova](https://neb.suprnova.cc/YourStats.html).

### Compara els pools de mineria de NEB {#compare-neb-mining-pools}

Tria un servidor TLS proper per minar en grup. Els operadors publicaven aquests paràmetres el 27 de desembre de 2026. Els quatre ports de l’exemple van completar una connexió TLS. La prova del novembre es va fer amb Suprnova. Encara cal verificar l’acceptació de contribucions i els pagaments dels altres pools amb una prova de mineria.

| Pool | Adreça TLS de mineria en grup | Comissió del pool | Pagament mínim en NEB |
|---|---|---|---|
| [Configuració de Suprnova](https://neb.suprnova.cc/StartMining.html) | `stratum+ssl://neb.suprnova.cc:7806` | 1% | 0.01 NEB |
| [Configuració de HeroMiners](https://neb.herominers.com/how-to-mine-neb/) | `stratum+ssl://us2.neb.herominers.com:1120` | 1% | 1 NEB |
| [Configuració de 2Miners](https://neb.2miners.com/help#servers-ssl) | `stratum+ssl://us-neb.2miners.com:19494` | 1% | [1 NEB](https://neb.2miners.com/) |
| [Configuració de LuckyPool](https://neb.luckypool.io/how-to-mine) | `stratum+ssl://eu.lproute.com:3370` | 1% | [1 NEB](https://luckypool.io/neb) |

HeroMiners accepta l’adreça NEB com a identificador sense registre. Ofereix mineria en grup i individual, amb pagaments de NEB cada hora quan el saldo disponible arriba a 1 NEB. Per comparar amb la taula, tria la mineria en grup. [Comissions i pagaments de HeroMiners](https://neb.herominers.com/)

Per canviar de pool manualment, atura el miner i substitueix el valor de `-o` per l’adreça TLS del nou pool si admet Suprminer. Segueix la guia del pool per al format de l’adreça, el sufix del treballador i la contrasenya. Si recomana un altre miner, fes servir una versió compatible amb l’actualització del desembre. Després de reiniciar-lo, espera fins que el registre mostri una contribució acceptada i cerca la teva adreça pública al tauler del nou pool. Cada pool porta un saldo separat. Abans de canviar, comprova el saldo anterior i el mínim de pagament corresponent.

## 4. Segueix la primera contribució fins al pagament

Aquests passos de pagament corresponen a Suprnova.

| Què veus | Què has de comprovar |
|---|---|
| **El recompte de contribucions acceptades puja i el saldo encara és buit** | Una contribució registra la feina feta. Suprnova assigna recompenses quan el grup troba blocs i les reparteix segons les últimes N contribucions (PPLNS). |
| **La taxa de hash difereix dels resultats del novembre** | Abans del bloc 30420, Kepler i TESS funcionaven en blocs alterns a velocitats diferents. Compara proves amb les mateixes regles de xarxa o segueix els abonaments al llarg de molts blocs. |
| **La prova d’autodiagnòstic de la GPU falla o el grup rebutja totes les contribucions** | Comprova la GPU seleccionada i el conjunt de dades. Llegeix la primera discrepància que s’indiqui abans de continuar. |
| **El saldo mostra NEB pendents de confirmació** | Suprnova abona la recompensa d’un bloc quan arriba a una confirmació i la deixa disponible per al pagament quan arriba a 101. |
| **El saldo disponible per al pagament arriba a 0.01 NEB** | Amb la configuració predeterminada, comprova la pròxima tanda de pagaments, que s’executa cada hora en UTC. Els destinataris es reparteixen la comissió de xarxa. |

Suprnova indica una **comissió del grup de l’1%** i una **comissió del 0% del desenvolupador de Suprminer en minar NEB**. Durant el període inicial de subvenció per bloc, 19 dels 20 NEB de nova emissió de cada bloc van al miner o al grup, i un va al projecte segons les regles de consens. Suprnova es queda les comissions de les transaccions del bloc. [Comissions del grup, maduració i condicions de pagament](https://neb.suprnova.cc/)

## Decideix si vols continuar minant

Atura una prova en primer pla amb **Ctrl+C**. Anota les hores d’observació, els saldos inicial i final, els pagaments i el consum d’energia. Un mesurador connectat a l’endoll inclou el consum dels ventiladors i les pèrdues de la font d’alimentació. Aquests costos pesen més quan el marge diari és petit. Per veure un exemple amb els càlculs detallats, consulta [la comparativa de rendibilitat de NEB i Pearl amb tres RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/). Per obtenir més context sobre Kepler i TESS, consulta [què produeix la prova d’entrenament de NEB](/articles/neb-blockchain-proof-of-training/).
