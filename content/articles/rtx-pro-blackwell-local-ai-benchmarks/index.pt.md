---
title: "Benchmarks das GPUs NVIDIA RTX PRO Blackwell para IA local: de 16 a 96 GB"
date: 2026-11-29
lastmod: 2026-11-29
toc: true
draft: false
description: "Compare cinco GPUs RTX PRO Blackwell em chat local, geração de vídeo e execução simultânea de agentes de programação. Veja em quais tarefas 24, 32, 48 ou 96 GB de VRAM fazem diferença."
genre: ["Hardware para IA", "IA local"]
tags: ["NVIDIA RTX PRO Blackwell", "benchmarks de GPU", "VRAM", "agentes de programação", "geração de vídeo", "tempo até o primeiro token", "Qwen", "vLLM"]
cover: "/img/cover/rtx-pro-blackwell-local-ai-benchmarks.webp"
coverAlt: "Comparação de cinco placas RTX PRO Blackwell por capacidade de memória, dos 16 GB da 2000 aos 96 GB da 6000."
coverCaption: ""
---

Para uma estação de trabalho voltada a chat local e geração de vídeo, eu ficaria com a **RTX PRO 4500 de 32 GB**. A placa de 24 GB já rodou um modelo de 27 bilhões de parâmetros com precisão de 4 bits. Na de 32 GB, coube a versão de 8 bits, e a placa concluiu as nove tarefas de vídeo. Passar para 48 GB não fez nenhum modelo adicional entre os oito testados caber por inteiro na memória da GPU, mas elevou o número de agentes de programação simultâneos de **nove para 16**. [Benchmarks de Alex Ziskind](#references)

A escolha depende do que precisa caber na memória ao mesmo tempo. Para uso individual, dimensione a placa pelo modelo que pretende rodar ou pela renderização mais exigente. Para um servidor compartilhado, reserve memória para as conversas e para os pesos. Um servidor de inferência compartilha uma única cópia dos pesos entre os usuários. Cada conversa ativa ainda precisa de memória para sua própria entrada e resposta.

## De quanta memória um agente de programação precisa?

Um agente de programação lê arquivos, chama ferramentas e usa os resultados nos turnos seguintes. Cada sessão aberta mantém o estado da conversa na memória da GPU. O teste **Agent Headroom** reproduziu uma sessão de programação gravada, com chamadas de ferramentas, usando o mesmo modelo de 9B nas cinco placas. Cada agente tinha espaço para até 64.000 tokens de contexto. Um agente só entrou na contagem se concluiu todos os turnos. [Benchmark de agentes](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

Da menor à maior placa, multiplicar por seis a memória total permitiu atender **19 vezes mais agentes**. Uma única cópia do modelo ocupava memória em cada placa. A memória que sobrava depois de carregar o modelo acomodava mais sessões. Essas sessões ainda compartilhavam a capacidade de processamento e a largura de banda da memória. Nas duas cargas testadas, cada agente na 4500 gerou texto mais rápido que cada agente na 6000, mas a 6000 atendeu 29 agentes a mais ao mesmo tempo.

| Modelo RTX PRO e VRAM | Agentes que concluíram todos os turnos | Taxa de geração por agente nessa carga |
|---|---:|---:|
| **2000 · 16 GB** | 2 | Não informado |
| **4000 · 24 GB** | 5 | Não informado |
| **4500 · 32 GB** | 9 | Cerca de 61 tokens/s |
| **5000 · 48 GB** | 16 | Não informado |
| **6000 Max-Q · 96 GB** | 38 | Cerca de 19 tokens/s |

{{< figure src="agent-capacity.webp" alt="O número de agentes simultâneos que concluíram todos os turnos sobe de 2 para 5, 9, 16 e 38 entre as cinco placas RTX PRO." caption="Sessões concluídas com um único modelo de 9B compartilhado e uma janela de contexto de 64K por agente." >}}

## Por que os usuários ainda esperam mesmo com o modelo carregado?

O **tempo até o primeiro token** mede o intervalo entre o envio de uma solicitação e a chegada do primeiro trecho da resposta. No teste com 64 solicitações simultâneas ao vLLM, cada usuário enviou 1.024 tokens e pediu 256 tokens de volta. Com Gemma 4 31B, a espera pelo primeiro token caiu de **29 segundos na 5000 de 48 GB para 2,3 segundos na 6000 de 96 GB**. Para uma equipe esperando no terminal, esses 26,7 segundos pesam mais que a velocidade de geração do restante de uma resposta curta. [Benchmark de servidor compartilhado](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

A placa de 32 GB ilustra o efeito da fila com outro modelo. Depois de carregar o modelo de 27B, a 4500 tinha espaço para cerca de **65.000 tokens** no cache de chaves e valores (KV). O cache guarda as chaves e os valores dos tokens anteriores para que o modelo não precise recalculá-los a cada etapa. Se as 64 solicitações atingissem ao mesmo tempo seu comprimento total, somariam **81.920 tokens**, ou 64 × (1.024 + 256). Só as entradas já somavam 65.536 tokens, perto da estimativa arredondada da capacidade do cache. A espera pelo primeiro token chegou a **24,2 segundos**. A pressão sobre o cache ajuda a explicar a demora, embora a capacidade de processamento e a largura de banda também variem entre as placas. Use esses tempos como exemplos para essas cargas de trabalho. A estatística de latência usada, o número de execuções e as configurações do cache não foram informados. [Explicação do cache KV no vLLM](https://docs.vllm.ai/en/latest/design/paged_attention/)

Para uma comparação direta, a tabela e o gráfico abaixo usam **Gemma 4 31B** nas duas placas.

| Modelo RTX PRO e VRAM | Tempo até o primeiro token com 64 solicitações |
|---|---:|
| **5000 · 48 GB** | 29 segundos |
| **6000 Max-Q · 96 GB** | 2,3 segundos |

{{< figure src="first-token-wait.webp" alt="Tempo até o primeiro token com Gemma 4 31B e 64 solicitações: 29 segundos na RTX PRO 5000 e 2,3 segundos na RTX PRO 6000 Max-Q." caption="O modelo e o comprimento das solicitações são os mesmos nas duas placas. Barras mais curtas indicam menor espera." >}}

## Quando 24 GB e 32 GB fazem diferença em uma única tarefa

Para chat interativo, verifique primeiro se o modelo **cabe por inteiro na GPU**. As cinco placas rodaram na mesma estação de trabalho Dell Precision com processador Xeon e 128 GB de RAM do sistema. A placa de 96 GB era a RTX PRO 6000 Blackwell Max-Q Workstation Edition. Uma execução com Qwen 27B em 4 bits precisou de cerca de 16,6 GB. Na RTX PRO 2000 de 16 GB, a CPU fez parte do trabalho. Na RTX PRO 4000 de 24 GB, o modelo coube por inteiro. A taxa de geração subiu de **12,9 para 32,3 tokens por segundo**, cerca de 2,5 vezes a velocidade. A placa de 96 GB chegou a aproximadamente 80 tokens por segundo na mesma tarefa de chat. [Benchmark com um único usuário](https://www.youtube.com/watch?v=TX-9duOkdIg&t=193s)

| Modelo RTX PRO e VRAM | Onde o modelo de 4 bits rodou | Taxa de geração do Qwen 27B |
|---|---|---:|
| **2000 · 16 GB** | GPU e CPU | 12,9 tokens/s |
| **4000 · 24 GB** | Só na GPU | 32,3 tokens/s |
| **6000 Max-Q · 96 GB** | Só na GPU | Cerca de 80 tokens/s |

{{< figure src="chat-output.webp" alt="Com um único usuário, o Qwen 27B gera 12,9, 32,3 e cerca de 80 tokens por segundo em três GPUs RTX PRO." caption="Uma sessão de chat com precisão de 4 bits. A placa de 16 GB precisou de apoio da CPU." >}}

### O que você ganha ao passar de 32 para 48 GB?

Na comparação com **llama.cpp**, os mesmos seis dos oito modelos testados couberam nas duas placas. A 5000 de 48 GB foi mais rápida tanto no processamento da entrada quanto na geração da resposta. O benchmark não identifica o modelo usado para obter cada percentual. O modelo seguinte do conjunto de testes precisava de cerca de 60 GB. Uma carga hipotética de 40 GB daria à placa de 48 GB uma vantagem clara de capacidade. Para saber mais sobre precisão e contexto, consulte o [guia de hardware para Qwen com 32 GB](/articles/32gb-vram-qwen-27b-hardware-guide/).

| Etapa da inferência | Aumento da taxa na 5000 em relação à 4500 |
|---|---:|
| **Processamento da entrada** | Cerca de 30% |
| **Geração da resposta** | Cerca de 44% |

{{< figure src="phase-speed.webp" alt="A RTX PRO 5000 de 48 GB processa entradas cerca de 30% mais rápido e gera respostas cerca de 44% mais rápido que a RTX PRO 4500 de 32 GB." caption="Cada percentual compara a mesma etapa nas duas placas. Um aumento de 44% na taxa de geração reduz o tempo da tarefa em menos de 44%." >}}

### Qual placa conclui os nove clipes de vídeo?

Na geração de vídeo, o critério de conclusão é mais claro. O teste com **LTX 2.5** no ComfyUI combinou três resoluções com durações de 5, 10 e 20 segundos. Um clipe só entrou na contagem se toda a tarefa rodou na placa. A placa de 16 GB chegou a produzir um clipe em 720p transferindo dados da RAM do sistema durante a execução. Desativar esse recurso expôs o limite de memória. [Benchmark de geração de vídeo](https://www.youtube.com/watch?v=TX-9duOkdIg&t=341s)

| RTX PRO Blackwell | Clipes concluídos só na GPU | O que mudou |
|---|---:|---|
| **2000 · 16 GB** | 0 de 9 | Até a menor tarefa excedeu a memória da GPU. |
| **4000 · 24 GB** | 6 de 9 | Três tarefas ainda excederam o limite. |
| **4500 · 32 GB** | 9 de 9 | Gerar 20 segundos em 1080p levou quase nove minutos. |

{{< figure src="gpu-only-clips.webp" alt="Das nove tarefas de vídeo, a RTX PRO 2000 concluiu zero só na GPU, a 4000 concluiu seis e a 4500 concluiu nove." caption="Três resoluções e três durações no ComfyUI. Um clipe só contou se toda a geração ocorreu na GPU." >}}

Se você costuma produzir clipes de 20 segundos, use um deles como teste antes de comprar. O tempo de nove minutos se refere a um único clipe. A contagem mostra quais placas concluíram o conjunto inteiro, mas não informa os tempos das outras combinações de resolução e duração.

{{< youtube id="TX-9duOkdIg" enable="true" uploadDate="2026-11-28T08:53:46-08:00" title="5 NVIDIA GPUs… Where I’d Stop Spending" >}}

## Quanta energia custa concluir uma tarefa?

A métrica **tokens por joule** indica quanto texto uma GPU gera com determinada quantidade de energia. No chat com um único usuário e um modelo de 9B, as quatro placas menores entregaram **de 76 a 79 tokens por joule**, ante **51** na 6000. Nessas taxas, gerar 1.000 tokens consome cerca de **13 joules** nas placas menores e **20 joules** na 6000. Esses valores correspondem à energia da placa, medida com o NVIDIA SMI. Um medidor na tomada incluiria também o consumo da CPU e das ventoinhas, além das perdas da fonte de alimentação. [Benchmark de consumo de energia](https://www.youtube.com/watch?v=TX-9duOkdIg&t=777s) · [Definições da NVIDIA para a potência da placa](https://docs.nvidia.com/deploy/nvidia-smi/index.html)

Sob a carga de 64 usuários, as quatro placas menores entregaram cerca de 15 tokens por joule, ante cerca de 10 na 6000. A 4500 teve o menor consumo de energia da GPU reportado por imagem ou clipe concluído. Como a 2000 não concluiu nenhum clipe só na GPU, uma comparação em joules entre as cinco placas para o mesmo clipe gerado só na GPU daria uma impressão errada.

| Eficiência energética da placa | RTX PRO 2000 a 5000 | RTX PRO 6000 Max-Q |
|---|---:|---:|
| **Chat com modelo de 9B e um usuário** | 76–79 tokens/J | 51 tokens/J |
| **Atendimento a 64 usuários** | Cerca de 15 tokens/J | Cerca de 10 tokens/J |

{{< figure src="energy-efficiency.webp" alt="Eficiência energética da GPU em chat com um usuário e no atendimento a 64 usuários, medida em tokens gerados por joule para cada grupo de placas." caption="Valores mais altos indicam mais texto por joule de energia da GPU. A faixa de 76–79 abrange as quatro placas menores." >}}

Em um serviço compartilhado, avalie a energia por resposta junto com o tempo de espera que seus usuários toleram. Um clipe que termina durante a madrugada e um assistente de programação que deixa alguém esperando no editor têm prazos diferentes.

## O que mais as medições indicam?

**A projeção para duas placas de 48 GB é de 32 sessões de agentes. Uma única placa de 96 GB concluiu 38.** Suponha que cada 5000 rode sua própria cópia do modelo de 9B e que as solicitações sejam divididas igualmente entre elas. Dobrar as 16 sessões medidas dá uma projeção de 32 sessões concluídas no par. A 6000 Max-Q concluiu 38 sozinha, seis a mais, ou cerca de 19% acima da projeção. O teste de reprodução da sessão foi executado apenas nas configurações com uma placa. Dividir um único modelo entre as duas placas é outra configuração.

| Configuração para reproduzir a sessão com o modelo de 9B | Sessões | Base do resultado |
|---|---:|---|
| **Uma 5000 de 48 GB** | 16 | Medido |
| **Duas 5000 de 48 GB** | 32 | Projetado, 16 por cópia independente do modelo |
| **Uma 6000 Max-Q de 96 GB** | 38 | Medido |

{{< figure src="agent-deployment-options.webp" alt="Uma placa de 48 GB concluiu 16 sessões de agentes, e uma placa de 96 GB concluiu 38. A projeção para duas placas independentes de 48 GB é de 32 sessões." caption="A barra hachurada representa uma estimativa. O tempo de fila, a potência elétrica e a velocidade por agente na configuração com duas placas ainda precisam ser medidos." >}}

**Uma taxa de geração 44% maior reduz o tempo em menos de 44%.** Suponha que, na 4500, uma tarefa leve 50 segundos para processar a entrada e 50 segundos para gerar a resposta. Se os aumentos de taxa medidos, de 30% e 44%, se aplicarem ao seu modelo, a mesma tarefa leva cerca de **73 segundos** na 5000 (50 ÷ 1,30 para a entrada mais 50 ÷ 1,44 para a resposta). A economia é de cerca de 27 segundos, sem contar a espera na fila ou o carregamento do modelo. Cronometre as duas etapas da sua tarefa antes de avaliar o custo da troca.

**Considere cerca de 50% a mais de energia da GPU por token na 6000 para essas cargas de texto.** A energia por token é o inverso da taxa em tokens por joule. Para gerar o mesmo número de tokens com o modelo de 9B, dividir 76–79 por 51 indica **49–55% a mais de energia da GPU** na 6000. Os valores para 64 usuários dão uma estimativa semelhante, 15 ÷ 10, ou cerca de **50% a mais**. A espera menor pelo primeiro token ainda tem valor para uma equipe com alta demanda. Esse cálculo deixa de fora a tarifa de eletricidade e as horas de ociosidade.

## Qual RTX PRO eu escolheria?

Para **uma sessão de chat com um modelo de 27B e precisão de 4 bits**, eu escolheria a 4000 de 24 GB. Para **chat em 8 bits e o conjunto completo de tarefas de vídeo**, eu escolheria a 4500 de 32 GB. A 5000 de 48 GB faz sentido quando uma carga específica ultrapassa 32 GB ou quando dez a 16 agentes precisam concluir simultaneamente a sessão reproduzida no teste. Entre as placas testadas, a 6000 Max-Q de 96 GB se destacou na carga de 64 usuários com Gemma e na execução de modelos que não cabem em 48 GB.

Antes de comprar, registre a extensão da sua entrada mais longa em tokens, o pico de sessões simultâneas e quantos segundos seus usuários aceitam esperar pelo início da resposta. Reproduza essas condições com o modelo e a precisão que pretende usar. Para vídeo, inclua seu clipe mais longo e verifique se o renderizador usou a RAM do sistema. Mantenha o mesmo arquivo do modelo, a mesma versão do ambiente de execução e a mesma precisão do cache ao repetir os testes. A comparação das cinco placas não informa esses detalhes nem a variação entre execuções. Escolha a placa de menor capacidade que cumpra seu prazo.

### Encontre na Amazon os modelos de GPU testados

Confira a VRAM e a edição no anúncio, especialmente no caso da **5000 de 48 GB** e da **6000 Max-Q**. Como associado da Amazon, recebo comissões por compras qualificadas.

| RTX PRO Blackwell | Anúncio na Amazon dos EUA |
|---|---|
| **2000** | [RTX PRO 2000, 16 GB](https://www.amazon.com/dp/B0GLHTR212?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4000** | [RTX PRO 4000, 24 GB](https://www.amazon.com/dp/B0GLJYHH7W?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4500** | [RTX PRO 4500, 32 GB](https://www.amazon.com/dp/B0FJQHCPPS?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **5000** | [RTX PRO 5000, 48 GB](https://www.amazon.com/dp/B0GLHLSYPC?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **6000 Max-Q** | [RTX PRO 6000 Max-Q Workstation Edition, 96 GB](https://www.amazon.com/dp/B0FPZMMB23?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |

## Referências {#references}

- [Alex Ziskind, *5 NVIDIA GPUs… Where I’d Stop Spending*](https://www.youtube.com/watch?v=TX-9duOkdIg). Publicado em 28 de novembro de 2026. Configuração da estação de trabalho, cargas de teste e medições usadas nas tabelas e nos gráficos. A PNY forneceu parte do hardware usado na comparação.
- [Especificações das GPUs NVIDIA RTX PRO para desktops](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/). Linha de produtos e capacidades de memória.
- [vLLM, *Paged Attention*](https://docs.vllm.ai/en/latest/design/paged_attention/). Como o mecanismo de atenção organiza chaves e valores na memória da GPU.
- [NVIDIA System Management Interface](https://docs.nvidia.com/deploy/nvidia-smi/index.html). Definições das leituras de potência da placa.
