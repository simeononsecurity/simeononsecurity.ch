---
title: "Quais notebooks, PCs e celulares antigos vale a pena usar para rodar IA com privacidade?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Use o RPC do llama.cpp para distribuir um modelo entre dois computadores, compare as opções do Ollama e meça a velocidade de processamento do prompt, a folga de memória e o consumo de energia nos equipamentos que você tem sobrando."
genre: ["IA local", "Laboratório doméstico"]
tags: ["inferência local", "reaproveitamento de hardware", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Um celular envia uma solicitação de chat a um computador de mesa enquanto um notebook executa uma tarefa separada de transcrição."
coverCaption: ""
---

**Um modelo em dois computadores?** Execute o `llama-server` na máquina que tem o arquivo do modelo e um worker RPC do llama.cpp na outra. O worker armazena parte do modelo e usa seu próprio hardware para fazer os cálculos. Com o Ollama padrão, um segundo servidor oferece outro destino para uma requisição inteira. Escolha com base no recurso que falta: memória para acomodar um modelo, tempo para processar um prompt longo ou capacidade para atender um segundo usuário.

**Comece pelo computador mais rápido que você já tem.** Envie um prompt real a um modelo local e depois decida qual problema um segundo dispositivo resolveria. Um notebook ocioso justifica seu consumo de energia ao concluir transcrições enquanto o computador de mesa cuida do chat. Dividir um modelo entre as duas máquinas faz sentido se nenhuma delas tiver memória disponível suficiente e o modelo dividido ainda responder com a rapidez exigida pela tarefa. Um celular antigo costuma ser útil como cliente.

## Verifique o que cabe em um único dispositivo

Três celulares de 8 GB e um notebook de 16 GB somam **40 GB de RAM instalada**. Um aplicativo no notebook só tem acesso à memória do próprio notebook. O sistema operacional e os demais programas precisam de uma parte dessa memória. O ambiente de execução precisa de espaço para os pesos do modelo, os buffers temporários e um cache de chaves e valores, que armazena informações sobre tokens anteriores. Conversas mais longas e mais usuários simultâneos aumentam essa demanda. Mesmo se o arquivo do modelo for menor que a RAM instalada, teste o carregamento com o tamanho de contexto que pretende usar. [Tamanho do modelo, contexto e memória](/articles/local-ai-model-gpu-context-guide/)

| Hardware que você já tem | Primeira tarefa para testar |
|---|---|
| **PC ou notebook antigo de escritório** | Carregue localmente um modelo pequeno e quantizado. Cronometre quanto tempo leva para resumir um documento que você usa com frequência. |
| **Computador de mesa para jogos** | Verifique se o ambiente de execução instalado reconhece a GPU. Monitore a memória da GPU e a RAM do sistema durante o carregamento do modelo. |
| **Celular que está sobrando** | Use o navegador como cliente de chat ou execute uma tarefa simples sem conexão. Verifique o estado da bateria antes de deixar o aparelho ligado à tomada. |
| **Segundo computador com capacidade suficiente** | Dê à máquina uma tarefa própria, como transcrever áudio, gerar embeddings para busca ou rodar uma segunda cópia do modelo de chat. |

A quantização armazena os pesos com menor precisão para reduzir o uso de memória. Um modelo de mistura de especialistas usa, para cada token, os pesos de um subconjunto de especialistas. O ambiente de execução ainda precisa acessar os demais. Transferir parte da carga para a CPU ou recorrer ao armazenamento durante o carregamento poupa memória da GPU ao custo de tempo de transferência. Teste o arquivo exato do modelo, a compilação do ambiente de execução e o tamanho do contexto antes de comprar um adaptador, um switch ou uma GPU. [Inferência e backends de hardware do llama.cpp](https://github.com/ggml-org/llama.cpp)

### Quanta memória a mais um segundo computador oferece?

Use o **Qwen2.5-14B-Instruct** como exemplo para estimar a memória necessária. Seu GGUF em Q4_K_M ocupa 8,99 GB em disco, cerca de 8,37 GiB. Uma GPU de 8 GiB já fica abaixo do tamanho do arquivo. Comece medindo separadamente a VRAM livre e a RAM livre do sistema em cada máquina. Em um dispositivo com memória unificada, a CPU e a GPU compartilham a mesma memória. Somar as duas dobraria a capacidade aparente. [Tamanhos dos arquivos quantizados](https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF)

O tamanho do contexto muda a quantidade de memória necessária. Esse modelo tem 48 camadas, oito cabeças de chave/valor e 128 valores por cabeça (5.120 dimensões ocultas divididas por 40 cabeças de atenção). Com chaves e valores de 16 bits, o cache ocupa cerca de **192 KiB** por token: dois arrays × 48 camadas × oito cabeças × 128 valores × dois bytes. Para uma sequência, 2.048 tokens exigem cerca de 0,375 GiB de cache. Com 8.192 tokens, o cache exige 1,5 GiB. Somando o tamanho do arquivo, as estimativas ficam em **8,75 GiB e 9,87 GiB**, sem contar os buffers de cálculo, as alocações e o sistema operacional. Outros modelos e formatos de cache mudam o cálculo. [Configuração do modelo Qwen](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/config.json)

Um PC com 6 GiB livres na GPU e um worker com 4 GiB livres fica com apenas cerca de 0,13 GiB de folga no exemplo com o contexto mais longo. Experimente um contexto menor ou coloque algumas camadas na RAM do host e faça a medição. Um ThinkPad W530 com 32 GB de DDR3, uma Quadro K2000M de 2 GB e um SSD pede outro teste. Comece pela inferência na CPU e registre as velocidades de processamento do prompt e de geração da resposta. Confira se o ambiente de execução lista a Quadro antes de contar com a VRAM. Se a CPU processar documentos longos devagar demais para uma conversa, experimente deixar um resumo rodando durante a noite antes de adicionar o notebook como worker RPC. [Configuração do ThinkPad de um leitor](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgwZYb8YZC2moIbSHPV4AaABAg)

{{< figure src="qwen-14b-context-memory.webp" alt="Os pesos do Qwen2.5-14B e o cache F16 precisam de cerca de 8,75 GiB com 2.048 tokens e 9,87 GiB com 8.192 tokens, sem contar os buffers de cálculo." >}}

## Inicie um chat local no computador mais potente

Use a compilação oficial do llama.cpp para seu sistema operacional e hardware. Escolha um **arquivo GGUF pequeno de um modelo ajustado para seguir instruções** cuja licença permita o uso pretendido. O formato GGUF empacota o modelo para ambientes de execução compatíveis. Com `llama-server` no PATH, carregue o arquivo local pelo terminal. [Documentação do servidor do llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Com as configurações padrão, o servidor escuta no endereço de loopback. Abra o endereço local exibido na inicialização em um navegador **no mesmo computador** e envie um prompt curto. Encerre o servidor em primeiro plano com `Ctrl+C` antes de medir o desempenho na mesma GPU. Se faltar memória para o modelo, reinicie com um modelo menor ou limite o contexto a 2.048 tokens com `llama-server -m /path/to/model.gguf -c 2048`. Reserve espaço dentro desse limite para o prompt e a resposta.

### Use um segundo computador como worker do llama-server

Use duas máquinas de confiança com a mesma revisão do llama.cpp. Os comandos abaixo seguem a revisão do projeto oficial consultada em 28 de novembro de 2026. São exemplos da documentação. Compile o llama.cpp nas duas máquinas com `-DGGML_RPC=ON` e o backend adequado ao hardware de cada uma, como `-DGGML_CUDA=ON` para uma GPU NVIDIA compatível. O binário do worker nessa revisão é o `ggml-rpc-server`. Por padrão, ele disponibiliza os aceleradores compatíveis ou, quando não há nenhum, um dispositivo de CPU. Use o worker de CPU para testar a RAM disponível no sistema. Mantenha o GGUF no host principal. [Guia de compilação e uso do RPC na revisão indicada](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/rpc/README.md)

**No worker**, execute o comando a seguir no diretório de compilação. Confira no log de inicialização se o serviço está escutando na interface de loopback e se o nome do dispositivo e a memória livre correspondem ao esperado. A opção `-c` do worker mantém tensores grandes em cache no disco para carregamentos futuros. Use uma máquina de confiança com espaço para o cache.

```bash
./bin/ggml-rpc-server -c
```

**No host principal**, encaminhe uma porta local por SSH. Substitua `user@worker.example` pelo seu login SSH no worker. Mantenha esse terminal aberto. A conexão SSH transporta o tráfego do teste por TCP. O serviço RPC continua escutando na interface de loopback do worker. O projeto RPC descreve o backend como experimental e inadequado para redes abertas ou ambientes sensíveis. [Encaminhamento local de portas por SSH](https://man.openbsd.org/ssh.1#L)

```bash
ssh -NT -o ExitOnForwardFailure=yes \
  -L 127.0.0.1:50053:127.0.0.1:50052 user@worker.example
```

**Em um segundo terminal no host principal**, inicie o servidor com RPC habilitado e use o mesmo GGUF do teste local. Aqui, `-c 2048` define o tamanho do contexto. O modo por camadas (layer mode) distribui partes consecutivas do modelo entre os dispositivos selecionados. O host principal disponibiliza a interface de chat.

```bash
llama-server -m /path/to/model.gguf -c 2048 -ngl 99 \
  --split-mode layer --rpc 127.0.0.1:50053
```

Procure alocações de buffers remotos nos logs de inicialização e confira se o uso de memória do worker aumenta quando o modelo é carregado. Envie o mesmo prompt usado no teste com um único host. Se o dispositivo remoto não aparecer, confira o túnel, as duas compilações e o log de inicialização do worker. Se um worker lento receber camadas demais, confira a ordem dos dispositivos e teste outra proporção em `--tensor-split`. Por padrão, a memória disponível determina quanto cada dispositivo recebe. Compare as velocidades de processamento do prompt e de geração após cada mudança. Com o cache do worker já preenchido, evita-se retransmitir os pesos em cache durante o carregamento. Cada token gerado ainda depende das camadas remotas. [Opções de dispositivos e divisão do modelo no servidor](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/server/README.md)

### O que muda se você preferir o Ollama?

| Seu hardware ou carga de trabalho | Configuração para comparar |
|---|---|
| **Duas GPUs em um computador** | O Ollama padrão dá preferência a uma única GPU quando o modelo cabe nela e distribui modelos maiores entre as GPUs disponíveis no host. Execute `ollama ps` com o modelo carregado para conferir como ele está distribuído entre CPU e GPU. |
| **Dois computadores, duas requisições independentes** | Execute um modelo completo em cada servidor Ollama. Direcione as conversas ao PC e os pedidos de resumo ao notebook, ou use o mesmo modelo nos dois para atender usuários simultâneos. Apontar o cliente para o outro servidor muda qual host responde. |
| **Dois computadores, um modelo grande demais para um só** | A documentação do Ollama padrão descreve a distribuição entre GPUs de um mesmo servidor. Use o RPC do llama.cpp para dividir um GGUF ou avalie um fork de terceiros do Ollama com suporte a cluster, comparando os resultados com seu teste local. O projeto oficial acompanha a inferência em vários hosts separadamente. |

A diferença aparece nos testes de um fork do Ollama com suporte a cluster, feitos com dois GX10 de 128 GB ligados a 200 Gb/s. O GPT-OSS 120B coube em uma máquina. Com 512 tokens de prompt, 128 tokens gerados e um contexto configurado para 32.768 tokens, os mantenedores mediram **42,7 tokens de saída/s em um host, 33,8 com divisão por camadas e 58,1 com paralelismo de tensores**. Os carregamentos a frio levaram 18, 78 e 86 segundos, respectivamente. Um modelo DeepSeek de 156 GB ultrapassou a memória de um host e chegou a 14,5 tokens de saída/s com as camadas divididas entre as duas máquinas. As taxas com o modelo já carregado são médias de três execuções, com outra carga de trabalho na primeira máquina. Uma rede Ethernet doméstica e GPUs de modelos diferentes exigem testes próprios. [FAQ do Ollama sobre a distribuição do modelo](https://docs.ollama.com/faq) · [Solicitação de suporte a vários hosts no projeto oficial](https://github.com/ollama/ollama/issues/4643) · [Fork com suporte a cluster e condições dos testes](https://github.com/shadoq/ollama-cluster/blob/51dce676d5f6792aa86a1c3d7bfdad9c05184e7e/docs/cluster.md)

## Meça separadamente a velocidade interativa e a vazão em lote

Se você já tiver uma compilação do llama.cpp e um modelo local em formato GGUF, a ferramenta de benchmark do projeto testa separadamente o processamento do prompt e a geração da saída. Substitua o caminho de exemplo abaixo. Este exemplo da documentação usa 512 tokens de entrada, 128 tokens de saída e cinco repetições. [Opções do llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Registre a **taxa de processamento do prompt** (`pp`) e a **taxa de geração** (`tg`). Em seguida, cronometre o tempo entre o envio da sua solicitação real e o primeiro token visível, e entre o envio e o término da resposta. Um modelo que gera quatro tokens por segundo precisa de cerca de 64 segundos para escrever uma resposta de 256 tokens *depois que a geração começa*. Um prompt longo ou o carregamento a frio do modelo aumenta a espera pela primeira palavra. Para uma fila noturna, compare quantas tarefas são concluídas por hora com resultados aproveitáveis. Uma resposta rápida com código que falha ainda exige uma nova tentativa.

### Meça quanto tempo seus usuários esperam

Mantenha fixos o arquivo do modelo, a quantização, o contexto, o prompt e o tamanho solicitado da resposta. Execute a mesma carga em um único host e depois distribuindo a execução entre as máquinas pela rede. Repita com um prompt novo de tamanho semelhante para evitar que o cache do prompt esconda o custo de processar texto novo. Registre separadamente uma execução a frio e calcule a mediana de cinco execuções com o modelo já carregado. Para vários usuários, registre tanto a taxa total de processamento quanto o tempo de espera de cada usuário. [Observação de um leitor sobre o processamento do prompt](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxqQhXdpZdENMwp0EN4AaABAg)

| Medição | Como interpretar |
|---|---|
| **Tempo até o primeiro token** | Tempo entre o envio da requisição e a chegada do primeiro trecho de texto em streaming. O carregamento a frio, a fila e um prompt longo aumentam a espera. |
| **Tokens de prompt e de saída por segundo** | Para um prompt inteiramente fora do cache no Ollama, divida `prompt_eval_count` por `prompt_eval_duration`. Para a saída, divida `eval_count` por `eval_duration`. Multiplique o resultado de cada divisão por um bilhão, pois as durações estão em nanossegundos. |
| **Pico de memória e swap** | Registre os picos de RAM e VRAM por dispositivo e a atividade de swap durante a geração. O PhoneBorg relatou uma necessidade de 14,5 GB diante de 15,1 GB livres somados nos dois celulares. Quando um deles usou de 1 a 2,5 GB de swap, a geração caiu de 2,4 para 0,26 tokens/s. |
| **Carregamento a frio, recarregamento a quente e energia** | Registre separadamente os tempos de carregamento em segundos. A 1 Gb/s, enviar 8 GiB leva cerca de 69 segundos mesmo à taxa nominal do enlace, sem contar a sobrecarga do protocolo. Para calcular a energia por tarefa concluída, meça na tomada o consumo das duas máquinas durante a mesma carga de trabalho. |

Suponha que um documento tenha 4.000 tokens novos no prompt e que a resposta tenha 200 tokens. A 100 tokens de prompt/s e 10 tokens de saída/s, o processamento do prompt leva 40 segundos e a geração da resposta leva 20. Dobrar a velocidade de geração economiza 10 segundos. Dobrar a velocidade de processamento do prompt economiza 20. Nenhuma das estimativas inclui o tempo de fila ou de carregamento. No Ollama, `load_duration` indica o tempo de carregamento. Meça no cliente o tempo até o primeiro token em uma requisição com streaming. [Campos de duração do Ollama](https://docs.ollama.com/api/generate) · [Medições do PhoneBorg sob pressão de memória](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-draft-on-the-host)

## Encaminhar tarefas independentes ou dividir um modelo?

{{< youtube id="HacERJp2D9o" enable="true" title="Não descarte seu celular antigo, use-o no seu sistema de IA local" >}}

O **roteamento de solicitações** envia cada tarefa inteira a um único dispositivo. Por exemplo, um notebook antigo transcreve uma entrevista enquanto o computador de mesa resume a gravação anterior. Para atender a usuários simultâneos no chat, o Open WebUI aceita vários servidores Ollama. Quando os identificadores dos modelos coincidem, o Open WebUI escolhe um backend para cada solicitação. Use a mesma versão e quantização do modelo nos dois servidores se os usuários esperarem respostas consistentes. O roteamento aumenta a capacidade de executar tarefas simultâneas. A velocidade de cada resposta depende do backend escolhido para aquela solicitação. [Conexões do Open WebUI com o Ollama](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-ollama/)

A **divisão por camadas** distribui um único modelo entre máquinas. Durante a geração de uma resposta, valores intermediários trafegam pela rede à medida que grupos sucessivos de camadas processam cada token. Um nó de processamento lento ou uma conexão com alta latência aumenta a espera do usuário a cada transferência. O **paralelismo de tensores** divide as operações dentro das camadas entre nós de processamento e exige comunicação frequente. Processadores equivalentes e conexões cabeadas confiáveis oferecem um ponto de partida melhor para essa configuração. [Backend RPC do llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/rpc/README.md) · [Distributed Llama](https://github.com/b4rtaz/distributed-llama)

Benchmarks de dois projetos mostram por que o número de dispositivos, por si só, diz pouco. Compare os resultados *dentro* de cada teste. Os projetos usaram modelos, mecanismos de inferência e hardware diferentes.

| Projeto e modelo | Tokens gerados por segundo |
|---|---|
| **PhoneBorg**, Qwen3-30B-A3B-Instruct-2507, UD-Q3_K_XL, via USB | Dois celulares: **2.57**. Cinco celulares: **1.66**. Os aparelhos extras também elevaram o tempo de carregamento a frio de 6.6 para 10.7 minutos. |
| **Distributed Llama v0.12.3**, Llama 3.2 3B Instruct Q40 em placas Raspberry Pi 5 de 8 GB | Uma placa: **5.95**. Duas: **10.33**. Quatro: **13.68**. Cada execução processou 19 tokens de entrada e gerou 77 tokens. |

A configuração com cinco celulares ofereceu mais memória total ao modelo e reduziu a velocidade de geração em cerca de 35% em relação à dupla mais rápida. Quatro placas Pi equivalentes atingiram cerca de 2.3 vezes a taxa de geração de uma única placa. Se o modelo couber no seu computador mais rápido, teste primeiro uma segunda tarefa independente. Se o modelo não carregar, compare a divisão em rede cabeada com a execução de um modelo menor ou a transferência de parte da carga para a CPU no computador mais rápido. [Medições do PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-one-model-across-phones) · [Medições do Distributed Llama](https://github.com/b4rtaz/distributed-llama/discussions/165)

### Três formas de aproveitar equipamentos que você tem sobrando

**Uma GPU antiga em um segundo PC.** Um usuário rodou o Qwen2.5-72B-Instruct Q3_K_M em dois computadores ligados por Ethernet gigabit, um com uma RTX 3090 e o outro com uma RTX 3060. Ele relatou 20,7 GB na 3090, 10,5 GB na 3060, cerca de 4,3 GB que foram parar na RAM do sistema e uma taxa de geração de 3,76 tokens/s. Isso dá cerca de 53 segundos para gerar 200 tokens a partir do início da geração. Na publicação principal, o usuário não informou o tamanho do prompt nem uma revisão do servidor que permitisse reproduzir o teste. Trate o relato como exemplo de como acomodar o modelo em hardware heterogêneo. [Configuração do usuário com as GPUs 3090 e 3060](https://www.reddit.com/r/LocalLLaMA/comments/1rml1x2/running_a_72b_model_across_two_machines_with/)

Um modelo de mistura de especialistas (MoE) permite outro teste de distribuição. Mantenha a atenção e seu cache no host mais rápido e teste mover os pesos de alguns especialistas para o worker mais lento, se sua compilação permitir escolher onde os tensores ficam. Use os mesmos prompts e registre as taxas de processamento do prompt e de geração da resposta. A sugestão veio sem medições de ganho de velocidade ou um mapeamento de tensores verificado para um GGUF específico. [Discussão sobre a distribuição dos especialistas](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxFVFtBn78UzURVopd4AaABAg)

**Um celular como worker do modelo.** A versão do PrivateLM com suporte a cluster usa um coordenador no Android e pareia celulares ou tablets compatíveis como workers. O desenvolvedor relata cerca de 4 a 5 tokens/s com um modelo de 26B distribuído entre quatro dispositivos. A RAM dos celulares, os limites do aplicativo e a quantização usada determinam o que cabe. Em um celular com apenas 1 GB de RAM, comece medindo uma tarefa de voz ou de câmera por vez. Um usuário relatou que essas tarefas já usavam quase toda a memória disponível. [Versão do PrivateLM com suporte a cluster](https://github.com/orailnoor/cross-platform-llm-client/releases/tag/1.0.7-cluster) · [Relato de um usuário com um celular de pouca memória](https://www.youtube.com/watch?v=HacERJp2D9o&lc=Ugy7u4VW2ByjXSTon5t4AaABAg)

Para testar com 2 celulares Android, siga o [passo a passo do PrivateLM para emparelhar os aparelhos, carregar o modelo e conferir a parcela de cada um](/articles/run-one-llm-on-two-android-phones/).

**Um celular para processar o prompt mais rápido.** O fork especializado Backburner conectou um Mac com M4 Pro e 24 GB a um iPhone 17 Pro Max por USB-C a 10 Gb/s. Com 16 mil tokens de contexto salvo, o projeto mediu 18,8 segundos para o Mac processar um acréscimo de 2.000 tokens e 13,1 segundos com o celular. Em um teste separado de geração, com um contexto de 27 mil a 33 mil tokens, as taxas foram de 25,0 e 25,1 tokens/s. Para quem revisa um documento longo, o ganho está na espera menor até aparecer a primeira palavra. [Condições e resultados dos testes do Backburner](https://github.com/StayLameBro/backburner#results)

## Restrinja o acesso e meça o consumo de energia na tomada

**Verifique quem tem acesso a cada serviço.** Por padrão, o Ollama escuta no endereço de loopback e sua API local dispensa autenticação. No Linux, verifique os sockets em escuta com `ss -ltnp`. Para acessar o serviço fora de casa, disponibilize uma interface com autenticação por meio de uma VPN privada e restrinja o acesso aos backends que executam os modelos. Mantenha os nós experimentais de RPC do llama.cpp fora de redes abertas e sem acesso a dados sensíveis. Antes de enviar documentos privados, verifique o modelo selecionado, o uso da nuvem como alternativa, os plug-ins e os logs. [Configurações padrão de rede do Ollama](https://docs.ollama.com/faq) · [Autenticação da API do Ollama](https://docs.ollama.com/api/authentication) · [Lista de verificação de privacidade para IA local](/articles/local-ai-privacy-boundary/)

**Experimente usar o celular como cliente.** Configure uma interface HTTPS com autenticação no computador servidor e mantenha o servidor do modelo escutando no endereço de loopback. Conecte o celular à sua rede privada, abra a interface no navegador do aparelho, faça login e selecione o mesmo modelo local. Envie um prompt inofensivo, como “Diga o nome de três árvores”. Confirme no log do computador que a solicitação chegou e, no celular, que a resposta apareceu. [Como configurar o acesso privado a um servidor de IA local (em inglês)](https://simeononsecurity.com/local-ai-secure-server-course/04-secure-server/)

**Meça na tomada a potência em repouso e sob carga.** Com uma tarifa ilustrativa de $0.115/kWh, um computador de 20 W ligado o tempo todo custa cerca de **$20.15 por ano** em eletricidade. Um sistema com potência média de 4 W na tomada e taxa de geração de 4.5 tokens por segundo levaria cerca de **62 horas e gastaria $0.03** para gerar um milhão de tokens de saída. O exemplo pressupõe geração contínua e exclui o tempo de carregamento do modelo e o tempo em repouso. Se o equipamento ficar ligado para atender a poucas solicitações por noite, o consumo em repouso pesa mais que um custo baixo por token.

Em um celular fora de uso, teste uma tarefa longa com a tela apagada. Quando falta memória, o Android encerra processos de menor prioridade para liberar espaço. Se um nó de processamento parar no meio da tarefa, um bom resultado em um benchmark curto perde valor. [Gerenciamento de memória no Android](https://developer.android.com/topic/performance/memory-management)

O estado da bateria também afeta a disponibilidade do dispositivo. Se a bateria estiver inchada ou a tela estiver se soltando, procure a assistência do fabricante ou encaminhe o aparelho para reciclagem responsável. O Google Research descreveu um **projeto-piloto com 20 celulares** para corrigir trabalhos de alunos e uma instalação planejada de 2.000 celulares na UC San Diego. Para o ambiente de data center, os pesquisadores usaram placas-mãe extraídas dos aparelhos e removeram as baterias. O piloto de correção de trabalhos fornece evidências sobre o reaproveitamento de componentes. Seus resultados dizem pouco sobre a velocidade de um modelo de linguagem em um celular intacto. [Projeto do Google Research com celulares fora de uso](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/) · [Orientações do Google sobre baterias inchadas](https://support.google.com/pixelphone/answer/15738128?hl=en)

**Mantenha o dispositivo extra se o modelo passar a caber na memória, se duas tarefas terminarem mais cedo ou se o computador maior entrar em suspensão enquanto um aparelho menor cuida das tarefas leves.** Registre o mesmo prompt, o comprimento da resposta e a leitura do medidor antes e depois. Essas três verificações ajudam a decidir se vale a pena comprar um cabo, adicionar memória ou ficar com o que você já tem.

## Referências

- [RepoChad, “Não jogue fora seu celular antigo. Use-o na sua IA local” (YouTube)](https://www.youtube.com/watch?v=HacERJp2D9o)
- [Métodos e resultados dos benchmarks do PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md)
- [Teste do Distributed Llama com uma, duas e quatro placas](https://github.com/b4rtaz/distributed-llama/discussions/165)
- [Documentação do benchmark do llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
- [Google Research, “Uma plataforma de computação de baixo carbono feita com seus celulares fora de uso”](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/)
