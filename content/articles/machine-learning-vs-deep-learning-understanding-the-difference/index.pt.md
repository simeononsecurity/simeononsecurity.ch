---
title: "Aprendizado de máquina e aprendizado profundo"
date: 2023-06-05
lastmod: 2027-01-01
toc: true
draft: false
description: "Conheça as diferenças entre aprendizado de máquina e aprendizado profundo, dois ramos da IA com características e aplicações próprias."
tags: ["aprendizado de máquina", "aprendizado profundo", "inteligência artificial", "IA", "ciência de dados", "algoritmo", "redes neurais", "engenharia de atributos", "dados não estruturados", "árvores de decisão", "regressão logística", "dados rotulados", "dados não rotulados", "recursos computacionais", "detecção de fraude", "sistemas de recomendação", "manutenção preditiva", "reconhecimento de imagens", "processamento de linguagem natural", "descoberta de medicamentos", "aplicações empresariais", "complexidade do algoritmo", "representação de dados", "regulamentações governamentais", "visão computacional", "reconhecimento facial", "robôs de conversa", "tradução de idiomas", "treinamento de modelos", "análise preditiva"]
cover: "/img/cover/A_cartoon_illustration_showcasing_a_machine_learning.webp"
coverAlt: "Ilustração em estilo de desenho animado de um algoritmo de aprendizado de máquina e uma rede neural de aprendizado profundo em uma competição amistosa."
coverCaption: ""
---

**Aprendizado de máquina e aprendizado profundo: entenda as diferenças**

Os termos aprendizado de máquina e aprendizado profundo costumam ser usados como sinônimos, mas não significam a mesma coisa. Ambos são subáreas da inteligência artificial (IA) e envolvem treinar algoritmos para fazer previsões ou tomar decisões, mas têm diferenças importantes. Este artigo apresenta as características e aplicações de cada um para ajudar você a escolher a abordagem adequada.

{{< youtube id="q6kJ71tEYqM" >}}

## Seção 1: Introdução ao aprendizado de máquina e ao aprendizado profundo

Antes de comparar os dois, vamos apresentar cada um brevemente.

### O que é aprendizado de máquina?

**Aprendizado de máquina** é um ramo da IA que permite aos computadores aprender com dados e fazer previsões ou tomar decisões sem serem programados explicitamente para cada tarefa. Ele desenvolve algoritmos capazes de aprender e melhorar automaticamente com a experiência. Esses algoritmos identificam padrões e relações nos dados e os usam para prever ou decidir sobre dados novos, que ainda não viram.

{{< youtube id="HcqpanDadyQ" >}}

### O que é aprendizado profundo?

Por sua vez, **aprendizado profundo** é uma subárea do aprendizado de máquina inspirada nas redes neurais do cérebro humano. Seus algoritmos, chamados redes neurais artificiais, processam e interpretam dados complexos aprendendo representações hierárquicas da entrada. Os modelos têm várias camadas de neurônios interconectados, capazes de aprender padrões detalhados e extrair características úteis dos dados.

{{< youtube id="6M5VXKLf4D4" >}}

______

## Seção 2: Diferenças entre aprendizado de máquina e aprendizado profundo

Agora que conhecemos os conceitos básicos, veja as principais diferenças.

### 1. Representação dos dados

No **aprendizado de máquina**, a representação dos dados é essencial. Os dados de entrada precisam ser pré-processados e convertidos em um conjunto de características relevantes que o algoritmo possa usar para prever ou decidir. A engenharia de atributos, processo de selecionar e transformar essas características, é uma etapa importante.

Já os algoritmos de **aprendizado profundo** aprendem automaticamente as características relevantes a partir dos dados brutos. Eles não exigem engenharia de atributos explícita, pois as redes neurais profundas aprendem representações hierárquicas da entrada. Por isso, são especialmente úteis para dados não estruturados, como imagens, áudio e texto.

### 2. Complexidade do algoritmo

Em termos de **complexidade do algoritmo**, os algoritmos de aprendizado de máquina costumam ser mais simples que os de aprendizado profundo. Métodos como árvores de decisão ou regressão logística têm poucos parâmetros e são relativamente fáceis de interpretar.

Os algoritmos de aprendizado profundo têm muito mais parâmetros devido às estruturas complexas de suas redes. Redes neurais profundas podem conter várias camadas ocultas, cada uma com muitos neurônios. Essa complexidade ajuda a captar padrões e relações detalhados, mas aumenta o custo computacional e dificulta a interpretação.

### 3. Quantidade de dados rotulados

**Dados rotulados** são dados que receberam manualmente o resultado correto ou um rótulo de classe. O aprendizado de máquina precisa de uma quantidade suficiente de dados rotulados para treinar modelos precisos. Os algoritmos usam esses dados para aprender padrões e relações e fazer previsões ou tomar decisões.

Os algoritmos de aprendizado profundo se beneficiam de muitos dados rotulados, mas também aprendem com **dados não rotulados**. Os modelos aprendem representações hierárquicas com dados sem rótulos e depois podem ser ajustados com uma quantidade menor de dados rotulados. Essa capacidade contribuiu para o sucesso do aprendizado profundo em áreas como visão computacional e processamento de linguagem natural.

### 4. Recursos computacionais

Outra diferença importante são os **recursos computacionais** necessários. Em geral, os algoritmos de aprendizado de máquina funcionam em hardware comum e não exigem equipamentos especializados nem computação de alto desempenho.

Os algoritmos de aprendizado profundo exigem muitos cálculos e costumam precisar de hardware potente, como unidades de processamento gráfico (GPUs) ou unidades de processamento tensorial (TPUs). Treinar modelos com grandes conjuntos de dados pode consumir bastante tempo e recursos.

______

## Seção 3: Aplicações de aprendizado de máquina e aprendizado profundo

Os dois têm muitas aplicações em vários setores. Veja alguns exemplos:

### Aplicações de aprendizado de máquina:
- **Detecção de fraude**: analisa grandes volumes de transações para encontrar padrões indicativos de atividades fraudulentas.
- **Sistemas de recomendação**: analisa preferências e histórico de usuários para sugerir produtos, filmes ou músicas de forma personalizada.
- **Manutenção preditiva**: analisa dados de sensores de máquinas para prever e evitar possíveis falhas de equipamentos.

### Aplicações de aprendizado profundo:
- **Reconhecimento de imagens**: classifica e identifica objetos em imagens, viabilizando aplicações como veículos autônomos e reconhecimento facial.
- **Processamento de linguagem natural**: processa e compreende a linguagem humana para aplicações como robôs de conversa e tradução de idiomas.
- **Descoberta de medicamentos**: analisa grandes bancos de dados de compostos químicos para prever sua eficácia no desenvolvimento de medicamentos.

### Compare dois modelos de alerta de falhas de equipamentos

Uma equipe de manutenção precisa detectar pelo menos 8 de 10 falhas e revisar no máximo 10 falsos alertas. Use uma calculadora e as contagens fictícias abaixo para escolher um modelo para testes adicionais.

1. Compare uma regressão logística baseada em resumos das medições de vibração com uma rede neural profunda baseada em sequências de amostras de vibração. Avalie os dois modelos nos mesmos 100 ciclos de operação rotulados, dos quais 10 apresentam falhas. Deixe esses ciclos fora do treinamento e do ajuste do limiar de decisão. Consulte a [orientação do scikit-learn sobre vazamento de dados](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage).
2. No exemplo, a regressão logística detecta 8 falhas e gera 6 falsos alertas. A rede neural detecta 9 falhas e gera 14 falsos alertas. Subtraia de 10 as detecções de cada modelo para verificar quantas falhas passaram despercebidas. Os resultados são 2 e 1, respectivamente.
3. Leve a regressão logística à próxima etapa de testes. Ela atende aos dois limites. A rede neural excede em 4 o limite de falsos alertas, embora detecte uma falha a mais.

Se nenhum modelo atender aos dois limites, analise as falhas não detectadas e os falsos alertas. Faça ajustes com dados separados de validação e confirme a nova escolha em um conjunto de teste inédito. As contagens são ilustrativas e servem para conferir a regra de decisão.

______

## Conclusão

Aprendizado de máquina e aprendizado profundo são ramos da IA que permitem aos computadores aprender com dados e fazer previsões ou tomar decisões. O aprendizado de máquina se concentra em algoritmos treinados com dados pré-processados, enquanto o aprendizado profundo usa redes neurais complexas para aprender diretamente dos dados brutos. Entender as diferenças ajuda empresas e pesquisadores a escolher a abordagem apropriada para cada tarefa e área.

**Referências**:
- [O que é aprendizado de máquina?](https://www.ibm.com/cloud/learn/machine-learning)
- [O que é aprendizado profundo?](https://www.ibm.com/cloud/learn/deep-learning)
- [Entenda as diferenças entre IA, aprendizado de máquina e aprendizado profundo](https://blogs.nvidia.com/blog/2016/07/29/whats-difference-artificial-intelligence-machine-learning-deep-learning-ai/)
- [Introdução ao aprendizado de máquina](https://developers.google.com/machine-learning/crash-course/ml-intro)
- [Aplicações de aprendizado profundo](https://builtin.com/artificial-intelligence/deep-learning-applications)
