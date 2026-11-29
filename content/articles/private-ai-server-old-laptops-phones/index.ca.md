---
title: "Quins portàtils, ordinadors i telèfons antics val la pena fer servir per a la IA privada?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Fes una prova de rendiment amb un ordinador antic, decideix quan convé assignar les tasques d’IA a dispositius diferents o repartir-hi un model i comprova la privadesa, l’estat de la bateria i el cost de l’electricitat abans de posar en marxa un servidor a casa."
genre: ["IA local", "Laboratori domèstic"]
tags: ["inferència local", "maquinari reutilitzat", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Un telèfon envia una petició de xat a un ordinador de sobretaula mentre un portàtil s’encarrega d’una transcripció independent."
coverCaption: ""
---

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

## Engega un xat local a l’equip més potent

Fes servir la compilació oficial de llama.cpp per al teu sistema operatiu i maquinari. Tria un **fitxer GGUF petit d’un model ajustat per seguir instruccions** amb una llicència que permeti l’ús que en vols fer. El format GGUF empaqueta el model per als entorns d’execució compatibles. Amb `llama-server` disponible al PATH, carrega el fitxer local des d’un terminal. [Documentació del servidor de llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Amb la configuració predeterminada, el servidor escolta a l’adreça de bucle local. Obre l’adreça local que es mostra en iniciar-lo en un navegador **del mateix ordinador** i envia-hi una instrucció breu. Atura el servidor que s’executa en primer pla amb `Ctrl+C` abans de fer una prova de rendiment amb la mateixa GPU. Si el model es queda sense memòria, reinicia el servidor amb un model més petit o limita el context a 2048 tokens amb `llama-server -m /path/to/model.gguf -c 2048`. Deixa marge dins d’aquest límit tant per a la instrucció com per a la resposta.

## Mesura per separat la velocitat interactiva i el rendiment per lots

Si ja tens una compilació de llama.cpp i un model local en format GGUF, l’eina de proves de rendiment del projecte avalua per separat el processament de l’entrada i la generació de la sortida. Substitueix la ruta d’exemple que hi ha a continuació. Aquest exemple documentat fa servir 512 tokens d’entrada, 128 tokens de sortida i cinc repeticions. [Opcions de llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Anota la **velocitat de processament de l’entrada** (`pp`) i la **velocitat de generació** (`tg`). Després, cronometra la teva petició real. Mesura quant de temps passa des que l’envies fins que apareix el primer token i fins que s’acaba la resposta. Un model que genera quatre tokens per segon necessita uns 64 segons per escriure una resposta de 256 tokens *un cop comença la generació*. Una entrada llarga o la càrrega en fred del model allarga l’espera fins a la primera paraula. Per a una cua nocturna, compara quantes tasques es completen amb un resultat aprofitable cada hora. Una resposta ràpida amb codi que no funciona encara s’ha de tornar a generar.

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
