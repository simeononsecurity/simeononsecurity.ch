---
title: "Estratégias de teste de software: manual ou automatizado"
date: 2023-06-03
lastmod: 2026-12-29
toc: true
draft: false
description: "Compare as vantagens e limitações dos testes manuais e automatizados para escolher uma abordagem adequada ao seu projeto."
tags: ["teste de software", "teste manual", "teste automatizado", "estratégias de teste", "desenvolvimento de software", "garantia da qualidade", "casos de teste", "cobertura de testes", "teste exploratório", "experiência do usuário", "eficiência", "reutilização", "adaptabilidade", "erro humano", "falsos positivos", "falsos negativos", "automação de testes", "teste híbrido", "otimização de recursos", "práticas de teste de software", "escolher uma estratégia de teste", "vantagens do teste manual", "limitações do teste automatizado", "combinar testes manuais e automatizados", "otimizar o processo de teste"]
cover: "/img/cover/A_colorful_illustration_of_a_human_tester_and_a_robot_tester.webp"
coverAlt: "Ilustração colorida de uma pessoa e um robô trabalhando juntos para testar aplicações de software."
coverCaption: ""
---

**Estratégias de teste de software: manual ou automatizado**

O teste de software é uma etapa essencial do ciclo de vida de desenvolvimento de software (SDLC). Os testes verificam o comportamento esperado do software, ajudam a avaliar a qualidade em relação aos requisitos e revelam defeitos. As duas estratégias principais são **testes manuais** e **testes automatizados**. Cada abordagem tem vantagens e limitações.

### Como escolher uma estratégia

| Necessidade | Prefira | Contrapartida |
| --- | --- | --- |
| Explorar um comportamento novo ou a facilidade de uso | **Testes manuais** | A repetição é mais lenta e depende mais da cobertura feita pela pessoa que testa |
| Repetir verificações estáveis em cada build | **Testes automatizados** | Exigem manutenção e avaliam pior a usabilidade subjetiva |
| Reduzir o risco de lançamento | **Ambos** | Exigem responsabilidades claras, dados de teste e triagem das falhas |

Comece com um conjunto pequeno e repetível de testes de regressão. Deixe os testes exploratórios e as verificações de usabilidade com uma pessoa. Analise os testes automatizados que falharam antes de considerar um build pronto.

{{< youtube id="SEzPFlnI7mY" >}}

## Testes manuais

{{< youtube id="AjkYTJklAa8" >}}

**Testes manuais** verificam aplicações de software sem ferramentas ou scripts automatizados. Uma pessoa executa os casos de teste e compara os resultados esperados com os obtidos. O processo consome tempo e esforço, mas oferece benefícios específicos.

### Vantagens dos testes manuais

1. **Flexibilidade e adaptação**: permitem responder rapidamente a requisitos que mudam e tomar decisões com base na experiência e no julgamento de quem testa.
2. **Testes exploratórios**: permitem explorar a aplicação em tempo real e encontrar erros inesperados e problemas de usabilidade que os testes automatizados podem não detectar.
3. **Avaliação da experiência do usuário**: permite avaliar o software pela perspectiva do usuário e identificar melhorias de usabilidade.

### Limitações dos testes manuais

1. **Tempo e recursos**: repetir casos a cada versão ou build pode exigir bastante tempo e mão de obra.
2. **Erro humano**: a pessoa pode ignorar um caso, interpretar requisitos incorretamente ou cometer um erro durante a execução. Isso pode deixar defeitos passar ou gerar falsos positivos e negativos.
3. **Cobertura limitada**: restrições de tempo e da capacidade humana dificultam uma cobertura ampla e a repetição consistente de casos complexos.

## Testes automatizados

{{< youtube id="Nd31XiSGJLw" >}}

**Testes automatizados** usam ferramentas e scripts especializados para executar casos, validar resultados e compará-los com os resultados esperados. O software controla a execução, registra dados de teste e gera relatórios. Essa abordagem oferece várias vantagens.

### Vantagens dos testes automatizados

1. **Eficiência e velocidade**: executam muitos casos rapidamente e de forma consistente. Também podem rodar à noite ou fora do horário de trabalho para acelerar o retorno.
2. **Reutilização**: os scripts podem ser usados em versões e builds diferentes, economizando tempo e mantendo as verificações consistentes.
3. **Maior cobertura**: incluem cenários complexos e repetitivos, reduzindo o risco de deixar defeitos importantes sem detecção.

### Limitações dos testes automatizados

1. **Investimento inicial alto**: exigem gastos com ferramentas, infraestrutura e profissionais qualificados. Configurar e manter estruturas de automação também consome tempo e recursos.
2. **Adaptação limitada**: os testes costumam validar funções e cenários específicos. Mudanças frequentes ou novos recursos podem exigir alterações significativas.
3. **Falsos positivos e negativos**: os testes podem apontar um defeito inexistente ou deixar de detectar um defeito real. Atualize e mantenha os scripts regularmente para reduzir essas falhas.

## Teste uma regra de frete

**Cenário de prática.** Um caixa de demonstração cobra 5 dólares de frete se o subtotal for inferior a 50 dólares. A partir de 50 dólares, o frete é grátis. Use Python 3 e uma nova pasta local. O exemplo calcula em centavos inteiros e funciona sem loja ou sistema de pagamento.

1. **Salve o exemplo** como **`test_shipping.py`**.

   ```python
   import unittest


   def shipping_cents(subtotal_cents):
       return 0 if subtotal_cents >= 5000 else 500


   class ShippingTest(unittest.TestCase):
       def test_free_shipping_boundary(self):
           for subtotal, expected in ((4999, 500), (5000, 0), (5001, 0)):
               with self.subTest(subtotal=subtotal):
                   self.assertEqual(shipping_cents(subtotal), expected)
   ```

2. **Execute o teste automatizado** na pasta com **`python3 -m unittest -v test_shipping`**. Espere um teste aprovado para três subtotais. Troque temporariamente **`>=`** por **`>`** na função e execute o teste de novo. O caso de **`5000`** centavos deve falhar. Restaure **`>=`** e confirme que o teste volta a passar. Se a falha esperada não ocorrer, confira o módulo e o arquivo editado. A [documentação de `unittest` do Python](https://docs.python.org/3/library/unittest.html) explica a execução e as asserções.

3. **Mantenha uma verificação manual da interface.** Se houver uma loja de testes, use a prévia com subtotal de 49,99 dólares e aumente para 50,00. Antes do pagamento, o frete e o total exibido devem mudar juntos. Se o teste unitário passar, mas a prévia mostrar a tarifa anterior, anote as etapas para reproduzir o problema e confira como a interface atualiza os valores. O resultado da interface é ilustrativo.

______

## Conclusão

**Os testes manuais** e **os automatizados** têm vantagens e limitações. A escolha depende dos requisitos, do orçamento, do prazo e do tipo de software.

Os testes manuais atendem bem à exploração, à avaliação da experiência do usuário e a situações que exigem adaptação e julgamento humano. Eles podem consumir mais tempo e recursos.

Os testes automatizados oferecem velocidade, reutilização e ampla cobertura. São úteis para cenários repetitivos e complexos, mas exigem investimento inicial e manutenção quando o software muda.

Combine as duas abordagens. Automatize testes de regressão estáveis e mantenha a exploração e a usabilidade com pessoas. Revise as falhas antes de liberar o software.

Ao compreender os pontos fortes e as limitações de ambas as abordagens, as organizações podem tomar decisões informadas e estabelecer práticas eficazes de teste de software alinhadas às suas necessidades específicas.
