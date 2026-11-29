---
title: "A prova de treinamento da NEB produz ciência útil?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Avalie a blockchain da NEB com base nos modelos Kepler e TESS, em um teste de controle com estrelas de menor brilho em que o modelo falhou e nas evidências necessárias para o uso científico a longo prazo."
genre: ["Blockchain", "Aprendizado de máquina", "Astronomia"]
tags: ["Neural Engine Byte", "Prova de treinamento da NEB", "Kepler", "TESS", "Classificadores astronômicos", "Prova de trabalho útil"]
cover: "/img/cover/neb-tess-eclipse-control.webp"
coverAlt: "Comparação entre 56 sinais classificados como eclipses nas curvas de luz reais e 319 no controle com inversão de sinal."
coverCaption: ""
---

A Neural Engine Byte (NEB) produz **modelos disponíveis para inspeção independente**. O teste mais sólido que o projeto publicou também mostra onde o modelo deixa de ser útil. Em sinais de telescópio reservados para avaliação, o modelo da NEB para o Satélite de Pesquisa de Exoplanetas em Trânsito (TESS) encontrou 223 dos 250 eclipses. Em uma amostra de estrelas de menor brilho, o mesmo modelo sinalizou mais eclipses em um controle com ruído do que nas observações reais. Para um astrônomo, esses resultados justificam testar um modelo gratuito. Para quem avalia investir em anos de consumo de eletricidade para minerar, a demanda pelos resultados do modelo segue sem comprovação. [Experimento e controle do projeto com o TESS](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

## O que a prova de treinamento da NEB deixa após cada bloco

A **prova de treinamento** vincula a elegibilidade para uma recompensa de mineração a um cálculo sobre os dados de treinamento. A NEB usa aritmética de números inteiros para que outros nós reproduzam o resultado com exatidão. Uma função hash chamada BLAKE3 transforma o resultado e a chave da tentativa em um bilhete numérico. Atingir o limiar menos exigente da rede torna a participação elegível. Atingir o limiar mais rigoroso, exigido para um bloco, permite ao minerador propor um bloco. [Regras de participações da NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md)

A rede principal da NEB entrou em operação em 18 de novembro de 2026 com dois **classificadores**, pequenas redes neurais treinadas para atribuir rótulos a sinais. O modelo Kepler distingue possíveis trânsitos planetários de falsos positivos. Um trânsito é uma queda no brilho de uma estrela quando um objeto passa à sua frente. O modelo TESS distingue sinais semelhantes a eclipses de sinais sem interesse. Cada modelo tem seus próprios pesos, os valores aprendidos durante o treinamento. Os blocos alternam entre os dois conjuntos de dados. [Especificação da rede principal](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Arquitetura dos modelos](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/nebhash-v2.md)

| Da GPU ao modelo reutilizável | O que o protocolo estabelece |
|---|---|
| **Tentativa** | Um cabeçalho candidato seleciona 16 amostras. O gradiente de treinamento dessas amostras, que indica um ajuste proposto nos pesos, ajuda a determinar um bilhete de sorteio. |
| **Participação na blockchain** | Um bilhete que atende ao critério da rede para participações se qualifica para inclusão. As participações de um pool seguem um critério menos exigente e servem à contabilidade do pool. |
| **Atualização do modelo** | Um bloco lista as participações qualificadas da rodada anterior. Os nós reproduzem a contribuição dessas participações e atualizam os pesos associados. Uma lista vazia mantém os pesos inalterados. |
| **Exportação** | Um nó disponibiliza os dados do modelo por meio da chamada `getmodel`. Pesquisadores usam versões congeladas do modelo para pontuar outras observações e comparar métodos. |

Essa distinção importa na hora de avaliar o custo da eletricidade. Em um estado fixo do modelo, os mineradores armazenam em cache os cálculos exatos de cada amostra e os reutilizam em tentativas posteriores. Mais tentativas aumentam as chances de ganhar, sem implicar um aumento proporcional no aprendizado. O consenso verifica o cálculo. A **validação independente** mede o valor científico. [Regras de participação e atualização](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md) · [Documento técnico sobre reutilização e premissas](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md) · [Interface do nó](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/node.md)

## Onde o resultado astronômico se sustenta

O projeto avaliou a versão do modelo TESS registrada no **bloco 11.457** em 1.860 sinais reservados para avaliação. Uma regra que classifica todos os sinais como sem interesse acerta 86.6% porque essa categoria domina a amostra. A NEB atingiu 95.0%. A contagem de erros revela mais do que a taxa geral de acerto. [Avaliação do TESS e preparação dos dados](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

| Nos sinais reservados para avaliação | Resultado |
|---|---:|
| **Eclipses conhecidos identificados** | 223 de 250 |
| **Eclipses conhecidos que passaram despercebidos** | 27 de 250 |
| **Sinais sem interesse sinalizados para revisão** | 66 de 1.610 |
| **Proporção dos sinais marcados que correspondem a eclipses conhecidos** | 223 de 289, cerca de 77% |

Em **1.977 estrelas de menor brilho** cujos dados passaram por outro fluxo de processamento, um teste de controle revelou uma limitação. A equipe inverteu o sinal de cada curva de luz. Uma queda real de brilho vira um pico. Mesmo assim, o modelo classificou como eclipses 319 sinais nas curvas invertidas e apenas 56 nas curvas reais. Encaminhar a um astrônomo todos os sinais marcados pelo modelo desperdiçaria o pouco tempo disponível para revisão dessa amostra. [Teste de controle com estrelas de menor brilho](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md#the-control)

O projeto então examinou os pixels das imagens originais para verificar a origem de uma queda de brilho. Em duas rodadas, a equipe relatou **seis binárias eclipsantes**, pares de estrelas que passam uma à frente da outra. Cinco já constavam em catálogos. A análise dos pixels forneceu a evidência decisiva. O programa separado `neb-sky` usa threads da CPU para examinar mais curvas de luz. Os mineradores do projeto também oferecem essa busca como recurso opcional. A mineração de um bloco, por si só, não comprova participação nessa busca. [Resultados do projeto](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md) · [Versão do programa de busca no céu](https://github.com/SilasEigen/neb/releases/tag/v1.0.11)

## O que tornaria a NEB viável a longo prazo?

- **Uso científico.** Entregue a uma equipe independente uma versão congelada do modelo, dados de estrelas que o modelo ainda não analisou e um orçamento fixo para revisão. Compare quantos candidatos por hora o modelo recupera com o desempenho de um classificador convencional ou de uma busca que começa pelos pixels. Publique os casos que passaram despercebidos e os falsos alarmes junto com os acertos. Um teste anterior com o Kepler ilustra o risco. Em um teste cego com o modelo antigo da rede de testes no bloco 1.428, a busca recuperou 17 sinais de planetas conhecidos e o classificador marcou nove como planetas. [Recuperação de sinais em teste cego com o Kepler](https://github.com/SilasEigen/neb/blob/v1.0.11/science/kbonus/README.md)
- **Valor gerado pela blockchain.** Compare a NEB com um treinamento convencional nos mesmos dados públicos. Use a mesma métrica nos dados reservados para avaliação e meça o consumo de energia na tomada. Um histórico reproduzível dos pesos ajuda alguém de fora do projeto a auditar um resultado. Se um treinamento mais barato produzisse uma triagem igual ou melhor, a justificativa econômica para financiar o projeto por meio da mineração perderia força. [Documento técnico da NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)
- **Segurança e financiamento a longo prazo.** A NEB tem como meta um bloco por minuto, começou com 20 NEB por bloco, destina 5% do subsídio ao projeto e reduz o subsídio pela metade a cada 450.000 blocos. Acompanhe os mineradores independentes, a receita de taxas e a continuidade do uso dos modelos à medida que o subsídio cai. A negociação do token e o funcionamento do software de mineração ainda deixam em aberto a existência de clientes recorrentes e a resistência à concentração da mineração. [Parâmetros de consenso](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Premissas de segurança do projeto](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)

A NEB já reúne evidências para justificar **um teste de pesquisa**. Um investimento de longo prazo em mineração exige evidências mais sólidas. Vale acompanhar se um grupo externo consegue usar uma versão publicada do modelo para recuperar mais sinais reais dentro de um orçamento fixo. Para testar a rede por conta própria, consulte o [guia de mineração em pool da NEB](/articles/how-to-mine-neb/). Para estimar o custo do teste, veja a [comparação entre NEB e Pearl na RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/).
