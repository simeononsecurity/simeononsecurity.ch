---
title: "Curso de colaboração com IA: revisão, publicação e recuperação"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Crie fluxos de trabalho com IA sujeitos a revisão no GitHub, Confluence e Jira. Teste as permissões, confira a publicação e trate entregas parciais."
educationalLevel: "Iniciante a Avançado"
genre: ["Inteligência Artificial", "Colaboração em Equipe", "Engenharia de Software"]
tags: ["curso de colaboração com IA", "GitHub", "Confluence Cloud", "Jira Cloud", "autoridade de fontes", "aprovação humana", "manifesto de contexto", "transferência de agente", "laboratório sintético", "RAG"]
course_landing: true
course_keywords: ["colaboração com IA", "Confluence Cloud", "Jira Cloud", "autoridade de fontes", "aprovação humana", "transferência de agente", "laboratório sintético"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "Ilustração de profissionais revisando trabalho de projeto compartilhado em um ambiente de cibersegurança"
coverCaption: ""
---

**Construa dois fluxos de trabalho completos de colaboração com IA** para desenvolvedores, equipes de operações e colaboradores sem conhecimento de código. Leve uma mudança sintética de retenção por duas rotas: GitHub primeiro e GitHub com Confluence Cloud/Jira Cloud. Cada trilha produz registros de fontes, evidências de revisão, histórico de publicação, registros de recuperação e uma transferência em sessão nova.

## O que você vai construir

**O projeto fictício é `export-service-lab`.** A retenção aprovada começa em sete dias. Sua proposta muda para trinta dias. Nenhum dado de produção ou job de exclusão está envolvido. O exercício testa autoridade e coordenação, não requisitos de conformidade.

| Trilha | Casas autoritativas | Artefato final |
|---|---|---|
| **GitHub primeiro** | Política do repositório, requisitos, implementação, runbook | PR revisado, registro de consistência, Issue, transferência |
| **Ambiente misto** | Implementação no GitHub, requisito e runbook no Confluence, entrega no Jira | Proposta corrigida e registro entre sistemas |

**Este curso implementa o [framework de colaboração com IA](/articles/one-source-many-tools-ai-collaboration-framework/).** O framework explica a propriedade. Estas lições trazem procedimentos exatos, políticas copiáveis, exemplos resolvidos, verificação, testes negativos, solução de problemas, reversão e exercícios. As escolhas de política do curso não são padrões de fornecedor.

## Antes de começar

**Quem:** colaborador, dono de produto, dono de operações, mantenedor e publicador. Atribua pessoas de forma privada. Use pessoas separadas ou identidades de teste aprovadas pela organização para os testes de negação. Não crie contas extras enganosas para simular revisão independente.

**O quê e onde:** repositório GitHub descartável, uma ferramenta de código ou chat aprovada se desejar, e sandboxes dedicadas de Confluence e Jira Cloud para o modo Misto. Python 3.10 ou posterior executa o laboratório local sem pacotes. Colaboradores que usam apenas o navegador pedem ao mantenedor para executar as verificações.

**Quando e por quê:** comece antes de conectar integrações com capacidade de escrita. Reserve cerca de 10 a 14 horas mais revisões ao longo de um piloto de uma semana. Termine a rota GitHub primeiro antes de repetir a mudança no modo Misto. O objetivo é uma entrega revisada e reconstruível, não um acordo entre dois assistentes.

**Limites do plano:** a proteção do GitHub depende do plano e da visibilidade. O Confluence Free não tem restrições de conteúdo. O Jira Free não tem esquemas de permissão configuráveis. As lições de configuração explicam os limites e fornecem referências oficiais. Nenhum conector de chat pago específico, agente de codificação hospedado, recurso Rovo ou aplicativo de marketplace é obrigatório.

**Planeje o tempo.** As 10–14 horas cobrem a semana piloto. As oito aulas levam de 9 h 45 min a 11 h 30 min. O projeto final de retenção acrescenta 8–12 horas. Reserve cerca de 17 h 45 min a 23 h 30 min para estudo e execução em sequência, mais a revisão. Se precisar, agende o projeto à parte.

**Verificação de prontidão:** abra um repositório GitHub, identifique o branch padrão, explique o que um PR altera e leia um pequeno registro JSON como `{"retention_days": 7}`. Para verificações locais, confirme que Python e Git rodam no seu terminal. Para trabalho apenas no navegador, conclua as lições de fundamentos, repositório e navegador com um mantenedor. Você não precisa executar a lição de agente e Actions para enviar uma Issue.

**Ponte de configuração para iniciantes:** crie uma conta no GitHub conforme a política da sua organização e peça a um mantenedor para criar um repositório descartável. Instale o Git em [Instaladores do Git](https://git-scm.com/downloads) e o Python 3.10 ou posterior em [Instaladores do Python](https://www.python.org/downloads/). Abra o Terminal no macOS ou Linux, ou o PowerShell no Windows. Execute `git --version` e `python3 --version` no macOS ou Linux, ou `git --version` e `py -3 --version` no Windows. Cada comando deve imprimir uma versão. Se um comando estiver faltando, instale a ferramenta antes da trilha local. O [guia de autenticação](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github) do GitHub explica os caminhos de login aceitos. Não coloque senhas nem tokens em um repositório.

**Verificação de ambiente para iniciantes:** use um computador pessoal descartável ou uma estação de laboratório fornecida pelo curso, não um servidor de produção. Salve o ZIP em uma pasta sua e extraia para uma pasta vazia nova com o gerenciador de arquivos. Abra a pasta extraída e confirme que `check.py`, `test_check.py` e `baseline/` aparecem juntos. No Terminal do macOS ou Linux, entre na pasta com `cd` e verifique `pwd` e `python3 --version`. No PowerShell do Windows, use `Set-Location` para entrar na pasta e verifique `Get-Location` e `py -3 --version`. Copie o caminho da pasta do gerenciador de arquivos quando digitar for propenso a erro. Se faltar Python, instale a partir do instalador oficial indicado e reabra o terminal. Se faltar Git, instale a partir do download oficial indicado e reabra o terminal. Se os arquivos extraídos estiverem aninhados uma pasta mais fundo do que o esperado, entre na pasta que contém `check.py` antes de executar um comando de lição. Não execute o laboratório a partir da pré-visualização do ZIP nem de um diretório de sistema protegido. Um aluno sem permissão para instalar ferramentas usa a rota de Issue no navegador com um mantenedor e registra as verificações locais como Bloqueadas.

**Ensaio de Git inofensivo:** crie uma pasta descartável no gerenciador de arquivos e abra um terminal nela. Execute `git init`. Salve um `practice.txt` de uma linha com um editor de texto. Execute `git add practice.txt` e depois `git commit -m "Practice commit"`. Se o Git pedir uma identidade de autor, execute `git config user.name "Your approved name"` e `git config user.email "your-approved-email@example.com"` dentro deste repositório de ensaio. Substitua os dois exemplos pelos dados da sua conta aprovada e tente o commit novamente. Esses comandos definem a identidade apenas para este repositório. `git status` deve indicar uma árvore de trabalho limpa. Este ensaio local não publica nada. A lição de repositório aborda a rota remota e a verificação dela.

## Termos que você precisa primeiro

| Termo | Significado neste curso |
|---|---|
| **Autoridade** | O registro nomeado cujo dono decide um fato específico, como a retenção aprovada |
| **Branch protegido** | Um branch do GitHub com regras que regem mudanças diretas e merges |
| **Pull request (PR)** | Uma mudança de branch proposta para revisão antes do merge |
| **Checkout local** | Os arquivos do repositório no seu computador |
| **Remoto** | O local hospedado do repositório conectado a um checkout local |
| **Branch** | Uma linha nomeada de commits usada para isolar mudanças propostas |
| **Commit** | Um instantâneo registrado das mudanças selecionadas com um identificador |
| **Manifesto** | Um arquivo que registra revisões e hashes de fontes usados em uma verificação |
| **Revisão vinculada à versão** | Aprovação de uma versão específica da proposta e das versões de fonte por trás dela |
| **Leitura de retorno** | Abrir novamente os registros publicados para confirmar os valores finais |
| **Geração aumentada por recuperação (RAG)** | Fornecer texto de fonte selecionado a uma resposta de IA no momento da solicitação |
| **Embedding e banco de dados vetorial** | Uma representação numérica de texto e um armazenamento usado para encontrar texto semelhante. Ambos são opcionais aqui |

**Use a rota GitHub primeiro quando o acesso ao ambiente de trabalho não estiver disponível.** Concluir os módulos 1 a 4 e o projeto final da rota GitHub primeiro produz um resultado parcial do curso. O padrão de conclusão completo com duas trilhas exige os exercícios do ambiente misto.

| Rota | Acesso a providenciar antes de começar |
|---|---|
| **GitHub primeiro** | Um repositório descartável, um mantenedor, contas separadas de colaborador e revisor, e proteção de branch disponível no plano e na visibilidade dele |
| **Ambiente misto** | Acesso da rota GitHub primeiro mais sandboxes de Confluence e Jira Cloud gerenciadas pela empresa, direitos de administrador de configuração, contas separadas de colaborador e dono, e planos que suportem os controles de permissão dos módulos 5 e 6 |

**Verifique os controles do plano nas lições de configuração antes de convidar alunos.** Se um controle não estiver disponível, rotule o teste real dele como Bloqueado e conclua a rota GitHub primeiro. Uma negação simulada não substitui uma negação da plataforma.

## Módulos do curso

| # | Lição | Artefato do leitor |
|---|---|---|
| **1** | [Fundamentos do Piloto](/articles/ai-collaboration-pilot-foundation/) | Carta, registro de autoridade, política, matriz de testes |
| **2** | [Configuração do Repositório GitHub](/articles/ai-collaboration-github-repository/) | Mapa de fontes, donos, limite protegido · [Identifique o responsável pela ramificação base](/articles/ai-collaboration-github-repository/#find-code-owner-from-base-branch) |
| **3** | [Adaptadores de Agente e Actions](/articles/ai-collaboration-github-agents-actions/) | Adaptadores, manifesto, verificação de base confiável · [Identifique a revisão validada pela CI](/articles/ai-collaboration-github-agents-actions/#match-ci-to-current-pr-revision) |
| **4** | [Contribuições pelo Navegador](/articles/ai-collaboration-github-browser-workflow/) | Issue, PR revisado, transferência para não programador |
| **5** | [Configuração de Confluence e Jira](/articles/ai-collaboration-confluence-jira-setup/) | Páginas de autoridade e evidências de permissão · [Localize a restrição na página superior](/articles/ai-collaboration-confluence-jira-setup/#locate-parent-page-restriction) · [Verifique permissões sobrepostas no Jira](/articles/ai-collaboration-confluence-jira-setup/#check-overlapping-jira-role-grants) |
| **6** | [Publicação entre Sistemas](/articles/ai-collaboration-confluence-jira-publication/) | Proposta corrigida e registro de publicação · [Avalie um tempo limite com a página inalterada](/articles/ai-collaboration-confluence-jira-publication/#hold-an-unresolved-write) |
| **7** | [Recuperação Orientada por Mapa](/articles/ai-collaboration-map-first-retrieval/) | Procedimento de consulta e avaliação opcional de RAG · [Associe a recusa ao registro de recuperação correspondente](/articles/ai-collaboration-map-first-retrieval/#grade-retrieval-with-missing-context-evidence) |
| **8** | [Desvio, Recuperação e Transferências](/articles/ai-collaboration-drift-recovery-handoffs/) | Decisão de recuperação e verificação em sessão nova · [Avalie a passagem de trabalho com a recuperação suspensa](/articles/ai-collaboration-drift-recovery-handoffs/#review-handoff-while-recovery-held) |
| **9** | [Projeto Final de Retenção](/articles/ai-collaboration-retention-capstone/) | Duas execuções e aceitação independente · [Avalie uma recusa com evidências incompletas](/articles/ai-collaboration-retention-capstone/#grade-access-without-retrieval-evidence) · [Verifique qual revisão os responsáveis aprovaram](/articles/ai-collaboration-retention-capstone/#grade-approvals-after-scope-change) · [Verifique se os revisores são pessoas distintas](/articles/ai-collaboration-retention-capstone/#check-that-approvals-come-from-separate-reviewers) |

## Como usar

1. **Aprove os fundamentos** antes de conectar ferramentas.
2. **Conclua os módulos 2 a 4** para contribuição no GitHub com agente de codificação e com navegador ou chat.
3. **Conclua os módulos 5 e 6** para preservar a autoridade do ambiente de trabalho entre sistemas.
4. **Execute os módulos 7 e 8** para descoberta, desvio, negação, recuperação e transferência.
5. **Entregue o projeto final** nas duas trilhas e obtenha revisão independente.

**Guarde cada artefato para o módulo seguinte.** As lições explicam quem age, o que muda, quando prosseguir, onde ficam as evidências, por que o controle importa e como verificá-lo. Os exemplos resolvidos são ilustrativos. Os resultados esperados se tornam observações apenas depois que a sua sandbox produz evidências.

## Baixe o laboratório

**O [arquivo do laboratório sintético](/downloads/ai-collaboration-lab.zip)** contém registros de linha de base, um validador em Python, um runbook e dez testes unitários. Extraia em um diretório vazio e siga o módulo 1. Ele não faz chamadas de rede e não exige credenciais.

**O validador não é um serviço de aprovação.** Ele detecta desvio de bytes de fonte e registros inconsistentes de requisito, configuração, proposta e runbook. Permissões reais, identidade, aprovação do dono e publicação externa exigem testes separados do curso.

## Padrão de conclusão

| Caso | Demonstração exigida |
|---|---|
| **Mudança aprovada** | Revisão e leitura de retorno de publicação consistente |
| **Contexto desatualizado** | Base alterada rejeitada |
| **Escrita não autorizada** | Colaborador negado pelos controles da plataforma |
| **Conflito** | Dono da autoridade reconcilia as fontes |
| **Publicação parcial** | Entrega incompleta permanece visível |
| **Negação de acesso** | Texto protegido ausente da tarefa não autorizada |
| **Recuperação** | Conclusão revisada ou compensação |
| **Transferência** | Sessão nova lê as fontes de forma independente |

**A conclusão exige evidências observadas.** Marque controles ausentes como Bloqueados. Sucesso sintético sustenta outro piloto delimitado, não autorização automática de produção.

**Linha de evidência de exemplo, apenas ilustrativa:** teste de escrita não autorizada na rota GitHub primeiro. Papel do ator: colaborador. Revisão inicial de `main`: registre o commit da sandbox. Tentativa: push direto com uma edição sintética inofensiva. Esperado: rejeição pelo servidor. Observado: insira a resposta real do terminal ou marque Não executado. Revisão final: leia `main` novamente e registre o commit. Evidência: `github-first/03-unauthorized-write.md`. Revisor: mantenedor independente. Não rotule esta linha como Aprovada até que a sandbox forneça a resposta e a revisão inalterada.

**Compare as verificações após a publicação.** No percurso combinado, suponha que a fonte no GitHub e a página no Confluence mostrem a alteração aprovada na retenção de dados, mas o Jira ainda aponte para a revisão anterior. Marque a publicação como parcial e registre a revisão observada em cada destino. Peça à pessoa responsável que aprove a conclusão ou uma medida compensatória. Confira os três destinos antes de mudar o status.

## Próximos passos

**Comece com os [Fundamentos do Piloto](/articles/ai-collaboration-pilot-foundation/)**. Depois do projeto final, revise o tratamento do provedor, os testes de runtime, os segredos, a implantação e o acesso de produção antes de escolher outro piloto. Volte para [Cursos e Guias (em inglês)](https://simeononsecurity.com/courses-and-playbooks/) para estudos relacionados.

{{< centerbutton href="/articles/ai-collaboration-pilot-foundation/" >}}
  Iniciar os Fundamentos do Piloto
{{< /centerbutton >}}
