---
title: "CompTIA Network+ N10-009: Diagnóstico de rede e escopo da mudança"
date: 2023-07-27
lastmod: 2027-01-01
toc: true
draft: false
description: "Teste uma hipótese, limite o reparo e verifique o serviço para usuários afetados e não afetados."
genre: ["CompTIA Network+", "N10-009", "Redes de computadores", "Curso de certificação"]
tags: ["CompTIA Network+", "N10-009", "Método de diagnóstico", "Laboratório de redes", "Diagnóstico de redes", "Preparação para a prova"]
cover: "/img/cover/An_illustration_depicting_a_network_engineer_u.webp"
coverAlt: "Ilustração de um engenheiro de redes examinando conexões com uma lupa."
coverCaption: "Diagnóstico de problemas de rede e verificação do serviço"
---

[Volte ao curso Network+](/network-plus-start)

## Introdução

Quando um serviço de rede para de responder ou fica lento, determine o alcance do problema e teste as causas possíveis. O **diagnóstico de rede** ajuda a **identificar** e **resolver** a falha. Esta lição apresenta o **método**, as ferramentas e as verificações.

______

## Identifique o problema

Para **identificar o problema**, **colete informações**, **converse com os usuários** e **determine os sintomas**. Pergunte quando o problema começou e em quais dispositivos ocorre. Delimite as pessoas e serviços afetados antes de testar.

Registre os dispositivos, a configuração e as mensagens de erro. Uma **documentação organizada** facilita a **colaboração** com os colegas e o suporte externo.

______

## Formule uma hipótese sobre a causa provável

Com os dados reunidos, **formule uma hipótese sobre a causa provável**. Considere mais de uma abordagem e use o **modelo OSI** para localizar o problema.

O **modelo OSI (interconexão de sistemas abertos)** divide a comunicação entre dispositivos em **sete camadas: física, enlace de dados, rede, transporte, sessão, apresentação e aplicação**. Compare os sintomas com as camadas que poderiam explicá-los.

Quando a Internet não responde, examine endereçamento e roteamento como causas possíveis na **camada de rede**. Use o modelo para orientar o próximo teste.

______

## Teste a hipótese para determinar a causa

**Teste a hipótese** de forma que o resultado ajude a **confirmar ou reconsiderar** a causa. Anote o resultado esperado antes de começar.

Algumas **ferramentas de diagnóstico de redes** são **ping**, **traceroute**, **analisadores de rede** e **verificadores de portas**. Use as ferramentas dentro do escopo autorizado para testar a conectividade, analisar o tráfego e observar resultados anormais.

**Registre as descobertas** e atualize a hipótese quando as evidências mudarem. Uma **base de conhecimento** com testes reproduzíveis ajuda a **resolver incidentes semelhantes mais rápido**.

______

## Estabeleça um plano de ação

Com a causa confirmada, **estabeleça um plano de ação** com os passos e recursos necessários. Avalie os **efeitos possíveis** para a rede e os usuários.

A solução pode exigir uma mudança de configuração, troca de hardware ou atualização. Siga as **boas práticas**, as **regras aplicáveis** e os **padrões do setor**. Aplique **PCI DSS** aos sistemas de pagamento dentro do escopo e as obrigações de **HIPAA** ou **GDPR** pertinentes aos dados tratados. Registre os controles e verifique-os depois da mudança. [Requisitos do PCI DSS](https://www.pcisecuritystandards.org/standards/pci-dss/) · [Regra de segurança da HIPAA](https://www.hhs.gov/hipaa/for-professionals/security/index.html) · [Artigo 32 do GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32016R0679)

### Planeje um reparo de escopo limitado e sua reversão {#plan-a-scoped-repair}

O registro aprovado do laboratório mostra que um escopo DHCP entrega o resolvedor DNS incorreto. Um escopo vizinho no mesmo servidor ainda entrega o resolvedor aprovado. A equipe de suporte tem autorização para corrigir o escopo afetado. Quais usuários podem ser afetados por uma alteração em todo o servidor? Qual evidência exigiria a reversão?

Registre o valor anterior da opção e o escopo afetado. Altere apenas esse escopo. Confira uma nova concessão, a resolução de nomes e a tarefa original do usuário. Repita o teste de serviço a partir do escopo não afetado. Se o serviço piorar ali, pare e siga a reversão aprovada. Registre os dois resultados antes de encerrar o chamado.

______

## Aplique a solução ou encaminhe o chamado

**Aplique a solução** combinada e confirme se o funcionamento esperado voltou.

**Acompanhe o progresso** da mudança. Se o primeiro reparo falhar, surgir outro problema ou a ação exceder sua autorização, **encaminhe o caso** ao engenheiro de redes, ao responsável pelo serviço ou ao suporte do fornecedor.

______

## Verifique o funcionamento do sistema

Depois de aplicar a solução, **verifique o funcionamento completo do sistema**. Teste a conectividade, procure erros restantes e avalie o desempenho do serviço afetado.

Aplique **medidas preventivas**. **Atualize a documentação**, **configure o monitoramento** ou **oriente os usuários** sobre as verificações que cabem a eles.

______

## Documente descobertas, ações, resultados e lições aprendidas

**Documente** os sintomas, as evidências, as ações, os resultados e as lições. O registro serve como **referência** e contribui para a **melhoria contínua** do serviço.

Uma **base de conhecimento** com incidentes e soluções evita repetir trabalho. A documentação também facilita o **compartilhamento de conhecimento** na equipe.

______

## Revisão do método

Uma sequência de verificações ajuda a reduzir a interrupção e confirmar a recuperação do serviço.

Colete dados, formule e teste hipóteses, planeje a alteração, implemente-a, verifique o serviço e documente o resultado.

## Escolha por onde começar o teste (objetivo 5.1)

PC-A não abre um site de SRV1. Pergunte o que mudou, confirme o sintoma e examine causas simples como um cabo solto ou um nome digitado errado. Abra registros separados para falhas independentes, pois um reparo pode esconder outro problema.

| Abordagem | Primeira verificação | O que orienta a próxima verificação? |
|---|---|---|
| **De baixo para cima** | Examine o estado do enlace e o cabeamento. | Se houver enlace, verifique a VLAN de acesso e a configuração IP. |
| **De cima para baixo** | Leia o erro da aplicação e compare o nome solicitado com o esperado. | Erro de resolução de nome direciona a investigação ao resolvedor e ao acesso ao DNS. |
| **Dividir o problema** | Teste por endereço IP um serviço que aceite a solicitação direta. | Se funcionar, verifique a resolução de nomes e a aplicação. Se falhar, verifique gateway, rota e filtros. |

Há várias causas possíveis para um ping sem resposta. Confirme se o destino normalmente responde a ICMP antes de atribuir o silêncio a um caminho interrompido.

### Decida quando encaminhar o chamado (objetivo 5.1)

Dois usuários ligam depois de mudar de mesa. Um informa que o indicador de enlace está apagado. O outro acessa a aplicação por endereço, mas recebe um erro ao tentar usar o nome. Abra registros separados e reproduza cada sintoma no laboratório autorizado quando for possível.

No primeiro, um cabo testado restaura o enlace e o usuário conclui uma transação. Registre a troca, identifique o cabo com defeito e atualize o inventário de cabeamento. No segundo, o resolvedor configurado responde com um valor inesperado. Encaminhe ao responsável pelo DNS se você não tiver autorização para alterar a zona. Inclua consulta, registro esperado, resposta observada, horário e impacto. Mantenha esse chamado aberto até o usuário concluir a tarefa original pelo nome.

## Próximos passos

Continue com [Diagnóstico de problemas de conectividade por cabo (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) ou volte ao [curso Network+](/network-plus-start/).

## Laboratório progressivo, etapa 27: método de diagnóstico

Amplie a [topologia compartilhada do curso](/network-plus-start/#laboratório-progressivo-n10-009) em uma cópia isolada do simulador. Salve a situação inicial como `27-before`.

**Monte e verifique:** Crie um diagrama, uma configuração, uma captura, um registro, um chamado ou um relatório de teste que cubra escopo, segurança, estado inicial, hipóteses, testes, aprovação, reversão, verificação, confirmação do usuário, encaminhamento e documentação. Vincule cada decisão a R1, R2, SW1, SW2, AP1, SRV1 ou a um dispositivo final. Registre o resultado esperado e o observado.

### Introdução da falha e recuperação

Use uma falha escolhida por um colega. Teste primeiro uma hipótese errada, corrija a causa que as evidências sustentam e restaure a situação inicial.

### Entrega e critério de aprovação

Entregue **`27-network-troubleshooting-methodology.md`** com objetivo, nós afetados, risco, reversão, evidências do estado inicial, da falha e da recuperação e confirmação da limpeza.

**Aprovado:** O registro cobre todos os itens, sustenta o diagnóstico, comprova a recuperação do serviço e confirma a limpeza.

[Etapa anterior](/network-plus/network-plus-course-network-software-tools-commands/) | [Etapa seguinte (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/)

### Procedimento repetível e início de chamado preenchido

Crie uma falha fixa no laboratório configurando o gateway de PC-A como `10.10.10.254`. Compare com o valor inicial. Se o teste por endereço direto falhar, investigue o caminho de rede antes do DNS. Exemplo de registro: `scope PC-A beyond local subnet, safety no production access, baseline gateway 10.10.10.1, direct-IP test failed, observed gateway 10.10.10.254, gateway mismatch supported by ipconfig`. Corrija o gateway, verifique SRV1 e a interface de loopback de R2, anote a confirmação do usuário e restaure o arquivo inicial.

### Decida se o chamado pode ser fechado (objetivo 5.1)

Use os resultados fornecidos de uma filial simulada. SRV1 serve `portal.lab.example` e responde normalmente a ICMP. Depois que o gateway de PC-A voltar a `10.10.10.1`, PC-A alcança SRV1 em `10.10.30.10` e a interface de loopback de R2 em `198.51.100.1`. O usuário ainda recebe um erro de resolução de nome. Registre a recuperação da conectividade IP e mantenha o chamado aberto. Compare o servidor DNS configurado e o registro esperado com a resposta recebida. Encaminhe ao responsável pelo DNS se a correção exceder sua autorização.

O responsável pelo DNS corrige o registro de teste. PC-A resolve o nome para SRV1 e o usuário conclui a tarefa original. Registre resultado e horário do teste por endereço, a resposta de nome corrigida, o resultado da aplicação e a confirmação do usuário. Atualize as notas da situação inicial ou o alerta sobre divergência do gateway. Feche o chamado depois de guardar as evidências da recuperação e da limpeza.

### Referências principais

- [Objetivos do exame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objetivos vigentes do N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
