---
title: "Curso prático de fluxos com IA: código, testes e transferência de trabalho"
date: 2026-10-10
lastmod: 2027-01-02
toc: true
draft: false
description: "Use o ChatGPT e agentes de programação para delimitar uma tarefa, testar uma alteração em um laboratório local e verificar a transferência para outra sessão pelo código-fonte e pela saída."
educationallevel: "Iniciante"
genre: ["Inteligência Artificial", "Engenharia de Software", "Produtividade"]
tags: ["curso de fluxo de trabalho com IA", "como usar IA de forma eficaz", "curso ChatGPT", "curso Claude", "Codex CLI", "Claude Code", "OpenCode", "servidor MCP", "agentes de IA", "gerenciamento de janela de contexto"]
course_landing: true
course_keywords: ["fluxo de trabalho com IA", "ChatGPT", "Claude Code", "servidor MCP", "gerenciamento de janela de contexto"]
cover: "/img/cover/effective-ai-course-start.webp"
coverAlt: "Um caminho prático de curso de IA conectando um projeto de chat, um repositório de código, uma ferramenta, uma revisão e um resultado final"
coverCaption: ""
---

**Aprenda um fluxo de trabalho confiável para o trabalho assistido por IA.** Comece com uma tarefa de chat inofensiva. Depois use o mesmo projeto fictício de oficina para configurar contexto, editar um pequeno programa, verificar informações externas, delegar uma revisão e verificar um resultado final.

## Para quem serve este curso

**Comece aqui se você usa ChatGPT ou Claude e quer trabalhar com mais confiabilidade.** As lições 1 e 2 não exigem código nem terminal. Um agente de codificação é um assistente de IA com acesso a arquivos de projeto e ferramentas. A lição 0 prepara o laboratório local antes das lições de repositório. A [lição de configuração](/articles/effective-ai-course-setup/) fornece comandos e um caminho de reinício.

**Reserve de sete a dez horas** para todas as lições e a prática, mais 90 a 120 minutos para o projeto final. Use dados sintéticos. Uma conta de chat e um agente de codificação disponível sustentam a rota prática. Você não precisa de contas em todos os produtos citados no curso.

**A rota de estudo** usa uma conta de chat, Python e Git locais, fontes no navegador e chats separados no lugar de subagentes nativos. Ela marca as etapas de MCP e de agente de codificação como não executadas quando o acesso não está disponível. Essa rota ensina o método e as verificações locais sem alegar uso prático de ferramentas ausente do registro.

| Rota | Onde começar | Registro de conclusão |
|---|---|---|
| **Introdução no navegador** | Lições 1 e 2 | Apenas artefatos de chat, sem conclusão do curso completo |
| **Curso de estudo** | Lição 0, depois as lições 1 a 10 e 12 | Verificações manuais de laboratório, fonte no navegador, trabalhador simulado, ferramentas indisponíveis marcadas como não executadas |
| **Curso conectado** | Lição 0, depois as lições 1 a 10 e 12 | Edição observada do agente de codificação, leitura MCP, sessão de trabalhador e verificações locais |

**A lição 11 é opcional nas duas rotas completas.** Conclua a lição 0 antes da lição 3 mesmo que você tenha começado no navegador. Um registro de estudo e um registro conectado descrevem evidências diferentes, não notas de aprovação diferentes.

## O que você vai construir

**O projeto de prática compartilhado** é uma oficina fictícia. Um projeto de chat guarda o cronograma aprovado. Um laboratório Python para download informa a contagem de tarefas da oficina. A lição 5 adiciona um filtro de status. O projeto final parte de um laboratório novo e adiciona um relatório JSON para outro programa ler. Python 3.10 ou posterior sustenta a solução de referência da lição 5. O [arquivo inicial do laboratório](/downloads/effective-ai-course-lab.zip) contém arquivos de origem, testes, dois requisitos separados e instruções de reinício.

| Etapa | Artefato do leitor |
|---|---|
| **Chat** | Cronograma sintético, instruções de projeto, lembrete corrigido |
| **Repositório** | `AGENTS.md` curto, ponteiro opcional `CLAUDE.md`, pacote de tarefa |
| **Ferramentas** | Registro de leitura MCP ou verificação rotulada de fonte no navegador |
| **Agentes** | Relatório curto do trabalhador e decisão de integração |
| **Entrega** | Diff do relatório JSON, testes, registro de uso, transferência em sessão nova |

## Lições do curso

| # | Lição | Você termina com |
|---|---|---|
| **0** | [Configurar o Laboratório do Curso](/articles/effective-ai-course-setup/) | Pasta de prática segura e linha de base aprovada |
| **1** | [Usar IA com um Fluxo de Trabalho Confiável](/articles/effective-ai-workflow-foundations/) | E-mail corrigido e registro de revisão |
| **2** | [Projetos do ChatGPT e do Claude: teste o contexto e o acesso](/articles/effective-ai-chat-projects/) | Fontes do projeto, teste em uma nova conversa e verificação do acesso |
| **3** | [Escrever Contexto de Repositório com AGENTS.md](/articles/effective-ai-agents-md-context/) | Mapa do projeto e limite de fontes |
| **4** | [Escrever Pacotes de Tarefa](/articles/effective-ai-task-packets/) | Solicitação delimitada de tarefa de código |
| **5** | [Executar Sua Primeira Tarefa com Agente de Codificação](/articles/effective-ai-coding-agent-first-task/) | Edição delimitada, diff e resultado de teste |
| **6** | [Controlar Janelas de Contexto](/articles/effective-ai-context-window-management/) | Transferência compacta testada em sessão nova |
| **7** | [Conectar e Testar o MCP](/articles/effective-ai-mcp-server-setup/) | Registro de leitura e de remoção de ferramenta |
| **8** | [Verificar a Saída da IA](/articles/effective-ai-output-verification/) | Registro de fonte, diff, teste, privacidade e custo |
| **9** | [Delegar para Agentes](/articles/effective-ai-agent-delegation/) | Um relatório independente de trabalhador e uma nota de integração |
| **10** | [Executar Ciclos de Objetivo Delimitados](/articles/effective-ai-bounded-agent-loops/) | Contrato de nova tentativa e transferência em caso de falha · [Verifique qual comando terminou com sucesso](/articles/effective-ai-bounded-agent-loops/#check-the-program-exit-status) |
| **11** | [Avaliar Agentes Especializados](/articles/effective-ai-specialized-agent-evaluation/) | Planilha opcional de acesso e decisão de piloto |
| **12** | [Concluir o Projeto Final](/articles/effective-ai-capstone/) | Relatório JSON verificado e transferência em sessão nova · [Teste um estado ausente nos dados iniciais](/articles/effective-ai-capstone/#verify-unfamiliar-status-counts) · [Verifique os tipos das contagens JSON](/articles/effective-ai-capstone/#verify-json-count-types) |

**Siga a ordem na sua primeira passagem.** A lição opcional sobre agentes especializados ajuda você a avaliar ferramentas persistentes como OpenClaw e Hermes Agent. Ela não é necessária para executar o projeto final.

## Ferramentas abordadas

**ChatGPT e Claude** aparecem nas lições de projeto e de fontes. **Codex no aplicativo de desktop do ChatGPT, Codex CLI, Claude Code CLI e OpenCode** aparecem na primeira tarefa de código. As lições seguintes abordam `AGENTS.md`, `CLAUDE.md`, servidores MCP, agentes trabalhadores, janelas de contexto, ciclos de objetivo e plataformas de agentes especializados.

| Superfície | Executa a tarefa de prática | Melhor encaixe neste curso |
|---|---|---|
| **Projeto de chat no ChatGPT ou Claude** | Chat com fontes de projeto carregadas | Rascunho da oficina e verificações de fontes |
| **Codex desktop ou CLI** | Tarefa de agente em um espaço local ou hospedado selecionado | Edição de repositório, diff e testes |
| **Claude Code CLI** | Sessão de agente aberta a partir da pasta do laboratório | Edição de repositório e revisão por trabalhador |
| **OpenCode TUI** | Sessão de agente com um provedor escolhido e projeto local | Edição de repositório com escolha de provedor |
| **OpenClaw ou Hermes Agent** | Runtime de agente persistente separado, conforme o host configurado | Gatilho opcional, memória e avaliação de acesso |

**Escolha uma superfície de codificação para o laboratório.** Verifique o espaço de trabalho ativo, o provedor, as configurações de permissão e a execução local ou remota antes de compartilhar arquivos. A [primeira tarefa de código](/articles/effective-ai-coding-agent-first-task/) traz o caminho de inicialização. A [lição sobre agentes especializados](/articles/effective-ai-specialized-agent-evaluation/) trata de runtimes persistentes.

**A seleção detalhada de produtos já tem guias próprios.** Use a [comparação de agentes de codificação via CLI](/articles/cli-coding-agents-comparison/) e a [comparação de agentes de codificação com GUI](/articles/gui-coding-agents-comparison/) do site se precisar de uma escolha de produto mais longa. Este curso mantém o caminho principal focado em um único projeto pequeno.

## Padrão de conclusão

**Conclua o artefato de cada lição e verifique-o.** O projeto final pede sete pontos de verificação: resumo do projeto, mapa do repositório, fonte externa, revisão por trabalhador, edição delimitada, testes independentes e transferência em sessão nova. Registre os resultados observados separadamente dos exemplos esperados. Marque uma etapa como não executada quando usar uma rota alternativa.

**Um resultado conectado completo** inclui um diff de código limitado aos arquivos permitidos, testes aprovados, uma contagem padrão de 4, JSON válido com duas tarefas abertas e duas concluídas, um erro para formato inválido e uma sessão nova que nomeia a fonte e o resultado. Uma ferramenta configurada ou uma mensagem de agente sozinha não aprova um ponto de verificação.

Na passagem de trabalho para uma nova sessão, peça que ela identifique o arquivo do laboratório e o requisito antes de abrir a alteração. Compare a resposta com o requisito registrado e confira os três resultados do projeto final com a saída salva dos comandos. Se algum recurso estava indisponível, mostre as evidências alternativas e indique qual ponto da trilha conectada ainda precisa de verificação.

**Confira a transferência de trabalho após uma alteração.** O registro indica que a verificação de JSON passou, mas o log de comandos é anterior à edição final. Mantenha a verificação em aberto. Execute a mesma verificação na revisão final, registre o comando e o código de saída e atualize o registro. Assim, a próxima sessão saberá qual revisão passou.

## Continue depois deste curso

**Este curso ensina a operação iniciante em um único repositório pequeno.** O [Curso de Implementação de Colaboração com IA](/ai-collaboration-course-start/) aborda autoridade de equipe e publicação no GitHub, Confluence e Jira. O laboratório de retenção, as permissões e o trabalho de recuperação começam depois que você conhece o fluxo de trabalho daqui. O [framework de colaboração com IA](/articles/one-source-many-tools-ai-collaboration-framework/) explica a propriedade de fontes de forma mais ampla.

**Comece com a [Configuração do Curso](/articles/effective-ai-course-setup/)**. Volte para [Cursos e Guias (em inglês)](https://simeononsecurity.com/courses-and-playbooks/) para outros caminhos de estudo.

{{< centerbutton href="/articles/effective-ai-course-setup/" >}}
  Iniciar a Configuração do Curso
{{< /centerbutton >}}
