---
title: "Lição 1: Hermes Agent para segurança e automação: perfis, skills e bots explicados"
date: 2026-10-21
lastmod: 2026-12-31
toc: true
draft: false
description: "Entenda o Hermes Agent e suas partes, perfis, skills, memória, bots, o gateway e o quadro kanban, e aprenda quando o modelo persistente supera um agente de codificação CLI por projeto."
genre: ["Inteligência Artificial", "Automação", "Auto-Hospedado", "Segurança de IA"]
tags: ["hermes agent", "perfis do hermes", "bots do hermes", "modo bot", "orquestração de agentes de ia", "multiagente", "dispatcher do kanban", "skills de agente", "divulgação progressiva", "memória persistente", "agentes de ia locais", "endpoint compatível com openai", "ollama", "vllm", "llama.cpp", "tailscale", "edge privado", "broker de ia", "agente de codificação cli", "automação de segurança", "perfis de agente", "gateway de agente", "agentes agendados", "agentes cron", "delegar tarefa", "subagentes", "ia auto-hospedada", "agentskills.io", "model context protocol", "ia de home lab"]
cover: "/img/cover/hermes-agent-overview-security-automation.webp"
coverAlt: "Ilustração de vários perfis de agente rotulados ligados a um quadro de coordenação compartilhado e a um endpoint de modelo local, sobre um fundo escuro"
coverCaption: ""
---
[Voltar ao curso Hermes Agent e IA Local (em inglês)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**O Hermes Agent é uma plataforma de agentes persistente, não uma janela de chat única.** Ele dá a cada assistente seu próprio diretório inicial, com configuração, memória, skills, credenciais e trabalho agendado separados. Uma instalação executa vários agentes nomeados ao mesmo tempo e os coordena por um quadro compartilhado.

**Um agente de codificação CLI por projeto vive dentro de um repositório por uma sessão.** O Hermes mantém estado entre sessões e entre projetos, entrega mensagens em plataformas de chat e executa tarefas agendadas por conta própria. Esta página define as partes, mapeia os termos e mostra quando o modelo persistente justifica a configuração extra. As afirmações aqui vêm da documentação do Hermes revisada em **21 de outubro de 2026**.

<!--more-->

## Principais conclusões

- **Um perfil é um lar de agente separado**, com sua própria configuração, chaves, memória, skills, tarefas cron e banco de dados.
- **Skills carregam sob demanda**, então o conhecimento procedural entra no prompt apenas quando o trabalho precisa dele.
- **A memória permanece pequena e sempre presente**, enquanto a busca de sessões cuida da recuperação ilimitada.
- **O gateway hospeda um dispatcher**, que roteia cartões do quadro para o perfil nomeado em cada cartão.
- **Recorra ao Hermes em vez de um agente CLI por projeto** quando o trabalho atravessa sessões, projetos, agendas ou vários agentes coordenados.

## Antes de começar

**Pré-requisitos:** uma instalação do Hermes funcionando e familiaridade com a linha de comando. Você precisa de um provedor de modelo, local ou hospedado, acessível por um endpoint compatível com OpenAI. Não é necessário conhecimento de kanban ou multiagente.

**Tempo estimado:** cerca de 15 minutos de leitura e aproximadamente uma hora para colocar um segundo perfil e um primeiro cartão no quadro. **Dificuldade:** iniciante a intermediário.

**Escopo:** esta é a primeira página da série **Hermes Agent e IA local: um fluxo de trabalho com broker**. Ela cobre a camada de agentes. Páginas posteriores cobrem o edge privado, o broker e os backends.

## O que é o Hermes Agent?

**Hermes Agent** é o produto. **O agente** é o assistente em execução que responde a você. **Um perfil** é o lar persistente no qual o agente lê e escreve. Manter esses três termos separados elimina a maior parte da confusão em configurações multiagente.

Um perfil é um diretório inicial separado do Hermes em **`~/.hermes/profiles/<name>/`**. Cada um contém seu próprio **`config.yaml`**, **`.env`**, **`SOUL.md`**, memórias, sessões, skills, tarefas cron e banco de dados de estado. O Hermes trata um diretório como perfil apenas quando ele carrega um arquivo de identidade, como `config.yaml`, `.env`, `SOUL.md`, `profile.yaml`, `auth.json` ou `state.db`. Uma pasta vazia deixada pelos logs é ignorada.

As palavras em torno de perfis têm significados precisos. Use a tabela abaixo como glossário para o restante desta página.

| Termo | Significado |
|---|---|
| **perfil** | Um lar persistente do Hermes com sua própria configuração, chaves, memória, sessões, skills, cron e estado |
| **agente** | O assistente ativo usando um perfil. O nome do produto é Hermes Agent |
| **Bot** | Um perfil exposto na lista do Modo Bot, com um avatar e um chat fixado |
| **bot de mensagens** | Uma conta de Telegram, Discord ou Slack conectada ao gateway pelo token do bot |
| **subagente** | Um filho de `delegate_task` com uma conversa nova, criado para uma subtarefa de raciocínio |

*Todo Bot é um perfil. Nem todo perfil é um Bot.* A [documentação oficial de perfis](https://hermes-agent.nousresearch.com/docs/user-guide/profiles) afirma cada uma dessas definições diretamente.

## Perfis: um lar por agente

**Crie um perfil e ele se torna seu próprio alias de comando.** Um perfil chamado `coder` oferece `coder chat`, `coder setup` e `coder gateway start` imediatamente. O alias mantém agentes separados fora do estado uns dos outros.

Os comandos a seguir criam um segundo perfil. Eles não foram testados, são exemplos ilustrativos baseados no guia de início rápido documentado.

```bash
hermes profile create researcher
researcher setup
researcher chat
```

**Mantenha um agente por lar.** Apontar dois processos de agente para o mesmo perfil faz ambos escreverem memória automaticamente, e cada um carrega as escritas do outro no prompt de sistema no início da sessão. Dois escritores em um lar acumulam as entradas um do outro em um estado que ninguém escreveu. A correção é um perfil por agente, com um provedor de memória externo quando os agentes precisam compartilhar.

**Por que um leitor de segurança ou automação se importa:** perfis separados oferecem credenciais separadas e trilhas de auditoria separadas. Um agente de pesquisa com chaves somente leitura e um agente de implantação com chaves de escrita nunca compartilham um `.env`, então um erro em um não alcança o outro.

## Procedimentos carregados quando necessário {#skills-conhecimento-sob-demanda}

**Skills são documentos de conhecimento sob demanda carregados com divulgação progressiva.** O agente lista as skills primeiro, abre uma quando uma tarefa corresponde e lê um arquivo vinculado apenas quando precisa do detalhe. O conteúdo completo entra no prompt somente na última etapa, o que mantém o uso de tokens baixo.

O padrão de carregamento tem três níveis:

- **`skills_list()`** retorna o catálogo de nomes e gatilhos de uma linha, cerca de 3.000 tokens.
- **`skill_view(name)`** carrega o corpo completo do `SKILL.md` de uma skill quando o trabalho exige.
- **`skill_view(name, path)`** abre uma referência, template ou script vinculado dentro da skill.

Skills ficam em **`~/.hermes/skills/`**, a fonte da verdade. Skills incluídas são semeadas na instalação e em cada `hermes update`. Skills instaladas pelo hub e criadas por agentes chegam ao mesmo lugar, e um perfil opta por sair com um marcador `.no-bundled-skills`. O formato segue o [padrão aberto agentskills.io](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), então uma skill escrita para um host é lida em outro.

> **Conclusão principal:** skills escalam conhecimento sem inflar cada prompt. O agente paga o custo de tokens de um procedimento apenas quando executa o procedimento.

## Memória e procedimentos sob demanda {#memória-versus-skills}

**Memória é um armazenamento pequeno de fatos sempre presentes. Skills são procedimentos sob demanda.** Misturar os dois é um erro comum, então a divisão abaixo importa. A memória viaja no prompt de sistema a cada turno, por isso permanece minúscula. Skills carregam apenas quando relevantes, por isso guardam o material longo.

| Armazenamento | O que guarda | Tamanho e carregamento |
|---|---|---|
| **`MEMORY.md`** | Fatos do ambiente, convenções, lições | 2.200 caracteres (~800 tokens), sempre no prompt |
| **`USER.md`** | Identidade e preferências do usuário | 1.375 caracteres (~500 tokens), sempre no prompt |
| **skills** | Conhecimento procedural | Carregadas sob demanda, sem custo de prompt até serem abertas |
| **busca de sessões** | Recuperação de "discutimos X" | Ilimitada, busca de texto completo em sessões passadas |

Os dois arquivos de memória ficam em **`~/.hermes/memories/`** e são injetados como um instantâneo congelado no início da sessão. **A memória não se compacta automaticamente.** Uma escrita acima do limite de caracteres retorna um erro em vez de descartar entradas em silêncio, então o agente consolida ou remove entradas no mesmo turno e tenta de novo. A busca de sessões, apoiada por busca de texto completo no banco de dados de estado, é a ferramenta separada para recuperação ilimitada. A [documentação de memória persistente](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory) descreve os dois comportamentos.

## Perfis do Hermes Agent e contas de mensagens {#bots-e-bots-de-mensagens}

**Um Bot é um perfil, sem nenhum primitivo novo para aprender.** O Modo Bot é uma interface de desktop sobre o perfil, então um Bot tem seu próprio papel, modelo, memória, skills e avatar, todos armazenados em `~/.hermes/profiles/<name>/`. A CLI alcança o mesmo agente com `hermes -p <bot> chat`, e as rotinas de um Bot aparecem em `hermes cron list`.

A palavra "bot" tem dois significados, então mantenha-os separados:

- Um **Bot** é um perfil mostrado na lista do Modo Bot. Você constrói um especialista uma vez e ele permanece disponível.
- Um **bot de mensagens** é uma conta de plataforma, como uma conta de Telegram ou Discord, conectada pelo gateway e identificada pelo token do bot.

Um **subagente** não é nenhum dos dois. É um filho de `delegate_task` com uma conversa nova, criado para uma subtarefa de raciocínio e encerrado quando a subtarefa termina. A [documentação do Modo Bot](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode) confirma a equivalência entre um Bot e o perfil por trás dele.

## Entrega de mensagens e distribuição de tarefas {#o-gateway-e-o-dispatcher}

**O gateway é o processo host de longa duração.** Ele entrega mensagens de plataformas, executa cron e rotinas e hospeda o **dispatcher** do kanban por padrão. Apenas um gateway possui o dispatcher, então gateways nunca disputam para criar o mesmo trabalho. Outros gateways por perfil desligam o dispatcher e mantêm a entrega de mensagens sob responsabilidade do perfil.

O dispatcher é um loop, padrão a cada 60 segundos, com um conjunto estável de funções:

- **Promove** tarefas prontas e recupera reivindicações obsoletas ou travadas.
- **Reivindica** uma tarefa de forma atômica para que dois workers nunca peguem o mesmo cartão.
- **Cria** o perfil nomeado no cartão como seu próprio processo do sistema operacional.

**Responsável desconhecido significa descarte silencioso.** Um cartão cujo responsável não é um nome de perfil real nunca é despachado e fica esperando sem erro. Baseie cada cartão em um perfil de `hermes profile list` antes de criá-lo. Esse único modo de falha causa mais quadros travados do que qualquer outro.

## Coordene as tarefas com um quadro Kanban {#o-quadro-kanban-trabalho-coordenado}

**O quadro transforma vários perfis em um pipeline de trabalho.** Cada unidade de trabalho é um **cartão**, com um responsável, um status, pais, filhos, comentários e uma passagem de bastão. O dispatcher compara o responsável do cartão com um perfil e executa o perfil correspondente no workspace fixado do cartão, com a identidade da tarefa definida no ambiente e um bloco de orientação adicionado ao prompt de sistema.

Dependências condicionam o fluxo. Um cartão filho espera no backlog até que todos os pais cheguem a **done**, então é promovido a **ready**. A tarefa decomposta original permanece viva como pai, para que seu orquestrador acorde e julgue o resultado quando os filhos terminarem.

O ciclo de vida documentado move uma reivindicação por um conjunto fixo de estados:

| Estágio | Significado |
|---|---|
| **ready** | Promovido e aguardando um worker livre |
| **running** | Reivindicado, um processo worker está ativo |
| **review** | Entregue para uma segunda verificação antes de done |
| **blocked** | Aguardando entrada humana ou uma dependência externa |
| **done / archived** | Terminal, resultado registrado |

Workers conduzem o quadro por um **conjunto de ferramentas `kanban_*`** dedicado, não executando `hermes kanban` no shell. O resumo de conclusão de um worker é um autorrelato, não um fato verificado. Para qualquer coisa com efeitos colaterais, como arquivos escritos ou uploads, o orquestrador ou uma faixa de revisão verifica a saída de forma independente antes que o trabalho seja final. A [referência do Kanban](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban) documenta o quadro, o ciclo de vida e o conjunto de ferramentas.

## Quando o Hermes Agent supera um agente CLI por projeto {#quando-o-hermes-supera-um-agente-cli-por-projeto}

**Um agente de codificação CLI por projeto tem escopo de um repositório por uma sessão.** É a ferramenta certa para edições focadas dentro de um checkout. O Hermes adiciona persistência, agendamento, mensagens e coordenação multiagente, ao custo de mais configuração. Escolha pela forma do trabalho, não pela marca.

| Carga de trabalho | Melhor opção | Por quê |
|---|---|---|
| **Edições pontuais em um único repositório** | Agente CLI por projeto | Escopo de sessão, sem infraestrutura permanente |
| **Trabalho retomado entre sessões** | Perfil do Hermes | Memória e skills persistem no lar do perfil |
| **Vários agentes em uma tarefa compartilhada** | Quadro kanban do Hermes | Cartões duráveis, pais e despacho de dono único |
| **Trabalhos agendados ou recorrentes** | Cron e rotinas do Hermes | Os trabalhos rodam sob o gateway sem uma pessoa presente |
| **Entrega em plataforma de chat** | Bot de mensagens do Hermes | O gateway roteia Telegram, Discord ou Slack |
| **Credenciais separadas por papel** | Perfis do Hermes | Cada lar tem seu próprio `.env` e trilha de auditoria |

*Para uma visão centrada no modelo do software em torno de uma chamada de modelo, veja o guia complementar sobre harnesses de agente em [Próximos passos](#próximos-passos).* A regra curta: recorra ao Hermes quando estado, agenda, isolamento ou coordenação duram mais que uma sessão. Mantenha um agente CLI por projeto para tarefas limitadas dentro do repositório.

## Onde os modelos locais se encaixam

**Um perfil resolve seu modelo a partir de `config.yaml`, então o endpoint é configuração, não código.** O Hermes fala com qualquer endpoint compatível com OpenAI por `provider: "custom"`, e os aliases `ollama`, `vllm` e `llamacpp` mapeiam para o mesmo caminho personalizado com um `base_url`. Uma URL base atende todos os modelos que o endpoint lista.

A série empilha quatro camadas. O agente fica no topo, e cada camada abaixo esconde uma preocupação da camada acima:

- **Agentes** são os perfis do Hermes e os Bots descritos nesta página.
- **Edge privado** é o **Tailscale Aperture**, um gateway com identidade de tailnet e sem portas públicas, então apenas dispositivos da sua tailnet o alcançam.
- **Broker** é um endpoint agnóstico de backend e compatível com OpenAI na frente de vários servidores de modelo.
- **Backends** são os processos de serviço, como Ollama, vLLM, llama.cpp ou Strata, um endpoint cada.

Um edge público como o LiteLLM está fora do escopo desta série, que usa o caminho privado, somente de tailnet. O trecho de perfil a seguir aponta um agente para um edge privado. É um exemplo não testado e ilustrativo, e todo valor entre colchetes angulares é um marcador de posição.

```yaml
model:
  default: "<MODEL_ID>"
  provider: "custom"
  base_url: "https://<APERTURE_HOST>/v1"
  api_mode: chat_completions

model_overrides:
  custom:
    "<MODEL_ID>":
      context_window: 131072
```

**Fixe os valores reais quando o endpoint os reporta de forma incorreta.** Um edge compatível com OpenAI às vezes anuncia uma janela de contexto errada ou espera `/v1/chat/completions` enquanto um perfil usa por padrão uma API de mensagens. Defina `model_overrides.<provider>.<model>.context_window` e `model.api_mode: chat_completions` para remover as suposições. Um cartão kanban que passa `model=` ou `provider=` substitui o perfil para aquele cartão.

## Exemplo prático: distribuir trabalho para dois perfis

**O padrão é um cartão pai e um filho condicionado.** Um perfil de pesquisa reúne fontes, depois um perfil de redação escreve a partir da pesquisa concluída. O filho permanece no backlog até o pai chegar a done.

Estes comandos não foram testados, são exemplos ilustrativos. Substitua cada marcador de posição e nunca cole um host, chave ou caminho de usuário real em um cartão.

```bash
hermes kanban create "Research: retrieval corpus sources" \
  --assignee researcher

hermes kanban create "Draft: corpus ingestion guide" \
  --assignee writer \
  --parents <PARENT_TASK_ID>
```

Em um agente orquestrador, o mesmo fluxo roda como chamadas de ferramenta em vez de verbos de CLI. O agente chama `kanban_create` para o pai, captura o id retornado e então chama `kanban_create` para o filho com o id capturado em `parents`. O redator lê a pesquisa pelo próprio `kanban_show`, que retorna a passagem de bastão do pai para tratar como verdade de referência.

Inicie o host que executa o quadro com os comandos a seguir. Eles não foram testados, são exemplos ilustrativos.

```bash
hermes kanban init
hermes gateway start
hermes kanban watch
```

> **Resultado esperado:** o cartão do redator permanece no backlog, então é promovido a ready no momento em que o cartão do pesquisador chega a done, e o dispatcher cria o perfil de redação no workspace do cartão.

### Verifique a primeira transferência

Os cartões de pesquisa e redação acima formam uma **sequência**. No início, só um cartão está pronto. Para representar a distribuição em paralelo no papel, desenhe um segundo cartão de pesquisa independente para verificar os termos da licença, ao lado da revisão da fonte. Quem redige precisa esperar pelos dois resultados. Se a revisão da fonte acabar primeiro, os detalhes das permissões ainda estarão em falta.

Antes de redigir, associe cada transferência a um trecho da fonte. Se um cartão consta como concluído mas o documento está inacessível, a afirmação correspondente ainda não foi verificada.

## Solução de problemas

Modos de falha comuns, cada um formulado para que você o reconheça antes que custe uma hora.

- **Responsável desconhecido, cartão travado.** Um cartão cujo responsável não é um perfil real nunca é despachado e não mostra erro. Verifique o nome em `hermes profile list` antes de criar o cartão.
- **A linha de status fica atrás da realidade.** Um gateway reporta ocioso enquanto um worker termina seu último turno, e o dispatcher recolhe um worker concluído apenas após um pequeno atraso. Leia o evento terminal da tarefa, não a linha de status, para confirmar que uma execução terminou.
- **Conclusão autorreportada não é verificação.** Um resumo de `kanban_complete` é uma alegação. Para efeitos colaterais externos, exija um caminho, URL ou id e inspecione antes de considerar o trabalho concluído.
- **Prompts de aprovação em arquivos protegidos.** Escrever em `.env` ou na configuração do provedor dispara um prompt de aprovação de comando, e um worker sem interface trava nele. Mantenha workers longe de arquivos protegidos a menos que a tarefa exija, e nunca deixe um worker digitar um segredo.
- **Dois agentes, um lar.** Compartilhar um perfil entre processos acumula memória escrita automaticamente em um estado que ninguém escreveu. Dê a cada agente seu próprio perfil.
- **O endpoint reporta contexto a menos ou modo de API errado.** Um edge compatível com OpenAI anuncia uma janela errada ou espera uma rota diferente, o que produz fallback silencioso ou 404s. Fixe `context_window` e `api_mode` explicitamente.
- **Escrita de memória rejeitada.** Uma escrita de memória acima do limite retorna um erro em vez de descartar entradas. Consolide ou remova entradas no mesmo turno e tente de novo.

## Próximos passos

Agora você conhece as partes do Hermes Agent e o ponto em que o modelo persistente justifica sua configuração. Continue com o restante da série e os guias relacionados abaixo.

- Monte uma lista de agentes e distribua trabalho em [Bots e perfis do Hermes: um fluxo de trabalho de distribuição (em inglês)](https://simeononsecurity.com/hermes-local-ai-broker-course/07-bot-profiles-fan-out/).
- Coloque um endpoint na frente de vários servidores de modelo em [O broker de IA compatível com OpenAI (em inglês)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
- Adicione o edge privado somente de tailnet em [Tailscale Aperture como gateway de IA local (em inglês)](https://simeononsecurity.com/hermes-local-ai-broker-course/05-tailscale-aperture-private-edge/).
- Leia a arquitetura completa em [Hermes Agent e IA local: um fluxo de trabalho com broker (em inglês)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/).
- Compare o software em torno de uma chamada de modelo em [Melhores harnesses de agente de IA](/articles/best-ai-agent-harnesses/).
- Escreva as regras de repositório que seus agentes leem em [Escreva AGENTS.md e CLAUDE.md para agentes de codificação](/articles/effective-ai-agents-md-context/).
- Comece pelo básico no [Curso prático de fluxo de trabalho de IA](/effective-ai-course-start/).

Continue com [Lição 2: Escolha um backend](/hermes-local-ai-broker-course/02-choose-a-backend/).
