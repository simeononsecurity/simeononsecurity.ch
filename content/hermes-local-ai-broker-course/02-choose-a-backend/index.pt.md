---
title: "Lição 2: Ollama, vLLM, llama.cpp e Strata: escolhendo um backend de inferência local em 2026"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "Compare Ollama, vLLM, llama.cpp e Strata como backend de inferência por trás de um broker compatível com OpenAI. Ciclo de vida de carga, verificações de saúde, múltiplas GPUs e uma tabela de decisão para 2026."
genre: ["IA Local", "IA Auto-Hospedada", "Ferramentas de Desenvolvedor", "Infraestrutura de IA"]
tags: ["comparação entre Ollama e vLLM", "comparação entre llama.cpp e Ollama", "comparação entre vLLM e llama.cpp", "mecanismo de inferência strata", "backend de inferência local", "backend compatível com openai", "backend de broker de ia", "llm auto-hospedado", "runtime de llm local", "ciclo de vida de carga do modelo", "keep_alive ollama", "tensor paralelo vllm", "divisão de tensor llama.cpp", "n-gpu-layers", "quantização gguf", "awq gptq fp8", "quantização de cache kv", "saúde do llama-server", "verificação de saúde sem carga", "api ps ollama", "broker agnóstico de backend", "roteamento fixo", "descarregamento por timeout de inatividade", "inferência com múltiplas gpus", "offload de mistura de especialistas", "qwen3.8", "16 GB de VRAM", "agente de codificação local", "hermes agent", "fluxo de trabalho agêntico com broker"]
cover: "/img/cover/ollama-vllm-llamacpp-strata-backend-comparison-2026.webp"
coverAlt: "Uma ilustração comparando quatro backends de inferência local alimentando um único broker compatível com OpenAI, sobre um fundo escuro."
coverCaption: ""
archive-tags: ["llama.cpp vs ollama", "ollama vs vllm", "vllm vs llama.cpp"]
---
[Voltar ao curso Hermes Agent e IA Local (em inglês)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**O backend é o runtime que carrega os pesos do modelo e responde com tokens.** Em uma configuração com broker, seus agentes nunca falam com ele diretamente. Eles alcançam um broker compatível com OpenAI, e o broker encaminha cada requisição para um de vários backends em um host com GPU. Esta página compara os quatro backends que vale a pena executar ali em 2026: **Ollama**, **vLLM**, **llama.cpp** e **Strata**.

**A pergunta respondida aqui é estreita.** Não "qual runtime é melhor" em abstrato, mas "qual runtime fica atrás do meu broker para uma determinada GPU e carga de trabalho". A data de avaliação é 21 de outubro de 2026, com documentação dos runtimes verificada em 20 de outubro de 2026. O dimensionamento de hardware fica em guias separados, vinculados abaixo. Este artigo permanece na camada de backend.

## Principais conclusões

- **O Ollama é o único backend que o broker nunca cria.** Ele carrega sob demanda a cada requisição e descarrega em `keep_alive`, e é o único com uma visão real de residência sem carga.
- **O vLLM serve a maior superfície OpenAI e a maior taxa de transferência simultânea**, ao custo de uma carga lenta na inicialização do processo e de configuração de tensor paralelo.
- **O llama.cpp oferece a maior flexibilidade GGUF em hardware limitado**, com offload de GPU por camada, divisões fracionárias e quantização de cache KV.
- **O Strata mira um modelo de mistura de especialistas muito maior que a GPU**, mantendo os especialistas quentes na placa e o restante na RAM do sistema.
- **O broker, não o backend, geralmente controla o ciclo de vida do processo** para vLLM, llama.cpp e Strata, então liberar em inatividade significa que o broker para o processo.

**Pré-requisitos:** um host com GPU, um broker compatível com OpenAI funcionando na frente dele e familiaridade com a execução de um modelo local. Leia primeiro os guias de hardware se você ainda não dimensionou a VRAM para o modelo desejado.

**Tempo e dificuldade:** intermediário. Ler e escolher um backend leva cerca de quinze minutos. Instalar e ajustar o runtime escolhido leva mais tempo e depende do tamanho do modelo.

## Onde a inferência é executada {#onde-o-backend-se-posiciona}

Este artigo faz parte da série **Hermes Agent mais IA local: um fluxo de trabalho agêntico com broker**. O empilhamento segue uma direção:

- **Agentes** enviam requisições de chat no estilo OpenAI.
- **Um edge privado do Tailscale** carrega essas requisições dentro da sua tailnet. O padrão de edge público está fora do escopo aqui.
- **Um broker compatível com OpenAI** autentica, roteia por nome de modelo e gerencia processos de backend.
- **Backends** carregam pesos e geram tokens. Este artigo cobre os backends.

O broker expõe um endpoint e um namespace de modelo. Atrás dele, cada backend se comporta de forma diferente quando recebe pedidos para carregar, descarregar, relatar saúde, dividir entre GPUs e servir a superfície OpenAI. Essas diferenças decidem qual runtime você fixa para qual modelo.

______

## Os quatro motores de inferência {#os-quatro-backends-em-resumo}

**Escolha o backend pelo formato do modelo e pelas necessidades de ciclo de vida, não por lealdade à marca.** Cada um é compatível com OpenAI no caminho do broker, então o agente vê a mesma API independentemente do que roda por baixo.

| Backend | Papel atrás do broker |
|---|---|
| **Ollama** | Zero gerenciamento de processo pelo broker, carga sob demanda nativa e descarga em inatividade, armazenamento de modelos GGUF |
| **vLLM** | Máxima taxa de transferência simultânea e a maior superfície OpenAI em um modelo |
| **llama.cpp** | Flexibilidade GGUF em hardware limitado ou misto, offload de GPU refinado |
| **Strata** | Um modelo de mistura de especialistas muito maior que a GPU, com offload para a RAM do sistema |

*Para a maioria das configurações de agente de usuário único em uma GPU de consumo, o Ollama ou o llama.cpp é o ponto de partida. Recorra ao vLLM quando a simultaneidade importa e ao Strata quando o modelo é muito maior que a placa.*

## Como o intermediário gerencia os motores {#como-o-broker-conduz-cada-backend}

**O ciclo de vida de carga é a primeira diferença real.** O Ollama gerencia sua própria residência de modelo. Os outros três carregam um modelo no início do processo, então um broker os inicia na primeira requisição e os encerra quando ociosos.

| Backend | Carga do modelo e ciclo de vida |
|---|---|
| **Ollama** | Carga sob demanda nativa na primeira requisição. O broker nunca o cria. A descarga roda em `keep_alive` |
| **vLLM** | Carrega um modelo no início do processo. O broker inicia o processo na primeira requisição e o para quando ocioso |
| **llama.cpp** | Carrega um GGUF no início do processo. O broker inicia e para o processo `llama-server` |
| **Strata** | Carga no início do processo. O broker gerencia o início e a parada. O comportamento nativo de inatividade não está documentado |

A carga sob demanda do Ollama segue a [API do Ollama](https://github.com/ollama/ollama/blob/main/docs/api.md), onde `keep_alive` tem padrão `5m` e o valor `0` descarrega o modelo imediatamente. O broker conduz isso nativamente em vez de matar um processo. Para vLLM, llama.cpp e Strata, "descarregar em inatividade" significa que o broker para o processo filho na varredura de inatividade, liberando a VRAM que o processo ocupava.

**Uma ressalva sobre o comportamento de inatividade do vLLM.** O vLLM expõe endpoints nativos de modo de suspensão para liberar e recarregar a memória do motor sem reiniciar por completo. Um broker que para o processo não usa esses endpoints. Restrinja qualquer afirmação de que "a inatividade libera VRAM" no vLLM ao comportamento de parada do processo, a menos que seu broker conduza o modo de suspensão.

______

## Verificações de saúde sem carga

**Uma sonda de saúde deve dizer que um modelo está vivo sem forçar uma carga fria.** Apenas o Ollama oferece uma sonda desacoplada da carga. Os runtimes gerenciados pelo broker são verificados quanto a vivacidade enquanto o processo roda, e um backend descarregado é reportado como não carregado em vez de ser criado para responder a um ping.

| Backend | Sonda de vivacidade sem carga de modelo |
|---|---|
| **Ollama** | `GET /api/tags` lista modelos sem carregar. A residência aparece por `GET /api/ps` |
| **vLLM** | `GET /health` enquanto o processo roda. Descarregado aparece como não carregado, sem criação |
| **llama.cpp** | `GET /health` retorna 503 durante a carga e 200 quando pronto. Verificado apenas enquanto roda |
| **Strata** | Uma rota de saúde padrão responde 200 enquanto o processo de propriedade do broker roda |

O `GET /api/ps` do Ollama é o destaque. Ele reporta o que está residente em VRAM e RAM agora, uma visão que os outros três não oferecem sem carregar.

**Trate o `/health` do llama.cpp como um portão de prontidão, não como um ping puro de vivacidade.** O [README do servidor](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) documenta uma resposta 503 informando "Loading model" durante a carga dos pesos e uma resposta 200 informando `{"status":"ok"}` quando pronto. Considere a janela de 503 ao ajustar os tempos limite de prontidão.

Um par mínimo de sondas se parece com isto. Os dois comandos não foram testados e são ilustrativos, e host e porta são marcadores de posição conforme a regra de redação.

```bash
curl http://<backend-host>:<port>/api/tags
```

```bash
curl http://<backend-host>:<port>/health
```

Comportamento documentado do `/health` do llama.cpp, do README do servidor verificado em 20 de outubro de 2026, não de saída capturada:

```text
Carregando:  HTTP 503, o corpo informa "Loading model"
Pronto:      HTTP 200, o corpo informa {"status":"ok"}
```

## Controle de múltiplas GPUs

**Cada backend divide um modelo entre placas com um botão diferente.** O llama.cpp usa divisões fracionárias, o vLLM usa um grau paralelo inteiro, o Ollama define o posicionamento no daemon e o Strata mantém a divisão específica da implantação.

| Backend | Mecanismo de múltiplas GPUs |
|---|---|
| **Ollama** | Definido no daemon com `CUDA_VISIBLE_DEVICES` e `OLLAMA_*`, não pelo broker |
| **vLLM** | `--tensor-parallel-size` (inteiro) e `--pipeline-parallel-size`, além de `--gpu-memory-utilization` |
| **llama.cpp** | `--split-mode {layer,row,tensor}` com frações em `--tensor-split` e offload em `--n-gpu-layers` |
| **Strata** | Duas ou três placas do mesmo fabricante compartilham um modelo. Os sinalizadores exatos de divisão são específicos da implantação |

A divisão prática é esta. O vLLM quer GPUs inteiras e um grau paralelo, então duas placas significam `--tensor-parallel-size 2`. O llama.cpp aceita frações por `--tensor-split` e descarrega um número escolhido de camadas com `--n-gpu-layers`, o que combina com placas desiguais ou uma mistura de placa e CPU. A documentação pública do Strata afirma que duas ou três placas de um mesmo fabricante compartilham um modelo e não publica um sinalizador de divisão no estilo do broker, então trate seu mapeamento de múltiplas GPUs como específico da implantação, não como uma CLI confirmada.

______

## Superfície compatível com OpenAI

**Os quatro servem `POST /v1/chat/completions` pelo broker**, com streaming e sem streaming, com o modelo upstream fixado no id de modelo do runtime. Além desse piso comum, as superfícies divergem.

| Backend | Endpoints expostos |
|---|---|
| **Ollama** | `/v1/chat/completions` compatível com OpenAI, além de `/api/*` nativo. Chat e streaming |
| **vLLM** | A mais ampla: `/v1/completions`, `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`, `/v1/models`, `/v1/messages` da Anthropic |
| **llama.cpp** | Chat, completions e embeddings da OpenAI, `/v1/messages` da Anthropic, uma rota de rerank e JSON com esquema restrito |
| **Strata** | `/v1` compatível com OpenAI, `/v1/messages` da Anthropic e `/v1/responses` do OpenAI Responses |

**Um detalhe do vLLM afeta o roteamento.** O vLLM ignora o campo `user` da OpenAI, como observado na [referência de serviço online do vLLM](https://docs.vllm.ai/en/latest/serving/online_serving/). Se você depende de roteamento fixo de sessão, conduza-o com o cabeçalho de sessão do próprio broker em vez do valor `user`, já que o vLLM não honra `user`.

**O llama.cpp adiciona saída com esquema restrito.** Seu servidor suporta restrições de gramática GBNF, então você força uma estrutura JSON válida no backend. Observe que a rota nativa `/completion` não é compatível com OpenAI. Use `/v1/completions` para clientes OpenAI.

## Quantização e formato dos pesos

**O formato do modelo decide qual backend você sequer considera.** Três dos quatro vivem no mundo GGUF. O vLLM é a exceção.

| Backend | Formato de quantização e pesos |
|---|---|
| **Ollama** | Armazenamento de modelos GGUF, quant escolhido por `model:tag`, como `q4_0` ou `q8_0` |
| **vLLM** | Pesos no formato Hugging Face, FP16 e BF16, além de AWQ, GPTQ e FP8, dependendo da versão |
| **llama.cpp** | GGUF, F16 e quantizado, com quant de cache KV selecionável por `--cache-type-k` e `--cache-type-v` |
| **Strata** | GGUF, construído sobre llama.cpp e ggml, com variantes IQ3_S, Q2_0 e IQ2_XS |

*O suporte a quantização do vLLM depende da versão. Fixe qualquer afirmação sobre AWQ, GPTQ ou FP8 na versão instalada do vLLM em vez de presumir uma matriz fixa.*

## A realidade da VRAM antes de decidir

**O tamanho do arquivo de pesos é um piso, não um orçamento.** O tamanho de um arquivo GGUF em GB decimais informa os pesos, não a memória em execução. Some o cache KV, que cresce com o comprimento do contexto, mais os buffers do runtime.

Para ter uma noção de escala em um modelo da classe 27B, tabelas publicadas de arquivos GGUF mostram um peso Qwen3.8 27B Q4_K_M em **17,44 GB** e um peso ISTA-DASLab GSQ-RCO IQ3_S em **11,8 GB**. Uma placa de 16 GiB comporta cerca de 17,18 bilhões de bytes, então os pesos Q4_K_M não deixam espaço antes do cache KV, enquanto o IQ3_S deixa. Esses são apenas tamanhos de pesos e não incluem a memória do runtime.

Não recalcule orçamentos completos aqui. Os guias de hardware já fazem a aritmética:

- [16 GB de VRAM bastam para um LLM local?](/articles/is-16gb-vram-enough-local-llm/) para o caso de 16 GiB.
- [Guia de modelo, GPU e contexto para IA local](/articles/local-ai-model-gpu-context-guide/) para combinar o tamanho do modelo com placa e contexto.
- [Curso de servidor de IA local seguro (em inglês)](https://simeononsecurity.com/local-ai-secure-server-course-start/) para a montagem de ponta a ponta.

### Calcule o espaço restante

No exemplo de **11,8 GB**, divida 11,8 bilhões de bytes por 1.073.741.824 para obter cerca de **10,99 GiB**. Se todos esses dados forem carregados em um dispositivo de 16 GiB, sobram cerca de **5,01 GiB** antes das outras alocações. Se a tela e as demais tarefas já ocupam 2 GiB, restam cerca de **3,01 GiB** para o contexto, os buffers de execução e a margem de reserva.

Compare o pico de uso durante a solicitação mais longa que você pretende executar com a capacidade disponível. Uma resposta curta no chat não verifica se a solicitação longa cabe na memória.

## Strata e o caso do modelo superdimensionado

**O Strata existe para um trabalho: rodar um modelo muito maior que a GPU.** O [projeto Strata](https://github.com/Niko1221/Strata) roda o Qwen3.8-Flash-Next, um modelo de mistura de especialistas com 125 bilhões de parâmetros, em um PC gamer, mantendo especialistas usados com frequência na placa e o conjunto completo de especialistas na RAM do sistema. O projeto tem licença MIT e é construído sobre llama.cpp e ggml.

Uma execução publicada por terceiros ilustra a divisão de memória. Em uma RTX 4060 Ti com 16 GB de VRAM e 64 GB de RAM, a configuração relatada carregou 46,84 GiB de pesos de especialistas e manteve 4.431 especialistas residentes em 8,45 GiB de memória de GPU, usando IQ3_S com contexto de 65.536. Esses números descrevem uma execução relatada em um modelo de mistura de especialistas. Não os generalize para um modelo denso de 7B ou 27B. O [artigo sobre codificação local com Strata e OpenCode](/articles/strata-opencode-local-coding-agent-16gb/) cobre esta configuração por completo.

**Trate os detalhes de ciclo de vida do Strata como gerenciados pelo broker.** Sua documentação pública descreve o aplicativo em localhost e as superfícies OpenAI, Anthropic e Responses, mas não publica um caminho de saúde no estilo do broker, um mecanismo de desligamento por inatividade ou sinalizadores exatos de múltiplas GPUs. Deixe o broker controlar o início e a parada, e verifique qualquer comportamento nativo de inatividade ou divisão na versão instalada.

______

## Qual motor de inferência escolher {#qual-backend-atrás-do-seu-broker}

**Combine o backend com o formato do modelo, a GPU e a simultaneidade esperada.** As regras abaixo mapeiam diretamente para as diferenças acima.

- **Escolha o Ollama quando quiser zero gerenciamento de processo pelo broker e descarga nativa em inatividade.** É o único backend que o broker não cria. Ele carrega sob demanda a cada requisição, descarrega em `keep_alive` e oferece uma visão real de residência sem carga por `/api/ps`.
- **Escolha o vLLM quando precisar de taxa de transferência simultânea e da maior superfície OpenAI em um modelo.** Espere uma primeira requisição lenta enquanto ele carrega na inicialização, dimensione os tempos limite de prontidão com folga e conduza o roteamento fixo com o cabeçalho de sessão do broker, já que o vLLM ignora `user`.
- **Escolha o llama.cpp quando quiser flexibilidade GGUF em hardware limitado ou misto.** Offload por camada, divisões fracionárias de GPU, quantização de cache KV, JSON restrito por GBNF e as superfícies OpenAI e Anthropic. Lembre-se da janela de 503 no `/health` durante a carga.
- **Escolha o Strata quando o objetivo for um modelo de mistura de especialistas muito maior que a GPU.** Ele mantém especialistas quentes na placa e o restante na RAM. Deixe o broker gerenciar o processo e trate detalhes de inatividade, saúde e divisão como específicos da implantação.

| Se você quer | Comece com |
|---|---|
| **Nenhum cuidado com processos e descarga nativa** | Ollama |
| **Alta simultaneidade e a maior superfície de API** | vLLM |
| **Offload refinado em uma GPU pequena ou mista** | llama.cpp |
| **Um modelo MoE com mais de 100B em uma placa de consumo** | Strata |

## Agrupe os motores atrás do intermediário {#coloque-qualquer-um-deles-atrás-de-um-pool}

**Quando um nome de modelo público precisa de capacidade ou failover, agrupe vários backends em um pool do broker.** O roteamento fixo mantém uma conversa quente em um membro do pool para localidade de KV, e o failover tenta outro membro em caso de erro antes do primeiro byte de um stream. O failover nunca muda silenciosamente para um modelo diferente. Um membro que desaparece é marcado como falho pela verificação de saúde sem carga em vez de ser criado para responder.

É aqui que o broker justifica seu lugar. O agente mantém um endpoint e um nome de modelo enquanto a camada de backend escala, drena e se recupera por baixo.

## Próximos passos

- Leia [Um endpoint para cada modelo: construindo um broker de IA compatível com OpenAI (em inglês)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/) para a camada que roteia para esses backends.
- Leia [Roteamento automático entre IA local e na nuvem em uma só mistura (em inglês)](https://simeononsecurity.com/hermes-local-ai-broker-course/04-auto-routing-local-and-cloud/) para combinar backends locais com modelos hospedados.
- Leia o guia mestre da série, [Hermes Agent mais IA local: um fluxo de trabalho agêntico com broker (em inglês)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/), para a pilha completa.
- Dimensione seu hardware com o [Guia de modelo, GPU e contexto para IA local](/articles/local-ai-model-gpu-context-guide/) antes de decidir por um modelo.

Continue com [Lição 3: O broker compatível com OpenAI (em inglês)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
