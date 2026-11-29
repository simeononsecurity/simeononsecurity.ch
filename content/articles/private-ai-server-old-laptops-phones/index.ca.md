---
title: "Quins portàtils, ordinadors i telèfons antics val la pena fer servir per a la IA privada?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Fes servir llama.cpp RPC per encabir un model entre dos ordinadors, compara les opcions amb Ollama i mesura la velocitat de processament dels prompts, el marge de memòria i el consum elèctric amb el maquinari que tens de sobres."
genre: ["IA local", "Laboratori domèstic"]
tags: ["inferència local", "maquinari reutilitzat", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Un telèfon envia una petició de xat a un ordinador de sobretaula mentre un portàtil s’encarrega d’una transcripció independent."
coverCaption: ""
---

**Un sol model repartit entre dos ordinadors?** Executa `llama-server` a l’ordinador que té el fitxer del model i un procés de treball de llama.cpp RPC a l’altre. El node de treball allotja una part del model i fa els càlculs amb el seu propi maquinari. Amb la versió estàndard d’Ollama, un segon servidor et dona un altre lloc on enviar una petició sencera. Tria segons què et falti: espai per a un model, temps per llegir un prompt llarg o capacitat per atendre un segon usuari.

**Comença per l’ordinador més ràpid que ja tens.** Prova una instrucció real amb un model local i, després, decideix quin problema resoldria un segon dispositiu. Un portàtil de recanvi justifica el seu consum elèctric si acaba les transcripcions mentre el de sobretaula s’encarrega del xat. Repartir un model entre tots dos equips té sentit si cap dels dos té prou memòria disponible i el model repartit encara respon prou de pressa per a la teva tasca. Sovint, un telèfon antic fa bon servei com a client.

## Comprova què cap en un sol dispositiu

Tres telèfons de 8 GB i un portàtil de 16 GB sumen **40 GB de RAM instal·lada**. Una aplicació que s’executa al portàtil només té accés a la memòria del portàtil. El sistema operatiu i els altres programes en necessiten una part. L’entorn d’execució del model necessita espai per als pesos, les memòries intermèdies temporals i una memòria cau de claus i valors que desa informació sobre els tokens anteriors. Les converses més llargues i un nombre més alt d’usuaris simultanis augmenten aquests requisits. Encara que el fitxer del model ocupi menys que la RAM instal·lada, prova de carregar-lo amb la longitud de context que preveus fer servir. [Mida del model, context i memòria](/articles/local-ai-model-gpu-context-guide/)

| Maquinari que ja tens | Primera tasca per provar |
|---|---|
| **Ordinador d’oficina o portàtil antic** | Carrega un model quantificat petit en local. Cronometra quant triga a resumir un document que fas servir sovint. |
| **Ordinador de sobretaula per a videojocs** | Comprova si l’entorn d’execució instal·lat reconeix la GPU. Controla l’ús de la memòria de la GPU i de la RAM del sistema mentre carregues el model. |
| **Telèfon de recanvi** | Fes servir el navegador com a client de xat o executa una tasca petita sense connexió. Comprova l’estat de la bateria abans de deixar el dispositiu endollat. |
| **Segon ordinador amb prou capacitat** | Assigna-li una tasca pròpia, com ara transcriure, generar representacions vectorials per a cerques o executar una segona còpia del model de xat. |

La quantificació desa els pesos amb menys precisió per reduir la memòria que ocupen. Un model de barreja d’experts fa servir un subconjunt dels pesos dels seus experts per a cada token, però l’entorn d’execució encara necessita accés a la resta d’experts. Descarregar part del model a la CPU o recórrer a l’emmagatzematge durant la càrrega permet estalviar memòria de la GPU a canvi de temps de transferència. Prova exactament el fitxer del model, la compilació de l’entorn d’execució i la mida del context que vols fer servir abans de comprar un adaptador, un commutador de xarxa o una GPU. [Inferència amb llama.cpp i motors d’execució per a diferents tipus de maquinari](https://github.com/ggml-org/llama.cpp)

### Quanta memòria extra et donaria un segon ordinador?

Pren **Qwen2.5-14B-Instruct** com a exemple per calcular la memòria necessària. El seu fitxer GGUF en Q4_K_M ocupa 8,99 GB al disc, uns 8,37 GiB. Una GPU de 8 GiB ja es queda curta només amb el fitxer. Comença mesurant per separat la VRAM lliure i la RAM del sistema lliure a cada ordinador. En un dispositiu amb memòria unificada, la CPU i la GPU comparteixen la mateixa memòria. Si la comptes per a totes dues, dobles la capacitat aparent. [Mides dels fitxers quantificats](https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF)

La longitud del context modifica la memòria necessària. Aquest model té 48 capes, vuit caps de clau i valor i 128 valors per cap (5.120 dimensions ocultes dividides entre 40 caps d’atenció). Amb claus i valors de 16 bits, la memòria cau d’un token ocupa aproximadament **192 KiB**: dues matrius × 48 capes × vuit caps × 128 valors × dos bytes. Per a una sola seqüència, 2.048 tokens necessiten uns 0,375 GiB de memòria cau. Amb 8.192 tokens, la memòria cau en necessita 1,5 GiB. Si hi sumes la mida del fitxer, obtens unes estimacions de **8,75 GiB i 9,87 GiB**, sense comptar els buffers de càlcul, les reserves de memòria ni el sistema operatiu. Amb altres models i formats de memòria cau, el càlcul varia. [Configuració del model Qwen](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/config.json)

A l’exemple amb el context més llarg, un ordinador de sobretaula amb 6 GiB lliures a la GPU i un node de treball amb 4 GiB lliures només deixen un marge d’uns 0,13 GiB. Prova un context més curt o posa algunes capes a la RAM de l’amfitrió i torna a mesurar. Un ThinkPad W530 amb 32 GB de DDR3, una Quadro K2000M de 2 GB i un SSD planteja una altra qüestió. Comença fent inferència amb la CPU i anota les velocitats de processament del prompt i de generació de la resposta. Comprova si la Quadro figura a la llista de dispositius del motor d’inferència abans de comptar-hi cap quantitat de VRAM. Si la CPU triga massa a llegir documents llargs per fer-los servir al xat, prova de generar un resum durant la nit abans d’afegir el portàtil com a node de treball RPC. [Configuració del ThinkPad d’un lector](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgwZYb8YZC2moIbSHPV4AaABAg)

{{< figure src="qwen-14b-context-memory.webp" alt="Els pesos de Qwen2.5-14B i la memòria cau F16 necessiten uns 8,75 GiB amb 2.048 tokens i 9,87 GiB amb 8.192 tokens, sense comptar els buffers de càlcul." >}}

## Engega un xat local a l’equip més potent

Fes servir la compilació oficial de llama.cpp per al teu sistema operatiu i maquinari. Tria un **fitxer GGUF petit d’un model ajustat per seguir instruccions** amb una llicència que permeti l’ús que en vols fer. El format GGUF empaqueta el model per als entorns d’execució compatibles. Amb `llama-server` disponible al PATH, carrega el fitxer local des d’un terminal. [Documentació del servidor de llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Amb la configuració predeterminada, el servidor escolta a l’adreça de bucle local. Obre l’adreça local que es mostra en iniciar-lo en un navegador **del mateix ordinador** i envia-hi una instrucció breu. Atura el servidor que s’executa en primer pla amb `Ctrl+C` abans de fer una prova de rendiment amb la mateixa GPU. Si el model es queda sense memòria, reinicia el servidor amb un model més petit o limita el context a 2048 tokens amb `llama-server -m /path/to/model.gguf -c 2048`. Deixa marge dins d’aquest límit tant per a la instrucció com per a la resposta.

### Connecta un segon ordinador a llama-server

Fes servir dos ordinadors de confiança amb la mateixa revisió de llama.cpp. Les ordres següents corresponen a la revisió del projecte original que es va consultar el 28 de novembre de 2026. Són exemples de la documentació. Compila llama.cpp en tots dos ordinadors amb `-DGGML_RPC=ON` i el motor de càlcul corresponent al seu maquinari, com ara `-DGGML_CUDA=ON` per a una GPU NVIDIA compatible. L’executable del node de treball en aquesta revisió és `ggml-rpc-server`. Per defecte, posa a disposició els acceleradors compatibles o, si no n’hi ha cap, un dispositiu de CPU. Fes servir el node de treball amb CPU per fer proves amb la RAM lliure del sistema. Mantén el GGUF a l’amfitrió principal. [Guia de compilació i ús d’RPC per a aquesta revisió](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/rpc/README.md)

**Al node de treball**, executa l’ordre següent des del directori de compilació. Comprova al registre d’arrencada que el servei escolta a la interfície de bucle local i que hi apareixen el nom del dispositiu i la memòria lliure que esperaves. L’opció `-c` del node de treball desa els tensors grans al seu disc per a càrregues posteriors. Fes servir un ordinador de confiança amb espai per a la memòria cau.

```bash
./bin/ggml-rpc-server -c
```

**A l’amfitrió principal**, redirigeix un port local per SSH. Substitueix `user@worker.example` per les teves dades de connexió SSH al node de treball. Deixa aquest terminal obert. El trànsit de la prova viatja per TCP dins de la connexió SSH. El servei RPC continua escoltant a la interfície de bucle local del node de treball. El projecte RPC descriu el motor com a experimental i inadequat per a xarxes obertes o entorns sensibles. [Redirecció local de ports amb SSH](https://man.openbsd.org/ssh.1#L)

```bash
ssh -NT -o ExitOnForwardFailure=yes \
  -L 127.0.0.1:50053:127.0.0.1:50052 user@worker.example
```

**En un segon terminal de l’amfitrió principal**, inicia el servidor amb RPC activat i amb el mateix GGUF que has fet servir a la prova de rendiment local. Aquí `-c 2048` fixa la longitud del context. El mode per capes (layer mode) assigna parts successives del model als dispositius seleccionats. L’amfitrió principal serveix la interfície de xat.

```bash
llama-server -m /path/to/model.gguf -c 2048 -ngl 99 \
  --split-mode layer --rpc 127.0.0.1:50053
```

Busca assignacions de buffers remots als registres d’arrencada i comprova que l’ús de memòria del node de treball augmenta quan es carrega el model. Envia el mateix prompt que a la prova amb un sol amfitrió. Si el dispositiu remot no hi apareix, comprova el túnel, les dues compilacions i el registre d’arrencada del node de treball. Si un node lent rep massa capes, revisa l’ordre dels dispositius i prova una proporció diferent amb `--tensor-split`. Per defecte, la memòria disponible determina quina part rep cada dispositiu. Compara les velocitats de processament del prompt i de generació després de cada canvi. Amb la memòria cau del node ja escalfada, t’estalvies transferir els pesos durant la càrrega. Cada token generat continua depenent de les capes remotes. [Opcions del servidor per seleccionar dispositius i repartir el model](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/server/README.md)

### Què canvia si prefereixes Ollama?

| El teu maquinari o càrrega de treball | Configuració per comparar |
|---|---|
| **Dues GPU en un ordinador** | La versió estàndard d’Ollama prioritza una sola GPU quan el model hi cap i reparteix els models més grans entre les GPU disponibles a l’amfitrió. Executa `ollama ps` amb el model carregat per veure com es distribueix entre la CPU i la GPU. |
| **Dos ordinadors, dues peticions independents** | Executa un model complet a cada servidor Ollama. Envia el xat a l’ordinador de sobretaula i les peticions de resum al portàtil, o fes servir el mateix model a tots dos per atendre usuaris simultàniament. Si configures el client perquè apunti a l’altre servidor, canvia l’amfitrió que respon. |
| **Dos ordinadors, un model massa gran per a un de sol** | La distribució entre diverses GPU que documenta la versió estàndard d’Ollama es limita a un sol servidor. Fes servir llama.cpp RPC per repartir un GGUF o avalua un fork d’Ollama de tercers amb suport per a clústers i compara’n el rendiment amb la prova local de referència. El projecte original fa un seguiment separat de la inferència amb diversos amfitrions. |

La diferència es veu en les proves d’un fork d’Ollama amb suport per a clústers, fetes amb dos GX10 de 128 GB connectats per un enllaç de 200 Gb/s. GPT-OSS 120B cabia en un sol ordinador. Amb 512 tokens de prompt, 128 tokens generats i un context configurat a 32.768 tokens, els responsables del fork van mesurar **42,7 tokens de sortida/s en un sol amfitrió, 33,8 amb repartiment per capes i 58,1 amb paral·lelisme tensorial**. Les càrregues en fred van trigar 18, 78 i 86 segons, respectivament. Un model DeepSeek de 156 GB superava la memòria d’un sol amfitrió i va arribar a 14,5 tokens de sortida/s amb les capes repartides entre tots dos. Aquestes velocitats en calent són mitjanes de tres execucions, amb una altra càrrega de treball al primer ordinador. Una xarxa Ethernet domèstica i unes GPU diferents entre si requereixen una prova pròpia. [Preguntes freqüents d’Ollama sobre la distribució dels models](https://docs.ollama.com/faq) · [Petició de suport per a diversos amfitrions al projecte original](https://github.com/ollama/ollama/issues/4643) · [Fork amb suport per a clústers i condicions de les proves](https://github.com/shadoq/ollama-cluster/blob/51dce676d5f6792aa86a1c3d7bfdad9c05184e7e/docs/cluster.md)

## Mesura per separat la velocitat interactiva i el rendiment per lots

Si ja tens una compilació de llama.cpp i un model local en format GGUF, l’eina de proves de rendiment del projecte avalua per separat el processament de l’entrada i la generació de la sortida. Substitueix la ruta d’exemple que hi ha a continuació. Aquest exemple documentat fa servir 512 tokens d’entrada, 128 tokens de sortida i cinc repeticions. [Opcions de llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Anota la **velocitat de processament de l’entrada** (`pp`) i la **velocitat de generació** (`tg`). Després, cronometra la teva petició real. Mesura quant de temps passa des que l’envies fins que apareix el primer token i fins que s’acaba la resposta. Un model que genera quatre tokens per segon necessita uns 64 segons per escriure una resposta de 256 tokens *un cop comença la generació*. Una entrada llarga o la càrrega en fred del model allarga l’espera fins a la primera paraula. Per a una cua nocturna, compara quantes tasques es completen amb un resultat aprofitable cada hora. Una resposta ràpida amb codi que no funciona encara s’ha de tornar a generar.

### Mesura quant han d’esperar els usuaris

Mantén fixos el fitxer del model, la quantificació, el context, el prompt i la longitud de resposta demanada. Executa la mateixa càrrega de treball primer en un sol amfitrió i després a través de la xarxa. Repeteix la prova amb un prompt nou de longitud comparable perquè la memòria cau del prompt no amagui el cost de llegir text nou. Desa per separat el resultat d’una execució en fred i calcula després la mediana de cinc execucions en calent. Si hi ha diversos usuaris, registra tant la taxa total de processament com el temps d’espera de cadascú. [Observació d’un lector sobre el processament dels prompts](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxqQhXdpZdENMwp0EN4AaABAg)

| Mesura | Com interpretar-la |
|---|---|
| **Temps fins al primer token** | Temps des que s’envia la petició fins que arriba el primer fragment de text en flux. Una càrrega en fred, una cua i un prompt llarg allarguen l’espera. |
| **Tokens de prompt i de sortida per segon** | Amb Ollama, per a un prompt del qual no hi ha cap token a la memòria cau, divideix `prompt_eval_count` per `prompt_eval_duration`. Per a la sortida, divideix `eval_count` per `eval_duration`. Multiplica el quocient per mil milions en tots dos casos, perquè les durades s’expressen en nanosegons. |
| **Pics de memòria i ús de l’espai d’intercanvi** | Registra els pics d’ús de RAM i de VRAM per dispositiu, així com l’activitat d’intercanvi durant la generació. Segons PhoneBorg, calien 14,5 GB i hi havia 15,1 GB lliures entre dos telèfons. Quan un dels telèfons va fer servir entre 1 i 2,5 GB d’espai d’intercanvi, la velocitat de generació va baixar de 2,4 a 0,26 tokens/s. |
| **Càrrega en fred, recàrrega en calent i energia** | Anota per separat el temps de càrrega en segons. A 1 Gb/s, enviar 8 GiB triga uns 69 segons fins i tot a la velocitat nominal de l’enllaç, sense comptar la sobrecàrrega del protocol. Per obtenir l’energia per tasca completada, mesura el consum dels dos ordinadors a l’endoll amb la mateixa càrrega de treball. |

Suposa que un document aporta 4.000 tokens nous al prompt i que la resposta en fa servir 200. A 100 tokens de prompt/s i 10 tokens de sortida/s, llegir el document triga 40 segons i escriure la resposta, 20. Doblar la velocitat de generació estalvia 10 segons. Doblar la velocitat de processament del prompt n’estalvia 20. Cap de les dues estimacions inclou el temps de cua ni el de càrrega. A Ollama, el camp `load_duration` indica el temps de càrrega. Mesura des del client el temps fins al primer token amb una petició de resposta en flux. [Camps de temporització d’Ollama](https://docs.ollama.com/api/generate) · [Mesures de PhoneBorg amb pressió sobre la memòria](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-draft-on-the-host)

## Assignar tasques independents o repartir un sol model?

{{< youtube id="HacERJp2D9o" enable="true" title="No llencis el telèfon vell, incorpora’l al teu sistema d’IA local" >}}

**L’encaminament de peticions** envia cada tasca sencera a un sol dispositiu. Per exemple, un portàtil antic transcriu una entrevista mentre l’ordinador de sobretaula resumeix l’enregistrament anterior. Per atendre diversos usuaris del xat alhora, Open WebUI admet diversos servidors Ollama. Si els identificadors dels models coincideixen, Open WebUI tria un servidor per a cada petició. Fes servir la mateixa versió i quantificació del model en tots dos servidors si els usuaris esperen respostes coherents. L’encaminament augmenta la capacitat per fer feina en paral·lel. Cada resposta es genera a la velocitat del servidor triat per a la petició corresponent. [Connexions d’Open WebUI amb Ollama](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-ollama/)

**El repartiment per capes** distribueix un sol model entre diversos equips. Per generar una sola resposta, els valors intermedis passen per la xarxa a mesura que els grups successius de capes processen cada token. Un node de processament lent o un enllaç amb molta latència fa esperar l’usuari a cada traspàs. **El paral·lelisme de tensors** reparteix entre els nodes les operacions dins de cada capa i requereix comunicacions freqüents. Els processadors de prestacions similars i les connexions per cable fiables són un punt de partida més adequat per a aquest disseny. [Motor RPC de llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/rpc/README.md) · [Distributed Llama](https://github.com/b4rtaz/distributed-llama)

Les proves de rendiment de dos projectes mostren per què el nombre de dispositius, per si sol, aporta poca informació. Compara les files *dins de cada prova*. Els projectes van fer servir models, motors d’execució i maquinari diferents.

| Projecte i model | Tokens generats per segon |
|---|---|
| **PhoneBorg**, Qwen3-30B-A3B-Instruct-2507, UD-Q3_K_XL, per USB | Dos telèfons, **2.57**. Cinc telèfons, **1.66**. Els dispositius addicionals també van allargar el temps de càrrega en fred de 6.6 a 10.7 minuts. |
| **Distributed Llama v0.12.3**, Llama 3.2 3B Instruct Q40 en plaques Raspberry Pi 5 de 8 GB | Una placa, **5.95**. Dues, **10.33**. Quatre, **13.68**. Cada execució va processar 19 tokens d’entrada i en va generar 77. |

La configuració de cinc telèfons va donar més memòria total al model i va reduir la velocitat de generació al voltant d’un 35% respecte de la parella més ràpida. Quatre plaques Pi equivalents van generar tokens a unes 2.3 vegades la velocitat d’una sola placa. Si el model cap al teu equip més ràpid, prova primer una segona tasca independent. Si el model no es carrega, compara el repartiment per cable amb l’ús d’un model més petit o amb la descàrrega de part del model a la CPU de l’equip més ràpid. [Mesuraments de PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-one-model-across-phones) · [Mesuraments de Distributed Llama](https://github.com/b4rtaz/distributed-llama/discussions/165)

### Tres maneres d’aprofitar el maquinari que tens de sobres

**Una GPU antiga en un segon PC.** Un usuari va executar Qwen2.5-72B-Instruct Q3_K_M repartit entre una RTX 3090 i una RTX 3060 connectades per Ethernet gigabit. Va informar de 20,7 GB a la 3090, 10,5 GB a la 3060 i uns 4,3 GB addicionals a la memòria de la CPU, amb una velocitat de generació de 3,76 tokens/s. Això equival a uns 53 segons per escriure 200 tokens un cop comença la generació. A la publicació principal, l’usuari no va indicar la longitud del prompt ni una revisió del servidor que permetés reproduir la prova. Pren-ho com un exemple de com encabir un model en maquinari heterogeni. [Configuració de l’usuari amb la 3090 i la 3060](https://www.reddit.com/r/LocalLLaMA/comments/1rml1x2/running_a_72b_model_across_two_machines_with/)

Un model de barreja d’experts ofereix una altra manera de provar com es distribueix el model. Mantén l’atenció i la seva memòria cau a l’amfitrió més ràpid i prova de moure els pesos d’alguns experts al node de treball més lent si la teva compilació permet assignar tensors a dispositius concrets. Fes servir els mateixos prompts i registra tant la velocitat de processament dels prompts com la de generació. La proposta no incloïa cap millora de velocitat mesurada ni cap assignació de tensors verificada per a un GGUF concret. [Debat sobre la distribució dels experts](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxFVFtBn78UzURVopd4AaABAg)

**Un telèfon com a node de treball del model.** La versió de PrivateLM amb suport per a clústers fa servir un coordinador Android i hi vincula telèfons o tauletes compatibles com a nodes de treball. El desenvolupador informa d’uns 4–5 tokens/s amb un model de 26B repartit entre quatre dispositius. La RAM dels telèfons, els límits de l’aplicació i la quantificació concreta determinen quin model hi cap. En un telèfon amb només 1 GB de RAM, comença mesurant una tasca de veu o de càmera per separat. Un usuari va indicar que aquestes tasques ja consumien gairebé tota la memòria disponible. [Versió de PrivateLM amb suport per a clústers](https://github.com/orailnoor/cross-platform-llm-client/releases/tag/1.0.7-cluster) · [Testimoni d’un usuari amb un telèfon amb poca memòria](https://www.youtube.com/watch?v=HacERJp2D9o&lc=Ugy7u4VW2ByjXSTon5t4AaABAg)

Per provar-ho amb 2 mòbils Android, segueix la [guia de PrivateLM per aparellar els mòbils, carregar el model i comprovar quina part n’allotja cadascun](/articles/run-one-llm-on-two-android-phones/).

**Un telèfon per llegir el prompt més de pressa.** El fork especialitzat de Backburner va connectar un Mac amb M4 Pro i 24 GB a un iPhone 17 Pro Max per USB-C a 10 Gb/s. Amb un context desat de 16.000 tokens, el projecte va mesurar que el Mac trigava 18,8 segons a llegir una ampliació de 2.000 tokens, i 13,1 segons amb el telèfon. En una prova de generació separada, amb un context d’entre 27.000 i 33.000 tokens, les velocitats van ser de 25,0 i 25,1 tokens/s. Si estàs revisant un document llarg, el guany és que esperes menys fins que apareix la primera paraula. [Condicions i resultats de les proves de Backburner](https://github.com/StayLameBro/backburner#results)

## Mantén l’accés privat i mesura el consum a l’endoll

**Comprova qui té accés a cada servei.** Per defecte, Ollama escolta a l’adreça de bucle local i la seva API local no demana autenticació. A Linux, comprova quins sòcols estan en escolta amb `ss -ltnp`. Per accedir-hi des de fora de casa, ofereix una interfície amb autenticació a través d’una VPN privada i restringeix l’accés als servidors de models que fa servir. Mantén els nodes experimentals de llama.cpp RPC fora de les xarxes obertes i allunyats de les dades sensibles. Comprova el model seleccionat, si hi ha un servei al núvol de reserva, els complements i els registres abans d’enviar documents privats. [Configuració de xarxa predeterminada d’Ollama](https://docs.ollama.com/faq) · [Autenticació de l’API d’Ollama](https://docs.ollama.com/api/authentication) · [Llista de comprovació de privadesa per a la IA local](/articles/local-ai-privacy-boundary/)

**Prova el telèfon com a client.** Configura una interfície HTTPS amb autenticació a l’equip amfitrió i mantén el servidor del model a l’adreça de bucle local. Connecta el telèfon a la teva xarxa privada, obre la interfície al navegador, inicia la sessió i selecciona el mateix model local. Envia una instrucció innòcua com ara «Digues el nom de tres arbres». Comprova que la petició aparegui al registre de l’equip amfitrió i que la resposta arribi al telèfon. [Configura l’accés privat a un servidor d’IA local (en anglès)](https://simeononsecurity.com/local-ai-secure-server-course/04-secure-server/)

**Mesura la potència a l’endoll, en repòs i sota càrrega.** Amb un preu orientatiu de $0.115/kWh, un ordinador de 20 W encès permanentment costa uns **$20.15 l’any** en electricitat. Un sistema que consumeixi una mitjana de 4 W a l’endoll i generi 4.5 tokens per segon trigaria unes **62 hores i gastaria $0.03** per generar un milió de tokens de sortida. L’exemple pressuposa una generació contínua i exclou el temps de càrrega del model i el temps en repòs. Si l’equip es manté encès per atendre unes quantes peticions cada vespre, el consum en repòs pesa més que un cost baix per token.

Si reutilitzes un telèfon en desús, prova-hi una tasca llarga amb la pantalla apagada. Quan falta memòria, Android n’allibera tancant processos de prioritat més baixa. Si un node deixa de funcionar a mitja tasca, una prova breu que dona una velocitat alta perd valor. [Gestió de la memòria a Android](https://developer.android.com/topic/performance/memory-management)

L’estat de la bateria també afecta el temps que el dispositiu es manté operatiu. Si la bateria s’infla o la pantalla se separa, cal recórrer al servei tècnic del fabricant o reciclar el dispositiu de manera responsable. Google Research va descriure una **prova pilot amb 20 telèfons** per qualificar treballs d’estudiants i una instal·lació prevista de 2000 telèfons a la UC San Diego. Els investigadors van extreure les plaques base i van retirar les bateries per fer servir les plaques al centre de dades. La prova pilot de qualificació aporta dades sobre la reutilització de components. Els resultats diuen ben poc sobre la velocitat d’un model de llenguatge en un telèfon intacte. [Projecte de Google Research amb telèfons en desús](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/) · [Indicacions de Google en cas de bateria inflada](https://support.google.com/pixelphone/answer/15738128?hl=en)

**Queda’t amb el dispositiu addicional si ara hi ha prou memòria per carregar un model, si dues tasques s’acaben abans o si l’equip més gran es manté en suspensió mentre un de més petit fa les tasques lleugeres.** Abans i després del canvi, anota la mateixa instrucció, la longitud de la sortida i la lectura del mesurador. Aquestes tres comprovacions et diran si la pròxima millora que et convé és un cable, més memòria o cap canvi.

## Referències

- [RepoChad, «No llencis el mòbil antic, incorpora’l al teu sistema d’IA local» (YouTube)](https://www.youtube.com/watch?v=HacERJp2D9o)
- [Metodologia i resultats de les proves de rendiment de PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md)
- [Prova de Distributed Llama amb una, dues i quatre plaques](https://github.com/b4rtaz/distributed-llama/discussions/165)
- [Documentació de les proves de rendiment de llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
- [Google Research, «Una plataforma de computació amb baixes emissions de carboni feta amb els teus telèfons en desús»](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/)
