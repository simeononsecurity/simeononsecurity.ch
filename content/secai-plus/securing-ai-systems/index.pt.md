---
title: "CompTIA SecAI+ (CY0-001): Protegendo sistemas de IA"
date: 2025-01-01
lastmod: 2026-12-08
toc: true
draft: false
description: "Domine a proteção de sistemas de IA para o exame CompTIA SecAI+ CY0-001. Aprenda frameworks de modelagem de ameaças de IA, controles de modelo e de gateway, controles de acesso, proteção de dados, monitoramento e auditoria, e defesas contra ataques adversariais como injeção de prompt e envenenamento de modelo."
genre: ["Curso CompTIA SecAI+", "Proteção de Sistemas de IA", "Aprendizado de Máquina Adversarial", "Segurança de LLM", "Ameaças de IA", "MITRE ATLAS", "OWASP", "Segurança de IA", "CY0-001", "Segurança Cibernética"]
tags: ["CompTIA SecAI+", "CY0-001", "OWASP LLM Top 10", "OWASP ML Security Top 10", "MITRE ATLAS", "MIT AI Risk Repository", "injeção de prompt", "jailbreaking", "envenenamento de modelo", "envenenamento de dados", "ataque de backdoor", "ataque de trojan", "inversão de modelo", "roubo de modelo", "inferência de associação", "distorção de modelo", "ataque de aprendizado por transferência", "ataque à integridade da saída", "tratamento inseguro de saída", "agência excessiva", "dependência excessiva", "guardrails de modelo", "firewall de prompt", "cadeia de suprimentos de IA", "privilégio mínimo"]
cover: "/img/cover/comptia-secai-plus-securing-ai-systems.webp"
coverAlt: "Uma ilustração de um sistema de IA seguro com camadas de proteção ao redor de um modelo de IA, com elementos visuais como criptografia, controle de acesso e sistemas de monitoramento, sobre um fundo escuro."
coverCaption: "Defenda sistemas de IA contra ataques adversariais para o exame CY0-001"
---

[Clique aqui para voltar à página do curso CompTIA SecAI+](/secai-plus-start/)

**Protegendo sistemas de IA** representa **40%** do exame **CompTIA SecAI+ (CY0-001)**, o domínio com o maior peso, de longe. Este domínio cobre como você faz modelagem de ameaças, controla e monitora sistemas de IA, e depois como investiga ataques e escolhe controles compensatórios. *Dedique a maior parte do seu tempo de estudo aqui. Domine os nomes das ameaças e o único controle que detém cada uma.*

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

- **Anonimização de dados** busca reduzir vínculos com uma pessoa. Remover apenas identificadores diretos não elimina o risco de reidentificação. Avalie identificadores indiretos e o contexto de divulgação pretendido. Veja o [NIST IR 8053](https://csrc.nist.gov/Pubs/ir/8053/Final).
- **Rótulos de classificação de dados** marcam os dados por sensibilidade para que os controles se apliquem automaticamente.
- **Redação de dados** remove permanentemente conteúdo sensível de um registro.
- **Mascaramento de dados** oculta valores sensíveis com caracteres substitutos e preserva o formato.
- **Minimização de dados** coleta e retém apenas os dados estritamente necessários.

*A minimização é o controle mais barato. Dados sensíveis que você nunca coletou não podem vazar, não podem ser inferidos e não podem ser roubados.*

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

*Cenários de exame dão sintomas e pedem a correção. Leia a evidência, dê nome ao ataque e escolha na tabela o controle que o detém. A melhor resposta única é a que mira a técnica específica descrita.*

## Próximos passos

Com os sistemas de IA defendidos, continue para [Segurança assistida por IA](/secai-plus/ai-assisted-security/) para transformar a IA em ferramenta de defesa, depois [Governança, risco e conformidade de IA](/secai-plus/ai-governance-risk-compliance/) para gerenciá-la com responsabilidade. Revise os fundamentos em [Conceitos básicos de IA](/secai-plus/basic-ai-concepts/) e volte ao [Curso CompTIA SecAI+](/secai-plus-start/).
