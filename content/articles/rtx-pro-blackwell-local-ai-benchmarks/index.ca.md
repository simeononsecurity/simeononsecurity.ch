---
title: "Proves de rendiment de les NVIDIA RTX PRO Blackwell per a IA local: de 16 a 96 GB"
date: 2026-11-29
lastmod: 2026-11-29
toc: true
draft: false
description: "Compara cinc GPU RTX PRO Blackwell en tasques de xat local, generació de vídeo i execució simultània d’agents de programació. Mira en quins casos 24, 32, 48 i 96 GB de VRAM canvien el resultat."
genre: ["Maquinari per a IA", "IA local"]
tags: ["NVIDIA RTX PRO Blackwell", "proves de rendiment de GPU", "VRAM", "agents de programació", "generació de vídeo", "temps fins al primer token", "Qwen", "vLLM"]
cover: "/img/cover/rtx-pro-blackwell-local-ai-benchmarks.webp"
coverAlt: "Comparació de cinc targetes RTX PRO Blackwell per capacitat de memòria, dels 16 GB de la 2000 als 96 GB de la 6000."
coverCaption: ""
---

Per a una estació de treball dedicada al xat local i a la generació de vídeo, em quedaria amb la **RTX PRO 4500 de 32 GB**. La targeta de 24 GB ja podia executar un model de 27 mil milions de paràmetres amb una precisió de 4 bits. A la de 32 GB hi cabia la versió de 8 bits i va completar les nou tasques de vídeo. El salt a 48 GB no va permetre encabir cap model addicional dels vuit provats íntegrament a la memòria de la GPU, però va fer passar el nombre d’agents de programació simultanis de **nou a 16**. [Proves de rendiment d’Alex Ziskind](#references)

La tria depèn de què hagi de cabre alhora a la memòria. Si la targeta és per a una sola persona, pren com a referència el teu model o la tasca de renderització més exigent. Si és per a un servidor compartit, reserva memòria tant per als pesos com per a les converses. Un servidor de models comparteix una sola còpia dels pesos entre els usuaris. Cada conversa activa encara necessita memòria per a la seva entrada i la seva resposta.

## Quanta memòria necessita un agent de programació?

Un agent de programació llegeix fitxers, fa crides a eines i incorpora els resultats als torns posteriors. Cada sessió oberta conserva l’estat de la conversa a la memòria de la GPU. La prova **Agent Headroom** va reproduir una sessió de programació enregistrada, incloses les crides a eines, amb el mateix model de 9B en cinc targetes. Cada agent disposava d’espai per a un context de fins a 64.000 tokens. Només es comptaven els agents que completaven tots els torns. [Prova de rendiment amb agents](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

En passar de la targeta més petita a la més gran, multiplicar per sis la memòria total va permetre executar **19 vegades més agents**. Cada targeta allotjava una sola còpia del model. La memòria que quedava un cop carregat el model permetia allotjar més sessions. Aquestes sessions continuaven compartint els recursos de càlcul i l’amplada de banda de la memòria. Amb les dues càrregues provades, un agent a la 4500 generava text més de pressa que un agent a la 6000, però la 6000 atenia 29 agents més alhora.

| Model RTX PRO i VRAM | Agents que completen tots els torns | Ritme de generació per agent amb aquesta càrrega |
|---|---:|---:|
| **2000 · 16 GB** | 2 | Sense dades publicades |
| **4000 · 24 GB** | 5 | Sense dades publicades |
| **4500 · 32 GB** | 9 | Uns 61 tokens/s |
| **5000 · 48 GB** | 16 | Sense dades publicades |
| **6000 Max-Q · 96 GB** | 38 | Uns 19 tokens/s |

{{< figure src="agent-capacity.webp" alt="El nombre d’agents simultanis que completen la sessió puja de 2 a 5, 9, 16 i 38 en les cinc targetes RTX PRO." caption="Sessions completades amb un únic model compartit de 9B i una finestra de context de 64K per agent." >}}

## Per què els usuaris encara s’han d’esperar si el model ja és a la memòria?

El **temps fins al primer token** mesura quant trigues a rebre el primer fragment de la resposta després d’enviar una petició. En una prova amb 64 peticions simultànies a vLLM, cada usuari va enviar 1.024 tokens i en va demanar 256 de resposta. Amb Gemma 4 31B, l’espera fins al primer token va baixar de **29 segons amb la 5000 de 48 GB a 2,3 segons amb la 6000 de 96 GB**. Per a un equip que treballa al terminal, aquests 26,7 segons pesen més que la velocitat amb què es genera la resta d’una resposta curta. [Prova de rendiment amb un servidor compartit](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

La targeta de 32 GB il·lustra què passa amb la cua quan es fa servir un altre model. Després de carregar el model de 27B, la 4500 tenia espai per a uns **65.000 tokens** a la memòria cau de claus i valors (KV). La memòria cau desa les claus i els valors dels tokens anteriors i evita que el model els hagi de tornar a calcular a cada pas. Si les 64 peticions arribessin alhora a la longitud màxima, sumarien **81.920 tokens**, és a dir, 64 × (1.024 + 256). Només les entrades ja sumaven 65.536 tokens, una xifra pròxima a l’estimació arrodonida de la capacitat de la memòria cau. L’espera fins al primer token va arribar a **24,2 segons**. La pressió sobre la memòria cau ajuda a explicar el retard, tot i que les targetes també difereixen en capacitat de càlcul i amplada de banda. Pren aquests temps com a exemples per a les càrregues provades. No s’especifiquen l’estadística exacta de latència, el nombre d’execucions ni la configuració de la memòria cau. [Explicació de la memòria cau KV a la documentació de vLLM](https://docs.vllm.ai/en/latest/design/paged_attention/)

Per permetre una comparació directa, la taula i el gràfic següents fan servir **Gemma 4 31B** amb totes dues targetes.

| Model RTX PRO i VRAM | Temps fins al primer token amb 64 peticions |
|---|---:|
| **5000 · 48 GB** | 29 segons |
| **6000 Max-Q · 96 GB** | 2,3 segons |

{{< figure src="first-token-wait.webp" alt="Temps fins al primer token amb Gemma 4 31B i 64 peticions: 29 segons amb la PRO 5000 i 2,3 segons amb la PRO 6000." caption="Totes dues targetes fan servir el mateix model i les mateixes longituds de petició. Les barres més curtes indiquen menys espera." >}}

## En quins casos marca la diferència passar de 24 GB a 32 GB en una sola tasca?

Per al xat interactiu, comprova primer si el model **cap sencer a la GPU**. Les cinc targetes es van provar a la mateixa estació de treball Dell Precision amb Xeon i 128 GB de RAM del sistema. La targeta de 96 GB era la RTX PRO 6000 Blackwell Max-Q Workstation Edition. Una execució de Qwen 27B a 4 bits necessitava uns 16,6 GB. Amb la RTX PRO 2000 de 16 GB, la CPU va assumir part de la feina. A la RTX PRO 4000 de 24 GB, hi cabia tot el model. El ritme de generació va passar de **12,9 a 32,3 tokens per segon**, unes 2,5 vegades més ràpid. La targeta de 96 GB va arribar a uns 80 tokens per segon en la mateixa tasca de xat. [Prova de rendiment amb un sol usuari](https://www.youtube.com/watch?v=TX-9duOkdIg&t=193s)

| Model RTX PRO i VRAM | On es va executar el model de 4 bits | Ritme de generació de Qwen 27B |
|---|---|---:|
| **2000 · 16 GB** | GPU i CPU | 12,9 tokens/s |
| **4000 · 24 GB** | Només GPU | 32,3 tokens/s |
| **6000 Max-Q · 96 GB** | Només GPU | Uns 80 tokens/s |

{{< figure src="chat-output.webp" alt="Amb un sol usuari, Qwen 27B genera 12,9, 32,3 i uns 80 tokens per segon en tres GPU RTX PRO." caption="Una sola sessió de xat amb una precisió de 4 bits. La targeta de 16 GB va necessitar el suport de la CPU." >}}

### Què guanyes si passes de 32 GB a 48 GB?

En la comparació amb **llama.cpp**, a totes dues targetes hi cabien els mateixos sis dels vuit models provats. La 5000 de 48 GB era més ràpida tant a l’hora de processar l’entrada com a l’hora de generar la resposta. No s’especifica a quin model concret correspon cada percentatge. El model següent del conjunt de proves necessitava uns 60 GB. Amb una càrrega hipotètica de 40 GB, la targeta de 48 GB tindria un avantatge clar de capacitat. Per saber-ne més sobre la precisió i el context, consulta la [guia de maquinari per executar Qwen amb 32 GB](/articles/32gb-vram-qwen-27b-hardware-guide/).

| Fase de la inferència | Augment del ritme de la 5000 respecte de la 4500 |
|---|---:|
| **Processament de l’entrada** | Aproximadament un 30% |
| **Generació de la resposta** | Aproximadament un 44% |

{{< figure src="phase-speed.webp" alt="La PRO 5000 de 48 GB processa les entrades aproximadament un 30% més de pressa i genera text aproximadament un 44% més de pressa que la PRO 4500 de 32 GB." caption="Cada percentatge compara la mateixa fase en totes dues targetes. Un augment del 44% en el ritme de generació no es tradueix en una reducció del 44% en la durada de la tasca." >}}

### Quina targeta completa els nou clips de vídeo?

La generació de vídeo ofereix un criteri més clar per determinar si una targeta supera la prova. La càrrega de treball amb **LTX 2.5** a ComfyUI combinava tres resolucions amb durades de 5, 10 i 20 segons. Els clips només comptaven si tota la tasca s’executava a la targeta. Al principi, la targeta de 16 GB va generar un clip a 720p carregant dades progressivament des de la RAM del sistema. Desactivar aquest recurs va fer visible el límit de memòria. [Prova de rendiment de generació de vídeo](https://www.youtube.com/watch?v=TX-9duOkdIg&t=341s)

| RTX PRO Blackwell | Clips completats només amb la GPU | Resultat |
|---|---:|---|
| **2000 · 16 GB** | 0 de 9 | Fins i tot la tasca més petita superava la memòria de la GPU. |
| **4000 · 24 GB** | 6 de 9 | Tres tasques encara superaven el límit. |
| **4500 · 32 GB** | 9 de 9 | Generar 20 segons a 1080p va trigar gairebé nou minuts. |

{{< figure src="gpu-only-clips.webp" alt="Tasques de vídeo completades només amb la GPU, d’un total de nou: zero amb la PRO 2000, sis amb la 4000 i nou amb la 4500." caption="Tres resolucions i tres durades a ComfyUI. Els clips només comptaven si tota la generació es feia a la GPU." >}}

Si acostumes a fer clips de 20 segons, fes servir un d’aquests clips com a prova abans de comprar. Els nou minuts corresponen a un sol clip. El recompte indica quines targetes van completar tot el conjunt de proves, però no dona els temps de les altres combinacions de resolució i durada.

{{< youtube id="TX-9duOkdIg" enable="true" uploadDate="2026-11-28T08:53:46-08:00" title="5 NVIDIA GPUs… Where I’d Stop Spending" >}}

## Quanta energia costa completar una tasca?

Els **tokens per joule** mesuren quant de text genera una GPU amb una quantitat determinada d’energia. En xat amb un sol usuari i un model de 9B, les quatre targetes més petites van generar **de 76 a 79 tokens per joule**, enfront dels **51** de la 6000. A aquests ritmes, generar 1.000 tokens requereix uns **13 joules** amb les targetes més petites i **20 joules** amb la 6000. Aquestes xifres corresponen a l’energia consumida per la targeta gràfica, mesurada amb NVIDIA SMI. Un mesurador a l’endoll també comptaria el consum de la CPU i dels ventiladors i les pèrdues de la font d’alimentació. [Prova de consum energètic](https://www.youtube.com/watch?v=TX-9duOkdIg&t=777s) · [Definicions de NVIDIA sobre la potència de la targeta](https://docs.nvidia.com/deploy/nvidia-smi/index.html)

Amb la càrrega de 64 usuaris, les quatre targetes més petites van generar uns 15 tokens per joule, enfront d’uns 10 amb la 6000. La 4500 va registrar el consum d’energia de la GPU més baix per imatge o clip completat. La 2000 no va completar cap clip només amb la GPU, de manera que comparar els joules de les cinc targetes per al mateix clip generat íntegrament a la GPU donaria una impressió equivocada.

| Eficiència energètica de la targeta gràfica | De la RTX PRO 2000 a la 5000 | RTX PRO 6000 Max-Q |
|---|---:|---:|
| **Xat amb un sol usuari i un model de 9B** | 76–79 tokens/J | 51 tokens/J |
| **Servei a 64 usuaris** | Uns 15 tokens/J | Uns 10 tokens/J |

{{< figure src="energy-efficiency.webp" alt="Eficiència energètica de la GPU en xat amb un sol usuari i en servei a 64 usuaris, mesurada en tokens generats per joule per a cada grup de targetes." caption="Els valors més alts indiquen més text per joule d’energia consumida per la GPU. L’interval de 76–79 cobreix les quatre targetes més petites." >}}

En un servei compartit, valora l’energia per resposta juntament amb el temps d’espera que els usuaris estan disposats a acceptar. Un clip que es pot acabar durant la nit i un assistent de programació que bloqueja l’editor tenen terminis diferents.

## Què més es desprèn dels mesuraments?

**Per a dues targetes de 48 GB s’estimen 32 sessions d’agent. Una sola targeta de 96 GB en va completar 38.** Suposem que cada 5000 executa la seva pròpia còpia del model de 9B i que les peticions es reparteixen a parts iguals. Si dupliquem les 16 sessions mesurades, obtenim una estimació de 32 sessions completades entre les dues targetes. La 6000 en va completar 38 tota sola, sis més, o aproximadament un 19% per sobre de l’estimació. La reproducció de la sessió només es va executar en configuracions d’una sola targeta. Repartir un únic model entre dues targetes és una configuració diferent.

| Configuració per reproduir la sessió amb el model de 9B | Sessions | Origen de la xifra |
|---|---:|---|
| **Una 5000 de 48 GB** | 16 | Mesurades |
| **Dues 5000 de 48 GB** | 32 | Estimades, 16 per còpia independent del model |
| **Una 6000 Max-Q de 96 GB** | 38 | Mesurades |

{{< figure src="agent-deployment-options.webp" alt="Una targeta de 48 GB va completar les sessions de 16 agents i una de 96 GB en va completar 38. Per a dues targetes independents de 48 GB s’estimen 32 sessions." caption="La barra ratllada representa una estimació. Els temps de cua, el consum de potència i la velocitat per agent de la configuració amb dues targetes encara s’han de mesurar en una prova." >}}

**Un ritme de generació un 44% més alt t’estalvia menys d’un 44% de temps.** Suposem que, amb la 4500, una tasca tarda 50 segons a processar l’entrada i 50 segons a generar la resposta. Si els augments de ritme mesurats, del 30% i del 44%, també s’apliquen al teu model, la mateixa tasca amb la 5000 tarda uns **73 segons** (50 ÷ 1,30 per a l’entrada més 50 ÷ 1,44 per a la resposta). L’estalvi és d’uns 27 segons sense comptar l’espera a la cua ni la càrrega del model. Cronometra totes dues fases de la teva tasca abans de valorar el cost de canviar de targeta.

**Compta amb aproximadament un 50% més d’energia de la GPU per token amb la 6000 en aquestes càrregues de text.** L’energia per token és l’invers dels tokens per joule. Per a una resposta de la mateixa longitud amb el model de 9B, dividir 76–79 per 51 dona un consum d’**entre un 49% i un 55% més d’energia de la GPU** amb la 6000. Les xifres de la prova amb 64 usuaris donen una estimació similar, 15 ÷ 10, és a dir, aproximadament **un 50% més**. Per a un equip amb molta activitat, reduir l’espera fins al primer token continua tenint valor. El càlcul no inclou el cost de l’electricitat ni les hores d’inactivitat.

## Quina RTX PRO triaria?

Per a **una sessió de xat amb un model de 27B amb una precisió de 4 bits**, triaria la 4000 de 24 GB. Per a **xat a 8 bits i tot el conjunt de tasques de vídeo**, triaria la 4500 de 32 GB. La 5000 de 48 GB té sentit quan una càrrega concreta supera el límit de 32 GB o quan cal que entre deu i 16 agents completin alhora la sessió reproduïda a la prova. Dins d’aquest grup, la 6000 de 96 GB es justifica per la càrrega de Gemma amb 64 usuaris i pels models que no caben en 48 GB.

Abans de comprar, anota la longitud en tokens de l’entrada més llarga, el nombre màxim de sessions simultànies i quants segons estan disposats a esperar els usuaris fins a veure el primer fragment de text. Reprodueix aquesta càrrega amb el model i la precisió que faràs servir. Per al vídeo, afegeix-hi el clip més llarg i comprova si el motor de renderització ha fet servir la RAM del sistema. Fes servir el mateix fitxer de model, la mateixa versió de l’entorn d’execució i la mateixa precisió de la memòria cau en totes les repeticions. En la comparació de les cinc targetes, no es disposa d’aquests detalls ni de dades sobre la variació entre execucions. Tria la targeta de menor capacitat que compleixi el teu termini.

### Troba a Amazon els models de GPU provats

Comprova la VRAM i l’edició a la fitxa del producte, especialment en el cas de la **5000 de 48 GB** i la **6000 Max-Q**. Com a afiliat d’Amazon, cobro una comissió per les compres que compleixen els requisits del programa.

| RTX PRO Blackwell | Fitxa a Amazon dels EUA |
|---|---|
| **2000** | [RTX PRO 2000, 16 GB](https://www.amazon.com/dp/B0GLHTR212?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4000** | [RTX PRO 4000, 24 GB](https://www.amazon.com/dp/B0GLJYHH7W?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4500** | [RTX PRO 4500, 32 GB](https://www.amazon.com/dp/B0FJQHCPPS?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **5000** | [RTX PRO 5000, 48 GB](https://www.amazon.com/dp/B0GLHLSYPC?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **6000 Max-Q** | [RTX PRO 6000 Max-Q Workstation Edition, 96 GB](https://www.amazon.com/dp/B0FPZMMB23?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |

## Referències {#references}

- [Alex Ziskind, *5 NVIDIA GPUs… Where I’d Stop Spending*](https://www.youtube.com/watch?v=TX-9duOkdIg). Publicat el 28 de novembre de 2026. Configuració de l’estació de treball, càrregues i mesuraments de les taules i els gràfics. PNY va proporcionar maquinari per a la comparació.
- [Especificacions de les GPU NVIDIA RTX PRO per a ordinadors de sobretaula](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/). Gamma de productes i capacitats de memòria.
- [vLLM, *Paged Attention*](https://docs.vllm.ai/en/latest/design/paged_attention/). Com organitza el motor d’atenció les claus i els valors a la memòria de la GPU.
- [NVIDIA System Management Interface](https://docs.nvidia.com/deploy/nvidia-smi/index.html). Definicions de les lectures de potència de la targeta.
