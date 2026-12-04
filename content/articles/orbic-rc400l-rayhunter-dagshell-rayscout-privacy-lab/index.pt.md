---
title: "Laboratório de privacidade Orbic RC400L com Rayhunter, DagShell e RayScout"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Configure um laboratório de privacidade com Orbic RC400L e teste os painéis locais do Rayhunter, DagShell e RayScout."
genre: ["Segurança sem fio", "Privacidade", "Diagnóstico de rede"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "laboratório de privacidade"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "Ilustração editorial de um hotspot compacto no centro de três painéis distintos."
coverCaption: ""
---

Um Orbic RC400L reúne três funções em um hotspot LTE de bolso. **EFF Rayhunter** sinaliza atividade celular incomum. **DagShell** mostra as interfaces, rotas e o estado da conexão do hotspot. **RayScout** acrescenta observações de Wi-Fi e da célula servidora e resume os alertas do Rayhunter. Em uma bancada privada de testes de intrusão, as três visualizações ajudam a documentar seu próprio equipamento e identificar qual camada gerou uma descoberta.

Comece com uma unidade preparada ou um acesso autorizado já existente. Verifique um serviço por vez e registre o que funciona após uma reinicialização. O mantenedor do RayScout documenta o uso simultâneo com Rayhunter e, opcionalmente, DagShell. A configuração com os três projetos descrita aqui foi conferida com a documentação e o código-fonte deles. O desempenho e a estabilidade em uma única unidade ainda precisam de um teste de hardware. [Documentação do RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## Três ferramentas e três painéis locais

Conecte-se à rede Wi-Fi privada do Orbic e digite o endereço completo, incluindo esquema e porta. Os endereços abaixo pressupõem o gateway padrão do hotspot e a porta padrão de cada serviço.

| Ferramenta | Painel | Uso |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | Inicie ou consulte uma gravação celular, inspecione as heurísticas e baixe uma captura. |
| DagShell | `https://192.168.1.1:8443/` | Confira o tempo de atividade, as interfaces do hotspot, rotas e conexões ativas. |
| RayScout | `http://192.168.1.1:8090` | Veja observações de Wi-Fi e da célula servidora, o estado do Rayhunter e exporte uma sessão local. |

Rayhunter e RayScout servem os painéis por HTTP. DagShell usa HTTPS com um certificado local. Um aviso do navegador indica que ele não estabeleceu confiança no certificado. Confira o certificado ou a autoridade certificadora que o assinou no registro de provisionamento antes de confiar no painel. Mantenha as interfaces administrativas em um enlace privado de gerenciamento. [Documentação da interface web do EFF](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Acesso ao painel DagShell](https://github.com/dagnazty/DagShell#accessing) · [Acesso ao painel RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Inicie um serviço por vez

1. **Comece pelo Rayhunter.** Confira se a etiqueta do hardware informa RC400L. Insira um SIM compatível para monitoramento celular. Segundo o EFF, o Rayhunter não exige um plano de serviço pago. O uso normal do hotspot para Internet segue requisitos separados da operadora. Abra o Rayhunter e confira se há uma gravação com horário plausível. Salve uma pequena captura de referência. [FAQ do EFF sobre Rayhunter](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [Suporte da Verizon para Orbic](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **Verifique o DagShell em uma unidade preparada ou já administrada.** Abra o painel HTTPS, confira o tempo de atividade e compare as visualizações de IP e roteamento com a configuração conhecida da bancada. Consulte as anotações de provisionamento para ver a compilação instalada e o certificado. Restrinja o exercício a diagnósticos somente de leitura. [Documentação do projeto DagShell](https://dagnazty.github.io/DagShell/) · [Guia DagShell e Rayhunter](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#recursos-complementares)
3. **Adicione o RayScout pelo acesso administrativo USB autorizado já existente.** Use o [guia de instalação do RayScout](/articles/install-rayscout-orbic-rc400l/) para o hub ARMv7 e um painel acessível apenas por USB. Essa configuração abre em `http://127.0.0.1:8090` no computador conectado. Um serviço RayScout comum vinculado ao Wi-Fi usa o endereço da tabela. Leia [a visão geral do RayScout](/articles/rayscout-orbic-rc400l-rf-monitoring/) antes de adicionar um sensor Bluetooth ou uma fonte GPS.
4. **Reinicie e repita as verificações.** Confira a página administrativa original, a gravação do Rayhunter e o estado do DagShell. Reinicie o RayScout manualmente se usou o guia somente USB. Um painel acessível comprova que o serviço web responde. Um horário de gravação mais recente, o estado de rede atualizado e novas observações verificam os três caminhos de dados.

**Mantenha claro o escopo da instalação.** Os fluxos documentados pelos projetos usam caminhos de acesso privilegiado ao Orbic. Uma unidade pré-configurada com Rayhunter e DagShell serve de referência para os dois primeiros painéis. O procedimento USB do RayScout pressupõe acesso administrativo USB já disponível. Se sua unidade não tiver esse acesso, comece pela demonstração simulada.

## Verifique os serviços com uma carga pequena

Use seu próprio ponto de acesso e uma topologia de rede conhecida. No RayScout, procure uma observação recente desse ponto. No DagShell, confira a rota e o estado do hotspot. No Rayhunter, anote o horário da gravação ativa e os avisos heurísticos identificados. Compare os resultados com a configuração conhecida sem alterar ajustes durante o teste.

**Portas diferentes não isolam os rádios.** O RayScout consulta interfaces AT do modem e lê o Rayhunter por sua interface HTTP local. Algumas interfaces do modem se sobrepõem às do DagShell. Se os resultados pararem ou ficarem inconsistentes, interrompa as consultas extras ao modem e verifique o Rayhunter sozinho novamente. Compare após cada alteração e registre versões e sintomas. [Coletor celular do RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [Configuração do dispositivo DagShell](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

Se os três painéis falharem, abra novamente a página administrativa original do Orbic em `http://192.168.1.1` e confira o Wi-Fi e o gateway. Se apenas um falhar, confira esquema e porta e depois verifique se o serviço está em execução. [Instruções administrativas padrão da Verizon](https://www.verizon.com/support/knowledge-base-232789/)

Use o [FAQ de compatibilidade de dispositivos Rayhunter](/articles/how-to-flash-rayhunter-devices-complete-guide/#perguntas-sobre-dispositivos-e-compatibilidade) para identificar um hotspot, o [guia de solução de problemas do Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) para falhas de gravação e o [guia de análise de segurança do Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) para interpretar descobertas. Um alerta é uma pista para investigar. Uma execução sem alertas não descarta vigilância. [Descobertas do EFF nas primeiras implantações](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## Peça uma configuração de referência preparada, se precisar

A STS Collective oferece três opções relevantes para pedir um Orbic. Escolha RayScout quando houver uma opção DagShell e confirme o firmware, a etiqueta do hardware e os acessórios incluídos antes do pedido. Use **SIMEONONSECURITY** para obter até 20% de desconto em itens elegíveis.

- [Orbic RC400L preparado com Rayhunter e DagShell](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [Orbic com escolha de condição e firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [Orbic RC400L de caixa aberta com opções de firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

Monte uma configuração de referência em torno da primeira pergunta que deseja responder. Use Rayhunter para sinalização celular, DagShell para a configuração do hotspot e RayScout para observar redes sem fio próximas. Mantenha gravações e dados de localização em armazenamento local até conferir o conteúdo.
