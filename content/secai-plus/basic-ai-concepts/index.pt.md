---
title: "CompTIA SecAI+ CY0-001: Fundamentos de IA e verificação de procedência"
date: 2025-01-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Verifique as revisões das fontes recuperadas e avalie o que um registro assinado demonstra sobre a procedência da mídia."
genre: ["Curso CompTIA SecAI+", "Conceitos de IA", "Aprendizado de Máquina", "Aprendizado Profundo", "Grandes Modelos de Linguagem", "IA Generativa", "Gestão de Dados", "Segurança de IA", "CY0-001", "Inteligência Artificial"]
tags: ["CompTIA SecAI+", "CY0-001", "aprendizado de máquina", "aprendizado profundo", "arquitetura Transformer", "IA generativa", "grandes modelos de linguagem", "pequenos modelos de linguagem", "engenharia de prompt", "prompts de sistema", "ajuste fino", "quantização", "poda", "geração aumentada por recuperação", "representações vetoriais", "armazenamento vetorial", "linhagem de dados", "procedência de dados", "integridade de dados", "ciclo de vida de IA", "humano no circuito", "fundamentos de IA"]
cover: "/img/cover/futuristic-data-center-cloud-computing-illustration.webp"
coverAlt: "Um data center futurista repleto de fileiras de racks de servidores brilhantes e telas holográficas, sobre um fundo escuro com detalhes vibrantes em azul e verde."
coverCaption: "Domine os fundamentos de IA por trás do exame CY0-001"
archive-tags: ["transformers"]
---

[Clique aqui para voltar à página do curso CompTIA SecAI+ (em inglês)](https://simeononsecurity.com/secai-plus-start/)

**Conceitos básicos de IA relacionados à segurança cibernética** representam **17%** do exame **CompTIA SecAI+ (CY0-001)**. Este domínio constrói o vocabulário comum que você precisa antes de proteger a IA ou usá-la para defender uma rede. *Você não protege um sistema que não entende, então domine estes termos primeiro. Todos os domínios seguintes dependem deles.*

A IA não é mágica. É estatística, dados e poder computacional trabalhando juntos. Quando você vê como os modelos aprendem, como os prompts os conduzem, como a qualidade dos dados molda o comportamento e como um modelo percorre seu ciclo de vida, os riscos de segurança ficam óbvios e as defesas fazem sentido. Este domínio tem três objetivos: comparar tipos e técnicas de IA, explicar a segurança de dados para IA e explicar a segurança em todo o ciclo de vida da IA.

## Fundamentos de IA e aprendizado de máquina

O campo se organiza em camadas. Cada camada interna é uma abordagem mais específica para construir sistemas que imitam o raciocínio humano.

| Termo | O que significa |
|------|---------------|
| **Inteligência artificial (IA)** | Qualquer sistema que imita o raciocínio ou a tomada de decisão humana |
| **Aprendizado de máquina (ML)** | Sistemas que aprendem padrões a partir de dados em vez de seguir regras explícitas |
| **Aprendizado profundo** | Aprendizado de máquina que usa redes neurais de muitas camadas para modelar padrões complexos |
| **IA generativa** | IA que cria conteúdo novo, como texto, imagens, áudio ou código |
| **Aprendizado estatístico** | Extrair inferências de dados com métodos estatísticos em vez de lógica escrita à mão |

*O aprendizado estatístico sustenta todo o aprendizado de máquina. Quando você vê uma pergunta sobre como um modelo "aprende", a resposta quase sempre é extração de padrões dos dados, não regras programadas.*

## Principais arquiteturas de modelo

Alguns designs específicos alimentam a IA moderna, e o exame espera que você saiba diferenciá-los.

- Um **transformer** é a arquitetura de rede neural por trás dos modelos de linguagem modernos. Ele usa um mecanismo de atenção para ponderar como as partes da entrada se relacionam, o que permite lidar bem com contexto longo.
- Uma **rede adversária generativa (GAN)** combina duas redes concorrentes. Um gerador cria dados falsos e um discriminador os julga, e o gerador melhora até que o discriminador não consiga mais distinguir sua saída de dados reais.
- **Processamento de linguagem natural (NLP)** é o conjunto de técnicas que permite às máquinas entender, interpretar e produzir linguagem humana.
- Um **grande modelo de linguagem (LLM)** é um modelo de NLP treinado em enormes corpora de texto para gerar e raciocinar sobre linguagem.
- Um **pequeno modelo de linguagem (SLM)** é um modelo compacto ajustado para eficiência e uso no dispositivo, onde custo, latência e privacidade importam.

*As GANs são o motor por trás dos deepfakes, que voltam no Domínio 3. Lembre-se do par gerador contra discriminador.*

## Técnicas de treinamento de modelo

Como um modelo aprende determina quais dados ele precisa e onde pode falhar.

| Método | Como treina |
|--------|---------------|
| **Aprendizado supervisionado** | Aprende com pares rotulados de entrada e saída |
| **Aprendizado não supervisionado** | Encontra estrutura e agrupamentos em dados não rotulados |
| **Aprendizado por reforço** | Aprende com recompensas e penalidades enquanto interage com um ambiente |
| **Aprendizado federado** | Treina localmente e compartilha atualizações de modelo para agregação em vez de reunir rotineiramente registros brutos de treinamento |

O aprendizado federado reduz transferências rotineiras de dados brutos, mas não garante privacidade. Atualizações de modelo e o modelo treinado podem revelar informações sobre os participantes. Avalie o fluxo de dados, aplique proteções adequadas, como agregação segura quando necessário, e teste o risco de privacidade. Veja a [análise do NIST sobre ataques de privacidade em aprendizado federado](https://www.nist.gov/blogs/cybersecurity-insights/privacy-attacks-federated-learning).

Depois do treinamento base, você adapta e reduz o modelo para produção:

- **Ajuste fino** adiciona treinamento extra para adaptar um modelo pré-treinado a uma tarefa ou domínio específico.
- **Poda** remove pesos desnecessários para reduzir um modelo sem grande perda de precisão.
- **Quantização** reduz a precisão numérica dos pesos para economizar memória e executar mais rápido.
- **Validação de modelo** testa um modelo treinado em dados reservados para confirmar que ele generaliza em vez de memorizar.
- Um **epoch** é uma passagem completa de todo o conjunto de dados de treinamento pelo modelo.

### Compare um modelo menor com uma referência

Uma equipe quer classificar chamados mais rápido. A **poda** remove parâmetros ou estruturas selecionados. A **quantização** reduz a precisão numérica. Meça os resultados de ambas no equipamento de destino. Nenhuma garante maior velocidade ou manutenção da exatidão nas classes raras.

Para o **objetivo 1.1**, compare os modelos com os mesmos casos reservados. Se a referência detecta 19 de 20 chamados urgentes e o modelo menor detecta 15, a sensibilidade cai de 95% para 75%. *Se a sensibilidade mínima para chamados urgentes for de 90%, rejeite o modelo menor mesmo com maior exatidão geral.*

## Engenharia de prompt

Você conduz o comportamento do modelo pelos prompts e papéis que fornece, sem retreiná-lo.

- Um **prompt de sistema** define o papel, as regras e as restrições do modelo antes de qualquer entrada do usuário.
- Um **prompt de usuário** é a entrada que uma pessoa fornece durante a conversa.
- Um **papel de sistema** atribui a persona ou a função que o modelo deve adotar, como revisor de segurança rigoroso ou tutor prestativo.
- Um **template de prompt** é uma estrutura reutilizável e parametrizada para entradas e saídas consistentes. Ele não é uma fronteira de autorização.

O número de exemplos incluído no prompt também molda a resposta:

| Técnica | Exemplos fornecidos |
|-----------|----------------|
| **Prompt zero-shot** | Nenhum, o modelo depende do treinamento anterior |
| **Prompt one-shot** | Um único exemplo a seguir |
| **Prompt multi-shot** | Vários exemplos para estabelecer o padrão |

Templates de prompt e prompts de sistema orientam o comportamento. Aplique permissões de acesso e de ferramentas fora do modelo. Teste entradas não confiáveis em busca de substituição de instruções.

### Verifique o que o modelo copia dos exemplos (objetivo 1.1)

O resumo do chamado exige o campo `owner`. A instrução do sistema pede `unknown` quando o chamado não informa responsável. Em cada comparação use o mesmo modelo, a mesma regra e o mesmo chamado inédito. Nos resultados fornecidos, o prompt sem exemplos retorna `unknown`. Com um exemplo, o modelo copia `NetOps` embora o chamado não indique responsável. Com dois exemplos, um com responsável e outro sem, retorna `unknown` para esse registro. Considere corretos o primeiro e o terceiro resultados. Teste novos chamados com e sem responsável antes de adotar o modelo de prompt.

## Processamento de dados para IA

Modelos são tão bons quanto seus dados, então você os gerencia e verifica em cada etapa.

- **Limpeza de dados** corrige ou remove registros imprecisos, incompletos e duplicados.
- **Verificação de dados** confirma que os dados estão corretos e adequados ao propósito antes do treinamento.
- **Linhagem de dados** documenta o caminho dos dados desde a origem por todas as transformações.
- **Procedência de dados** estabelece de onde os dados vieram originalmente e como foram produzidos.
- **Integridade de dados** garante que os dados estejam precisos e inalterados durante toda a vida.
- **Aumento de dados** expande um conjunto de dados criando cópias modificadas de registros existentes.
- **Balanceamento de dados** ajusta as proporções das classes para que o modelo não fique enviesado para as classes majoritárias.

*Linhagem versus procedência confunde muita gente. Procedência é a origem, linhagem é a jornada completa, incluindo cada mudança no caminho.*

**Evite vazamento de dados entre conjuntos (1.2 e 1.3).** Agrupe registros por incidente antes de separar treino, validação e teste. Nesta comparação, aplique aumento de dados e balanceamento de classes somente ao treino. Mantenha frequências de classe realistas na avaliação final. Se duas versões do mesmo chamado ficarem em conjuntos diferentes, reagrupe e repita a avaliação.

## Tipos de dados

Os dados vêm em três formas, e a forma determina como você os armazena e processa.

| Tipo | Estrutura | Exemplo |
|------|-----------|---------|
| **Estruturado** | Esquema rígido de linhas e colunas | Uma tabela de banco de dados relacional |
| **Semiestruturado** | Tags ou chaves, mas sem esquema fixo | JSON, XML ou arquivos de log |
| **Não estruturado** | Sem modelo predefinido | Texto livre, imagens, áudio ou vídeo |

## Fundamentação com RAG

Para manter as saídas precisas e atuais, você fundamenta um modelo em conhecimento externo confiável em vez de depender apenas do que ele memorizou no treinamento.

- **Geração aumentada por recuperação (RAG)** recupera documentos relevantes no momento da consulta e os entrega ao modelo, para que a resposta se baseie nas suas fontes confiáveis.
- **Embeddings** são representações vetoriais numéricas de dados que capturam significado, então itens semelhantes ficam próximos no espaço vetorial.
- **Armazenamento vetorial** é um banco de dados de embeddings que permite busca rápida por similaridade para encontrar o conteúdo mais relevante para uma consulta.
- **Marca d'água** insere um marcador oculto e detectável para identificar conteúdo gerado por IA ou criar uma impressão digital de um modelo.

**O que indica a ausência de marca d'água (1.2)?** Um detector não encontra a marca em uma cópia compactada de um vídeo de treinamento. Registre “marca não detectada” e solicite o original e o registro de procedência. Um gerador fora do esquema de marcação ou uma falha de detecção daria o mesmo resultado. [Orientação do NIST sobre procedência assinada](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf) explica como a edição afeta a detecção.

*O RAG reduz alucinações ao dar fatos ao modelo para citar, mas os documentos recuperados viram uma nova superfície de ataque. Documentos de origem envenenados entram direto na resposta.*

### Confira o que um registro de procedência assinado demonstra {#verify-signed-media-provenance}

Uma pessoa revisora recebe duas cópias de um vídeo de treinamento sintético. Na cópia A, o validador confirma que o registro de procedência assinado pertence ao arquivo e que o signatário consta na lista de publicadores aprovados. O registro descreve uma cena encenada. A cópia B foi compactada e enviada separadamente. Seu registro de procedência não está disponível.

Para A, documente o vínculo verificado, o signatário aprovado e a descrição da encenação no registro. Para B, deixe a origem sem verificação e solicite o original ou um vínculo documentado com a versão aprovada. Exija evidência independente antes de tratar qualquer cópia como prova de um evento real. [Orientação do NIST sobre procedência assinada](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf)

## O ciclo de vida seguro da IA

Segurança não é uma etapa que você adiciona no final. Você a constrói em cada estágio do ciclo de vida de desenvolvimento do modelo, da primeira pergunta de negócio à manutenção contínua.

| Estágio | O que acontece | Foco de segurança |
|-------|--------------|----------------|
| **Caso de uso de negócio** | Defina o problema e confirme que ele atende a necessidades reais | Alinhe o projeto aos objetivos corporativos antes de gastar |
| **Coleta de dados** | Reúna os dados com os quais o modelo aprenderá | Verifique a confiabilidade e a autenticidade de cada fonte |
| **Preparação de dados** | Limpe, rotule, balance e transforme os dados | Proteja a integridade e remova campos sensíveis cedo |
| **Desenvolvimento/seleção do modelo** | Construa ou escolha o modelo | Avalie modelos e bibliotecas de terceiros quanto a risco de cadeia de suprimentos |
| **Avaliação do modelo** | Meça precisão, viés e robustez | Teste com entradas adversariais, não apenas dados limpos |
| **Implantação** | Libere o modelo em produção | Aplique controles de acesso, guardrails e criptografia |
| **Validação** | Confirme que o modelo implantado se comporta como esperado | Verifique se ele generaliza e atende aos requisitos em produção |
| **Monitoramento e manutenção** | Acompanhe o modelo em produção ao longo do tempo | Detecte deriva, abuso, picos de custo e precisão degradada |
| **Feedback e iteração** | Leve resultados do mundo real de volta para a melhoria | Proteja o ciclo de feedback contra envenenamento e distorção |

*O exame formula muitas questões como "em qual estágio este controle deve ser aplicado?". Ancore cada controle no seu estágio do ciclo de vida em vez de memorizar controles isolados.*

Quando você escolhe suas fontes de dados, duas qualidades importam mais:

- **Confiabilidade** significa que a fonte é confiável e livre de registros maliciosos ou de baixa qualidade.
- **Autenticidade** significa que os dados são genuínos e não foram forjados ou adulterados em trânsito.

## Design de IA centrado nas pessoas

A IA responsável mantém as pessoas no controle de decisões relevantes. Os objetivos listam três níveis de envolvimento humano.

- **Humano no circuito** coloca uma pessoa no caminho da decisão para revisar ou aprovar saídas específicas da IA antes que tenham efeito.
- **Supervisão humana** é o acompanhamento mais amplo e contínuo do comportamento e dos resultados gerais do sistema.
- **Validação humana** faz uma pessoa confirmar que a saída de um modelo está correta antes de confiar nela ou agir com base nela.

*Use humano no circuito quando uma decisão individual precisa de aprovação, e supervisão humana quando você governa o sistema como um todo. A distinção aparece neste domínio e no Domínio 4.*

## Interprete os resultados da IA sem exageros

Os conceitos se sobrepõem e não formam uma hierarquia rígida. O aprendizado estatístico abrange diversos métodos e costuma incluir o aprendizado de máquina. A IA generativa designa uma família de tarefas. Transformers e GANs são arquiteturas. Um sistema generativo pode dispensar ambas.

Um LLM gera uma continuação provável a partir da entrada e dos parâmetros aprendidos. A fluência não comprova raciocínio correto, fatos atuais ou acesso a uma fonte autorizada. Avalie a resposta conforme a tarefa, as evidências e o impacto antes de confiar nela. O prompt ou papel altera as instruções sem impor permissões ou confidencialidade.

O RAG adiciona material recuperado ao contexto sem garantir fatos corretos ou citações. Confira o responsável pela fonte, a atualidade, as permissões e a qualidade da recuperação. Trate o texto como entrada não confiável devido a possíveis instruções maliciosas ou dados manipulados. Verifique a autorização na recuperação e exija referências a trechos específicos quando precisar de evidências.

A validação com dados reservados mede a generalização antes do lançamento. Em produção, monitore se a configuração corresponde ao modelo aprovado, se o comportamento muda e se os usuários conseguem gerar respostas inseguras. Documente a divisão dos dados, as condições e o limiar de aceitação para delimitar o resultado.

## Ressalvas sobre deepfakes e formatos estruturados (objetivos 1.1 e 1.2)

Redes adversárias generativas (GANs) produzem mídias sintéticas e deepfakes. Modelos de difusão e outros modelos generativos também criam ou alteram mídias. A família do modelo fornece contexto sem comprovar a autenticidade de imagem, voz ou vídeo.

JSON e XML admitem esquemas e validação sem exigir um esquema universal. JSON Schema e XML Schema permitem impor estruturas, tipos e restrições por aplicação. Valide conforme o esquema esperado pelo sistema receptor e preserve entradas inesperadas ou malformadas para análise segura.

## Verifique a versão da fonte recuperada (1.2)

No [laboratório de liberação offline (em inglês)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab), compare a solicitação `public-guide` com o inventário de documentos aprovados. A resposta parece plausível. O modelo recebeu a revisão r2 do guia de suporte, mas a política exige a revisão r3.

Registre a solicitação, o identificador do documento e as revisões observada e aprovada. Confirme com a pessoa responsável pela recuperação qual versão chegou ao modelo. O identificador indica o documento e a revisão indica a cópia específica. No novo teste, espere `support-guide` na revisão r3 e uma resposta pelo fluxo aprovado.

## Próximos passos

Com os fundamentos estabelecidos, continue para [Protegendo sistemas de IA](/secai-plus/securing-ai-systems/) para defender modelos contra ataques adversariais, depois [Segurança assistida por IA (em inglês)](https://simeononsecurity.com/secai-plus/ai-assisted-security/) para colocar a IA a serviço da defesa. Volte ao [Curso CompTIA SecAI+ (em inglês)](https://simeononsecurity.com/secai-plus-start/) e reveja as [dicas para passar nos exames CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/).
