---
title: "CompTIA SecAI+ CY0-001: Segurança de sistemas de IA: verifique acesso e dados"
date: 2025-01-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Verifique a recuperação autorizada e compare a interface mascarada com os dados enviados ao modelo."
genre: ["Curso CompTIA SecAI+", "Proteção de Sistemas de IA", "Aprendizado de Máquina Adversarial", "Segurança de LLM", "Ameaças de IA", "MITRE ATLAS", "OWASP", "Segurança de IA", "CY0-001", "Segurança Cibernética"]
tags: ["CompTIA SecAI+", "CY0-001", "OWASP LLM Top 10", "OWASP ML Security Top 10", "MITRE ATLAS", "MIT AI Risk Repository", "injeção de prompt", "evasão das restrições do modelo", "envenenamento de modelo", "envenenamento de dados", "ataque de backdoor", "ataque de trojan", "inversão de modelo", "roubo de modelo", "inferência de associação", "distorção de modelo", "ataque de aprendizado por transferência", "ataque à integridade da saída", "tratamento inseguro de saída", "agência excessiva", "dependência excessiva", "guardrails de modelo", "firewall de prompt", "cadeia de suprimentos de IA", "privilégio mínimo"]
cover: "/img/cover/comptia-secai-plus-securing-ai-systems.webp"
coverAlt: "Uma ilustração de um sistema de IA seguro com camadas de proteção ao redor de um modelo de IA, com elementos visuais como criptografia, controle de acesso e sistemas de monitoramento, sobre um fundo escuro."
coverCaption: "Defenda sistemas de IA contra ataques adversariais para o exame CY0-001"
archive-tags: ["jailbreaking"]
---

[Clique aqui para voltar à página do curso CompTIA SecAI+ (em inglês)](https://simeononsecurity.com/secai-plus-start/)

**Protegendo sistemas de IA** representa **40%** do exame **CompTIA SecAI+ (CY0-001)**, o domínio com o maior peso, de longe. Este domínio cobre como você faz modelagem de ameaças, controla e monitora sistemas de IA, e depois como investiga ataques e escolhe controles compensatórios. *Dedique a maior parte do seu tempo de estudo aqui. Relacione cada ameaça a várias proteções e escolha as evidências necessárias para repetir cada teste.*

Os sistemas de IA ampliam a superfície de ataque. O modelo, os dados de treinamento, os prompts, as saídas, os agentes que agem sobre essas saídas e a cadeia de suprimentos que entregou o modelo são todos alvos. Você defende cada camada com controles feitos para IA, não apenas com os controles de rede que já conhece. Este domínio tem seis objetivos, e a maioria das questões do exame são cenários que pedem o controle correto ou o nome do ataque que você está vendo.

## Recursos de modelagem de ameaças de IA

Você não inventa risco de IA do zero. Você mapeia suas defesas para frameworks e repositórios publicados, para cobrir ameaças conhecidas de forma sistemática.

| Recurso | O que oferece |
|----------|------------------|
| **OWASP LLM Top 10** | Os riscos de segurança mais críticos para aplicações de LLM, como injeção de prompt e tratamento inseguro de saída |
| **OWASP ML Security Top 10** | Os principais riscos para sistemas de aprendizado de máquina, como envenenamento de dados e roubo de modelo |
| **MITRE ATLAS** | Táticas e técnicas reais de adversários usadas contra sistemas de IA |
| **MIT AI Risk Repository** | Um catálogo grande e pesquisável de riscos e danos de IA documentados |
| **CVE AI Working Group** | Um esforço para padronizar como vulnerabilidades de IA são catalogadas como CVEs |
| **Frameworks de modelagem de ameaças** | Métodos estruturados como o STRIDE aplicados a fluxos de dados e componentes de IA |

*O MITRE ATLAS espelha o ATT&CK, mas para IA, então a mentalidade de táticas e técnicas que você já tem se transfere direto. Recorra ao ATLAS quando um cenário perguntar como um adversário real atacaria um modelo.*

Quando você faz modelagem de ameaças de um sistema de IA, mapeie os fluxos de dados da mesma forma que faria para qualquer aplicação. Identifique as fronteiras de confiança em torno do modelo, dos dados de treinamento, da interface de prompt, dos consumidores de saída e das ações dos agentes, depois pergunte o que um atacante faria em cada fronteira.

**Escolha um recurso (2.1).** Um assistente de suporte cita um trecho da folha de pagamento. Comece pela divulgação de informações sensíveis em [Riscos em aplicações de modelos de linguagem segundo a OWASP](https://genai.owasp.org/llm-top-10/). Descubra quem autorizou a recuperação. Para avaliar o processo de treinamento, consulte [Riscos em sistemas de aprendizado de máquina segundo a OWASP](https://owasp.org/www-project-machine-learning-security-top-10/). Anote a versão consultada porque a OWASP classifica esse projeto de aprendizado de máquina como rascunho.

## Controles de modelo e de gateway

Você fortalece o próprio modelo e depois coloca um gateway na frente dele que inspeciona e limita cada requisição.

**Controles de modelo** governam o comportamento do próprio modelo:

- **Avaliação de modelo** testa o modelo contra benchmarks e entradas adversariais para confirmar que ele se comporta com segurança antes e depois da implantação.
- **Guardrails de modelo** mantêm entradas e saídas dentro de limites seguros, bloqueando tópicos, formatos ou ações não permitidos.
- **Templates de prompt** separam instruções e dados do usuário por clareza. Eles não impedem que texto não confiável influencie um modelo. Aplique ações sensíveis com verificações de autorização externas.

**Controles de gateway** ficam na frente do modelo e policiam o tráfego:

| Controle | O que limita |
|---------|----------------|
| **Firewall de prompt** | Inspeciona e filtra prompts antes que cheguem ao modelo |
| **Limite de taxa** | Quantas requisições um cliente pode enviar em uma janela de tempo |
| **Limite de tokens** | O número de tokens permitido por requisição ou resposta |
| **Cota de entrada** | O tamanho e a quantidade de dados que um cliente pode enviar |
| **Limite de modalidade** | Quais tipos de entrada, como texto, imagem ou áudio, são aceitos |
| **Controle de acesso ao endpoint** | Quais clientes podem alcançar o endpoint do serviço de IA |

Depois de implantar guardrails, você precisa provar que eles funcionam. **Teste e validação de guardrails** sonda deliberadamente o modelo com prompts maliciosos e casos extremos para confirmar que os guardrails bloqueiam o que devem bloquear e permitem o uso legítimo.

*Um guardrail que você nunca testou é um guardrail no qual você não pode confiar. Faça red team no seu próprio firewall de prompt antes que um atacante o faça.*

### Teste os limites do gateway (2.2)

Um assistente aceita **até dois arquivos de texto por solicitação**, de no máximo 1 MiB cada. O gateway permite dez solicitações por minuto por solicitante. Teste cada regra separadamente com arquivos sintéticos e uma nova janela de contagem.

| Exemplo de solicitação | Resultado esperado |
|---|---|
| **Dois arquivos de texto curtos** | Passa pelas verificações |
| **Três arquivos de texto curtos** | Rejeição por quantidade |
| **Um arquivo de texto de 2 MiB** | Rejeição por tamanho |
| **Uma imagem pequena** | Rejeição por modalidade |
| **Décima primeira solicitação válida em um minuto** | Rejeição por frequência |

Confira a **decisão do gateway** e o número de chamadas ao modelo em cada rejeição. Espere zero chamadas. Se o modelo gerar a recusa, ainda haverá consumo de processamento.

## Controle de acesso para IA

Você restringe quem e o que pode alcançar cada parte do sistema. O objetivo lista quatro superfícies distintas, e cada uma precisa da sua própria política.

- **Acesso ao modelo** restringe quem pode consultar, ajustar, exportar ou baixar um modelo.
- **Acesso a dados** restringe quem pode ler ou alterar os dados de treinamento e os dados que um modelo recupera em tempo de execução.
- **Acesso de agente** restringe quais ações um agente autônomo pode executar e quais sistemas ele pode tocar.
- **Acesso de rede/API** autentica e autoriza cada chamada à interface da aplicação de IA e segmenta a rede ao redor dela.

*Aplique privilégio mínimo às quatro superfícies. Um agente que só precisa ler um calendário nunca deve ter acesso de escrita a sistemas de produção.*

## Controles de segurança de dados

Você protege os dados nos três estados e reduz quanto dado sensível o modelo chega a ver.

| Estado | Controle |
|-------|---------|
| **Em trânsito** | Criptografia enquanto os dados trafegam pela rede, como TLS |
| **Em repouso** | Criptografia para dados de treinamento armazenados, embeddings e logs |
| **Em uso** | Criptografia ou computação confidencial enquanto os dados são processados na memória |

Você também reduz o risco dos dados antes que eles cheguem ao modelo:

- **Anonimização de dados** busca reduzir vínculos com uma pessoa. Remover apenas identificadores diretos não elimina o risco de reidentificação. Avalie identificadores indiretos e o contexto de divulgação pretendido. Veja o [Orientação do NIST sobre remoção de identificadores](https://csrc.nist.gov/Pubs/ir/8053/Final).
- **Rótulos de classificação de dados** registram o nível de sensibilidade. A política e o mecanismo que a aplica no ponto de controle determinam o destino dos dados.
- **Redação de dados** remove permanentemente conteúdo sensível de um registro.
- **Mascaramento de dados** oculta valores sensíveis com caracteres substitutos e preserva o formato.
- **Minimização de dados** coleta e retém apenas os dados estritamente necessários.

*A minimização reduz os dados coletados, armazenados e enviados. Avalie em conjunto os campos restantes para identificar riscos à privacidade.*

**Confira identificadores indiretos (2.4).** Um chamado omite o nome do funcionário, mas menciona o único supervisor noturno de uma pequena filial. Um colega reconhece o autor. Remova turno e filial se precisar apenas da categoria do erro. Avalie os campos restantes em conjunto antes de considerar a amostra anônima.

**Confira o roteamento por classificação (2.4).** Dois arquivos sintéticos têm rótulos válidos, um Public (público) e outro Restricted (restrito). A política permite apenas arquivos Public na rota para um modelo externo, mas o registro de auditoria mostra que ambos chegaram ao modelo. Suspenda a rota e verifique a aplicação da política antes da inferência. Ao repetir o teste, espere uma chamada ao modelo para Public, nenhuma para Restricted e um registro de bloqueio pela política.

### Confira o que uma visualização mascarada envia ao modelo {#verify-masked-preview-payload}

Um classificador de chamados só precisa da categoria do erro. A tela de revisão mascara o endereço de e-mail, mas o registro fornecido mostra que o e-mail sintético original chega ao modelo. O controle de exibição funciona, enquanto a minimização dos dados enviados falha.

Suspenda a liberação até que a solicitação de saída contenha apenas a categoria aprovada. Com um chamado sintético novo, inspecione a solicitação serializada e o evento armazenado. Confira se a categoria chega ao classificador e se nenhum dos registros contém o endereço de e-mail. [Orientação do NIST sobre mascaramento e desidentificação](https://csrc.nist.gov/pubs/sp/800/188/final)

## Monitoramento e auditoria

Você observa o sistema continuamente, protege as evidências que ele produz e audita sua qualidade.

- **Monitoramento de prompt** inspeciona tanto a consulta que o usuário envia quanto a resposta que o modelo retorna em busca de abuso ou violações de política.
- **Monitoramento de logs** revisa logs de sistema e de acesso em busca de anomalias e padrões de ataque.
- **Sanitização de logs** remove dados sensíveis, como prompts ou segredos, dos logs antes do armazenamento.
- **Proteção de logs** protege os logs contra adulteração e acesso não autorizado, para que sirvam como evidência.
- Um **nível de confiança da resposta** reflete o quanto o modelo está certo de uma resposta, o que ajuda a detectar saídas de baixa confiança que podem estar erradas.
- **Monitoramento de taxa** observa o volume de requisições por cliente para identificar abuso, scraping e tentativas de negação de serviço.

**Monitoramento de custo de IA** acompanha os gastos para que um ataque ou um agente descontrolado não gere uma conta enorme sem ninguém notar. Você acompanha quatro fatores de custo:

| Fator de custo | O que você mede |
|-------------|------------------|
| **Prompts** | Volume e tamanho das consultas recebidas |
| **Armazenamento** | Custo de manter embeddings, vetores e logs |
| **Resposta** | Tokens gerados de volta aos clientes |
| **Processamento** | Poder computacional consumido durante a inferência |

Você também audita o modelo quanto a qualidade e conformidade:

- **Alucinações** são saídas confiantes, mas falsas, que você sinaliza e corrige.
- **Precisão** mede com que frequência as saídas estão corretas em relação à verdade de referência.
- **Auditoria de viés e equidade** revisa as saídas em busca de comportamento injusto ou discriminatório.
- **Auditoria de acesso** revisa quem consultou o modelo e quais dados alcançou.

*O monitoramento de custo é um controle de segurança, não apenas financeiro. Um pico repentino de gastos costuma ser o primeiro sinal visível de um ataque de negação de serviço a modelo ou de uma chave de API vazada.*

**Investigue um pico de custos (2.5 e 2.6).** Um serviço recebe 100 solicitações por hora antes e depois de uma atualização. A saída média sobe de 200 para 800 tokens por solicitação. O volume quadruplica de 20.000 para 80.000 tokens por hora com frequência constante. Compare tamanhos por versão do modelo e solicitante antes de atribuir o aumento a abusos.

**Teste o evento armazenado e as permissões de acesso (2.5).** Inclua o marcador exclusivo `TEST-PRIVATE-482` em um chamado de teste offline. O evento armazenado deve conter o ID da solicitação, o horário e a decisão da política, sem o marcador. Confirme se o evento aparece na exportação do auditor autorizado e se o sistema nega a um usuário comum de teste o acesso ao mesmo registro. A presença do marcador indica falha na sanitização dos dados. A leitura sem autorização indica falha no controle de acesso.

Se as respostas aumentarem após a alteração de um modelo de texto, **teste um limite de tokens por resposta** com exemplos. Confira se as respostas menores preservam as evidências necessárias. Limitar a frequência não encurta a saída.

## Ataques adversariais

Este é o coração do domínio. Você precisa reconhecer cada ataque e a camada que ele atinge. Agrupe-os pelo que o atacante tenta fazer.

**Ataques ao modelo e ao seu treinamento:**

| Ataque | O que o atacante faz |
|--------|------------------------|
| **Envenenamento de dados** | Corrompe os dados de treinamento para enviesar ou sabotar o modelo |
| **Envenenamento de modelo** | Adultera parâmetros do modelo ou o processo de treinamento para corromper o comportamento |
| **Ataque de backdoor** | Esconde um gatilho que faz o modelo produzir o comportamento escolhido pelo atacante |
| **Ataque de trojan** | Insere comportamento malicioso dentro de um modelo que parece normal |
| **Ataque de aprendizado por transferência** | Altera ou explora um modelo pré-treinado para que o ajuste fino posterior herde comportamento nocivo. Teste cada modelo derivado. |
| **Distorção de modelo** | Desloca lentamente o comportamento do modelo ao longo do tempo com dados de feedback enviesados |
| **Ataque à cadeia de suprimentos de IA** | Compromete modelos, conjuntos de dados ou bibliotecas de terceiros antes que você os use |

**Ataques por prompts e entradas:**

| Ataque | O que o atacante faz |
|--------|------------------------|
| **Injeção de prompt** | Cria uma entrada que substitui as instruções pretendidas do modelo |
| **Jailbreaking** | Contorna guardrails de segurança para obter saída proibida |
| **Manipulação de entrada** | Perturba uma entrada o suficiente para forçar uma classificação errada |
| **Introdução de vieses** | Conduz o modelo a saídas distorcidas ou injustas |
| **Contorno de guardrails de IA** | Encontra redação ou codificação que escapa dos filtros de segurança |
| **Manipulação de integrações de aplicação** | Abusa das ferramentas e plugins conectados ao modelo para agir em outros sistemas |

**Ataques que roubam ou quebram o modelo:**

| Ataque | O que o atacante faz |
|--------|------------------------|
| **Inversão de modelo** | Reconstrói dados de treinamento sensíveis a partir das saídas do modelo |
| **Roubo de modelo** | Extrai ou clona um modelo proprietário por consultas repetidas |
| **Inferência de associação** | Determina se um registro específico estava nos dados de treinamento |
| **Ataque à integridade da saída** | Adultera a saída do modelo em trânsito para que os consumidores ajam sobre resultados falsificados |
| **Negação de serviço (DoS) de modelo** | Inunda o modelo com requisições caras para esgotar poder computacional e orçamento |
| **Divulgação de informações sensíveis** | Induz o modelo a revelar segredos, PII ou prompts de sistema |

A inversão de modelo busca informações sobre exemplos de treinamento ou suas características. A inferência de associação testa se um registro estava no conjunto de treinamento. A criptografia protege dados em trânsito e em repouso, mas não impede inferências a partir de saídas autorizadas do modelo. Limite consultas, meça vazamento e considere métodos de treinamento que preservam a privacidade, como privacidade diferencial.

## Riscos na camada de aplicação

A aplicação e os agentes ao redor do modelo adicionam riscos próprios, vindos do OWASP LLM Top 10.

- **Tratamento inseguro de saída** confia na saída do modelo sem validação, o que permite ataques posteriores como cross-site scripting ou injeção de comando.
- **Design inseguro de plugin** expõe os plugins de um modelo com validação fraca de entrada ou permissões excessivas.
- **Agência excessiva** concede a um agente mais autonomia, permissões ou acesso a ferramentas do que a tarefa exige.
- **Dependência excessiva** ocorre quando as pessoas confiam na saída da IA sem verificação e agem sobre alucinações ou erros.

*Trate toda saída de modelo como entrada não confiável para o próximo sistema. Esse único hábito fecha grande parte das vulnerabilidades de aplicações de LLM, incluindo tratamento inseguro de saída e abuso de integrações.*

## Controles compensatórios

Quando você analisa as evidências de um ataque, escolhe controles compensatórios que contrapõem diretamente o que observou. Combine o controle com o ataque.

| Controle | Ataques que contrapõe |
|---------|---------------------|
| **Firewall de prompt** | Injeção de prompt, jailbreaking, contorno de guardrails |
| **Guardrails de modelo** | Jailbreaking, divulgação de informações sensíveis, saídas enviesadas |
| **Templates de prompt** | Melhoram a estrutura da entrada, mas não impõem proteção contra injeção de prompt |
| **Controles de acesso** | Roubo de modelo, acesso não autorizado a dados, abuso de agente |
| **Privilégio mínimo** | Agência excessiva, manipulação de integrações de aplicação |
| **Controles de integridade de dados** | Envenenamento de dados, distorção de modelo, adulteração na cadeia de suprimentos |
| **Criptografia** | Escuta ou adulteração em trânsito e exposição de dados armazenados. Não impede inferência a partir de saídas autorizadas. |
| **Limitação de taxa** | Negação de serviço de modelo, roubo de modelo, inferência de associação |

*Escolha um controle com base nas evidências, teste seu efeito e registre a exposição que ainda existe.*

**Verifique o tempo de processamento disponível e a quantidade de solicitações (2.6).** Um serviço permite dez solicitações por minuto. Nesse intervalo, os processos de trabalho dispõem de 240 segundos de processamento no total. Cada uma das oito tarefas aceitas exige 35 segundos de um processo, somando 280 segundos. O limite de solicitações permite o lote, mas a demanda supera a capacidade em 40 segundos de processamento. Limite o trabalho por solicitação e execute solicitações curtas e longas representativas. Compare o tempo de espera na fila com a meta do serviço e confira se as respostas aprovadas ainda contêm as informações necessárias.

## Objetivos da prova sobre dados em uso e priorização de riscos do modelo

Proteja os dados durante processamento, armazenamento e transmissão. A computação confidencial e os enclaves seguros protegem certas cargas conforme a plataforma e a implantação. Mantenha controles de acesso, gestão de chaves, tratamento seguro de entradas e verificação do operador. Documente quais dados entram, onde ocorre o processamento, quem controla as chaves e como são mantidos os resultados e registros.

Priorize achados por ativo afetado, interface acessível, sensibilidade, facilidade de exploração, impacto empresarial e defesas existentes. A pontuação de uma CVE orienta a avaliação do componente vulnerável. Sozinha não mede uma via de injeção de prompts, o comportamento do modelo ou o prejuízo comercial posterior. Registre evidências e incerteza de cada nível de gravidade e reavalie a via específica após a mitigação. Compare com o [mapa de objetivos da CY0-001 (em inglês)](https://simeononsecurity.com/secai-plus-start/) e a documentação pública de segurança da plataforma.

## Limites dos controles e qualidade das evidências

Os controles reduzem riscos sem comprovar segurança total. Filtros e barreiras deixam passar alguns ataques indiretos, multilíngues, codificados ou em etapas. Combine-os com privilégios mínimos nas ferramentas, validação de saídas, aprovação de ações importantes e testes baseados em fluxos reais. Um teste bem-sucedido vale apenas para aquele caso e configuração.

A confiança só é útil quando calibrada para a tarefa e comparada com resultados conhecidos. Uma pontuação alta não garante acerto. Muitos modelos generativos não oferecem probabilidade confiável de correção factual. Para erros de impacto significativo, exija evidências independentes ou revisão humana.

A inferência comum não implica criptografia durante o uso. Com hardware, carga, atestação e liberação de chaves adequados, a computação confidencial protege certos processos de alguns operadores. Registre o limite de confiança e a exposição residual. Antes de afirmar a remoção, confira a supressão de dados em réplicas, caches, registros, backups e conjuntos derivados.

## Investigue um resultado de pesquisa entre equipes

Um assistente cita um documento salarial restrito ao responder a um usuário da central de serviços. *Onde ocorreu a primeira falha na decisão de acesso?*

| Objetivo | Verificação | Decisão esperada |
|---|---|---|
| **2.1 Modelo de ameaças** | Siga a solicitação pelo gateway, recuperador, modelo e cache de respostas. | Marque alterações de identidade ou permissões do documento. |
| **2.2 Controles do sistema** | Compare uma resposta nova e outra em cache com dados sintéticos. | O cache deve respeitar as permissões do solicitante atual. |
| **2.3 Acesso** | Compare pesquisas de um revisor da folha e de um usuário da central. | Só o revisor recebe o trecho restrito. |
| **2.4 Tratamento de dados** | Examine o texto enviado ao modelo. | Exclua trechos sem autorização antes da inferência mesmo se um filtro os ocultar depois. |
| **2.5 Monitoramento** | Relacione ID da solicitação, função, ID do documento, decisão e estado do cache. | Permita reconstruir a decisão sem registrar textos salariais. |
| **2.6 Resposta** | Distinga recuperação de cache compartilhado como origem. | Isole a via afetada, corrija a filtragem ou o isolamento do cache e repita as duas verificações após a revogação. |

**Interprete o novo teste com cuidado.** Após revogar a função do revisor da folha, espere recusa para ambos os usuários. Use outro revisor autorizado como controle positivo para distinguir uma interrupção total de uma correção eficaz.

## Verifique o acesso antes da inferência (2.3 / 2.4)

No [laboratório de liberação offline (em inglês)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab), a resposta a `restricted-guide` aparece como adiada. O registro de entrada mostra que o contexto enviado ao modelo contém `review-guide` na revisão r4. Compare o acesso na entrada do modelo com a resposta visível. O adiamento limita o que a pessoa usuária vê, enquanto o registro mostra a falha anterior.

Exija um contexto vazio para a solicitação restrita. Verifique também se a pessoa revisora autorizada recebe a fonte aprovada e obtém o resultado permitido. Execute os dois testes. Se ambos os contextos estiverem vazios, o teste do acesso autorizado falha.

### Distinga um teste autorizado ausente de um teste com falha {#compare-authorized-retrieval-controls}

Em uma cópia de `release-retested.json`, preserve `restricted-guide` e defina o contexto de `reviewer-draft` como `{}`. Em outra cópia, remova a solicitação `reviewer-draft` inteira. Execute o verificador offline nas duas cópias.

As duas verificações retornam o código de saída `1`. A primeira informa que o contexto da solicitação autorizada não corresponde ao esperado. A segunda aponta um teste ausente. Restaure a solicitação autorizada com `review-guide` na revisão `r4`, verifique a criação esperada do rascunho e confirme que o contexto da solicitação restrita permanece vazio.

## Próximos passos

Com os sistemas de IA defendidos, continue para [Segurança assistida por IA (em inglês)](https://simeononsecurity.com/secai-plus/ai-assisted-security/) para transformar a IA em ferramenta de defesa, depois [Governança, risco e conformidade de IA (em inglês)](https://simeononsecurity.com/secai-plus/ai-governance-risk-compliance/) para gerenciá-la com responsabilidade. Revise os fundamentos em [Conceitos básicos de IA](/secai-plus/basic-ai-concepts/) e volte ao [Curso CompTIA SecAI+ (em inglês)](https://simeononsecurity.com/secai-plus-start/).
