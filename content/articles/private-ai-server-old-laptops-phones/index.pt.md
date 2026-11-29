---
title: "Quais notebooks, PCs e celulares antigos vale a pena usar para rodar IA com privacidade?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Meça o desempenho de um computador antigo, decida quando encaminhar ou dividir cargas de trabalho de IA e verifique a privacidade, o estado da bateria e os custos de energia antes de rodar um servidor em casa."
genre: ["IA local", "Laboratório doméstico"]
tags: ["inferência local", "reaproveitamento de hardware", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Um celular envia uma solicitação de chat a um computador de mesa enquanto um notebook executa uma tarefa separada de transcrição."
coverCaption: ""
---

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

## Inicie um chat local no computador mais potente

Use a compilação oficial do llama.cpp para seu sistema operacional e hardware. Escolha um **arquivo GGUF pequeno de um modelo ajustado para seguir instruções** cuja licença permita o uso pretendido. O formato GGUF empacota o modelo para ambientes de execução compatíveis. Com `llama-server` no PATH, carregue o arquivo local pelo terminal. [Documentação do servidor do llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Com as configurações padrão, o servidor escuta no endereço de loopback. Abra o endereço local exibido na inicialização em um navegador **no mesmo computador** e envie um prompt curto. Encerre o servidor em primeiro plano com `Ctrl+C` antes de medir o desempenho na mesma GPU. Se faltar memória para o modelo, reinicie com um modelo menor ou limite o contexto a 2.048 tokens com `llama-server -m /path/to/model.gguf -c 2048`. Reserve espaço dentro desse limite para o prompt e a resposta.

## Meça separadamente a velocidade interativa e a vazão em lote

Se você já tiver uma compilação do llama.cpp e um modelo local em formato GGUF, a ferramenta de benchmark do projeto testa separadamente o processamento do prompt e a geração da saída. Substitua o caminho de exemplo abaixo. Este exemplo da documentação usa 512 tokens de entrada, 128 tokens de saída e cinco repetições. [Opções do llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Registre a **taxa de processamento do prompt** (`pp`) e a **taxa de geração** (`tg`). Em seguida, cronometre o tempo entre o envio da sua solicitação real e o primeiro token visível, e entre o envio e o término da resposta. Um modelo que gera quatro tokens por segundo precisa de cerca de 64 segundos para escrever uma resposta de 256 tokens *depois que a geração começa*. Um prompt longo ou o carregamento a frio do modelo aumenta a espera pela primeira palavra. Para uma fila noturna, compare quantas tarefas são concluídas por hora com resultados aproveitáveis. Uma resposta rápida com código que falha ainda exige uma nova tentativa.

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
