---
title: "Rentabilidade da mineração de NEB e Pearl com três RTX 3070"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Compare os créditos de NEB na pool com uma estimativa para Pearl usando as mesmas placas a $0.115/kWh. Veja o preço de equilíbrio do NEB e o que a proposta de FP8 do Pearl significa para as séries RTX 30 e 40."
genre: ["Mineração com GPU", "Criptomoedas"]
tags: ["NEB versus Pearl", "Rentabilidade da RTX 3070", "Neural Engine Byte", "FP8 do Pearl", "Custo de energia da GPU", "Ada Lovelace"]
cover: "/img/cover/neb-pearl-3070-daily-margin.webp"
coverAlt: "Margens diárias após o custo de energia de três RTX 3070, com os créditos de NEB à esquerda e a estimativa para Pearl à direita."
coverCaption: ""
---

Pearl teve a **maior margem diária estimada após o custo de energia das GPUs** em nossas três RTX 3070. A $0.115/kWh, os créditos observados no teste com Neural Engine Byte (NEB) equivaleram a uma margem diária de **US$ 1,01 após o custo de energia das GPUs**, ou **US$ 1,25** se todos os créditos ainda não confirmados atingissem a maturidade. Para as mesmas placas minerando Pearl (PRL), a estimativa foi de **$2.81 por dia**. Neste teste, o NEB cobriu o custo de energia das placas, o suficiente para justificar uma nova avaliação se a mineração de Pearl deixar de ser economicamente viável. A margem exclui o preço de compra das placas.

## Quanto três RTX 3070 renderam em NEB

Às **19h38 de 28 de novembro de 2026, no horário central dos EUA**, o teste na Suprnova já durava cerca de 22.13 horas. Um único worker representava as três placas. A API de conta da Suprnova mostrava **3.17454 NEB pagos, 0.86145 NEB confirmados e aguardando pagamento, e 0.51558 NEB não confirmados**.

O campo `totalBalance` da API da pool, com valor de 4.03599 NEB, inclui pagamentos anteriores. Com os créditos ainda não confirmados, o total acumulado na conta da pool chega a 4.55157 NEB. Esses créditos incluem também duas execuções breves de configuração imediatamente antes da sessão cronometrada. [Condições de pagamento da Suprnova](https://neb.suprnova.cc/) · [Documentação da API da pool](https://neb.suprnova.cc/API.html)

Avaliamos os créditos em **$0.442 por NEB**, com base na cotação do par NEB/USDT da SafeTrade exibida pela pool e assumindo paridade entre USDT e dólar. O feed indicava um volume de cerca de 14.049 USDT nas últimas 24 horas. O preço da última negociação serve de referência para a avaliação. O preço disponível para vender uma quantidade específica depende das ofertas de compra, do spread e das taxas. O teste não incluiu nenhuma venda. [Feed de preços da Suprnova](https://neb.suprnova.cc/api/pools/neb/price) · [Mercados de negociação do NEB](https://hashrate.no/coins/NEB/markets)

| USD por dia, três placas | NEB, confirmados / incluindo não confirmados | Estimativa para Pearl |
|---|---:|---:|
| **Receita bruta antes das taxas** | Sem medição | $3.67 |
| **Após as taxas da pool e do minerador** | $1.93 / $2.18 | $3.56 |
| **Custo de energia das GPUs** | $0.93 | $0.75 |
| **Margem após o custo de energia das GPUs** | **$1.01 / $1.25** | **$2.81** |

Os cálculos usam valores sem arredondamento. **Pearl ficou $1.55 por dia à frente no conjunto das três placas**, mesmo incluindo os créditos de NEB ainda não confirmados. A margem do NEB ficou 55% abaixo da de Pearl. Os créditos pagos e pendentes já descontam a taxa de 1% da pool Suprnova. O Suprminer cobra 0% na mineração de NEB. Em 7.837 leituras de telemetria, a potência média combinada das placas foi de 336.9 W, o equivalente a cerca de 8.09 kWh por dia. Cada placa operou com um limite de potência de 120 W. [Condições da pool Suprnova](https://neb.suprnova.cc/)

## Como estimamos o rendimento de Pearl nas mesmas placas

Imediatamente antes da troca, o minerador registrou **70.22, 70.25 e 70.23 TH/s**, com potência de **89.6, 93.6 e 88.7 W**, respectivamente. Multiplicamos o total de 210.70 TH/s pela receita à cotação do momento no Hashrate.no, de $0.0174 por TH/s por dia. Aplicamos a taxa de 1% da LuckyPool e a taxa de desenvolvimento de 2% do SRBMiner 3.9.0 para Pearl. Em seguida, subtraímos o custo de energia. A unidade TH/s se refere à carga de trabalho de Pearl. Dividir diretamente o desempenho de Pearl em TH/s pelo de NEB em MH/s daria uma razão sem significado. [Receita por TH/s de Pearl](https://hashrate.no/coins/PRL) · [Condições da LuckyPool](https://pearl.luckypool.io/) · [Tabela de taxas do SRBMiner 3.9.0](https://github.com/doktor83/SRBMiner-Multi/blob/3.9.0/README.md)

| Como reproduzir a comparação | Cálculo |
|---|---|
| **Valor diário equivalente dos créditos de NEB** | NEB creditados × 24 ÷ 22.13 horas × $0.442 |
| **Receita de Pearl após as taxas** | 210.70 × $0.0174 × 0.99 × 0.98 |
| **Custo de energia por dia** | Potência das placas em watts ÷ 1.000 × 24 × $0.115 |

**Os números se baseiam em evidências diferentes.** Para NEB, usamos os créditos observados na pool, convertidos em valores diários. Para Pearl, usamos leituras anteriores à troca e uma taxa de receita de mercado posterior. Nenhuma das colunas registra pagamentos durante um mesmo período de 24 horas, uma inversão duradoura na rentabilidade relativa ou um lucro calculado com base no consumo medido na tomada. O cálculo da margem exclui o consumo do computador que hospeda as GPUs, a refrigeração, as perdas da fonte de alimentação, os custos de hardware e os encargos de pagamento e de venda. A comparação também exclui a receita opcional de Pearl com mineração combinada. [Opções de pools para Pearl](https://pearl.luckypool.io/) · [Configuração e rentabilidade da mineração de Pearl](/articles/pearl-prl-mining-guide-2026/)

## O que a migração de Pearl para FP8 significa para as séries RTX 30 e 40

Em 28 de novembro, **Pearl já havia ativado o FP8 na rede de testes**. A alteração de consenso integrada em 26 de novembro deixou indefinida a altura do bloco de ativação na rede principal. Aqui, FP8 significa operações matriciais em ponto flutuante de oito bits com regras específicas de arredondamento. As regras incorporaram dois perfis aritméticos, H100 e B200. O simples fato de uma GPU executar algumas operações em FP8 não basta para gerar resultados aceitos por qualquer um dos dois perfis. [Alteração de consenso integrada ao Pearl](https://github.com/pearl-research-labs/pearl/pull/528) · [Perfis de dispositivos do verificador](https://github.com/pearl-research-labs/pearl/blob/adbfbbac351311859f7f662060f40ef6e57fe109/zk-pow/src/v4/api/public_params.rs)

- **Série RTX 30, incluindo nossa 3070.** A arquitetura Ampere não oferece operações FP8 nativas nos Tensor Cores. Se a rede principal ativar os perfis já integrados e não surgir um minerador compatível e viável na prática, a receita atual de Pearl será uma referência ruim para prever o rendimento dessas placas. [Tabelas de capacidade computacional da NVIDIA](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
- **Série RTX 40.** A arquitetura Ada oferece suporte nativo a FP8, com comportamento de acumulação diferente. Uma proposta separada descreve um perfil para Ada testado com uma RTX 4070 Ti SUPER. Ainda havia trabalho pendente no verificador de consenso e no sistema de provas. A proposta seguia aberta em 28 de novembro. Não testamos nenhuma placa da série RTX 40. [Proposta de perfil para dispositivos Ada e resultados dos testes](https://github.com/pearl-research-labs/pips/pull/16)

## NEB é a próxima moeda rentável depois de Pearl?

Os **4.94 NEB/dia** do teste incluem os créditos da pool referentes a recompensas ainda não confirmadas. Com esse rendimento, **o preço de equilíbrio para cobrir o custo de energia das GPUs ficou perto de $0.19/NEB**. Para igualar a margem de $2.81 de Pearl, o NEB teria de valer aproximadamente **$0.76/NEB**, mantendo fixos o rendimento, as taxas, o custo de energia e a taxa de receita de Pearl. Se você considerar apenas os créditos confirmados, esses preços sobem para cerca de $0.21 e $0.85. Para calcular o preço de equilíbrio de energia do seu equipamento de mineração, divida o custo diário de energia pelo rendimento diário em moedas.

**Novos mineradores disputariam as mesmas recompensas.** Se antigos mineradores de Pearl passarem a minerar NEB e, após o ajuste de dificuldade, a quantidade de moedas creditadas a você cair pela metade, a cotação de $0.442/NEB resulta em cerca de $1.09 de receita e **$0.16/dia** após o custo de energia dessas três placas, incluindo os créditos ainda não confirmados. Uma potência adicional de 60 W na tomada custaria cerca de $0.17/dia. Com uma margem tão estreita, desligar o equipamento é uma alternativa plausível. Esse cenário mantém fixas a cotação e a potência das suas placas.

**A utilidade dos resultados é outro motivo para fazer um teste.** O software de Pearl combina multiplicação de matrizes com um minerador que serve modelos. Um pagamento convencional de pool, por si só, nada diz sobre a demanda por inferência. NEB produz classificadores astronômicos exportáveis. Um experimento do próprio projeto com estrelas de baixo brilho revelou uma limitação na utilidade desses classificadores fora da distribuição dos dados de treinamento. Os resultados técnicos dos dois projetos não demonstram a existência de compradores para o que produzem. [Arquitetura de mineração de Pearl](https://github.com/pearl-research-labs/pearl) · [Resultados científicos e viabilidade de longo prazo do NEB](/articles/neb-blockchain-proof-of-training/)

**Se você já tem uma RTX 3070, inclua NEB entre as alternativas.** Antes de trocar, verifique novamente o estado da ativação na rede principal de Pearl, as versões compatíveis dos mineradores, a dificuldade do NEB e uma oferta de compra pela qual você consiga vender. Ao longo de vários dias, registre as recompensas liquidadas e o consumo de energia na tomada. Compare esses dados com o consumo em repouso e com os resultados de outras moedas. Este teste compara duas moedas em um único modelo de GPU. Para reproduzir a parte do teste com NEB, siga o [passo a passo de mineração na Suprnova](/articles/how-to-mine-neb/).
