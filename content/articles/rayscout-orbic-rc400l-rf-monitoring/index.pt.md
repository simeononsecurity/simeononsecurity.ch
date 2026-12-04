---
title: "RayScout no Orbic RC400L: monitoramento de Wi-Fi e rede celular"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Veja como o RayScout combina observações de Wi-Fi e rede celular do Orbic RC400L com alertas do EFF Rayhunter."
genre: ["Segurança sem fio", "Privacidade", "Diagnóstico de rede"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "monitoramento de Wi-Fi", "segurança celular"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "Ilustração editorial de um hotspot compacto ao lado de padrões separados de sinal Wi-Fi e celular."
coverCaption: ""
---
O RayScout transforma o Orbic RC400L em um painel local para observações de Wi-Fi e rede celular. O projeto independente em Go de AnubisDarkwatch funciona junto com o EFF Rayhunter e importa alertas selecionados do Rayhunter. O principal benefício é o contexto. Você vê o ambiente sem fio próximo e as descobertas do Rayhunter em um só lugar. Depois, abra o Rayhunter para examinar a gravação celular original. [Projeto RayScout](https://github.com/anubisdarkwatch/RayScout)

Para pesquisar apenas vigilância celular, comece pelo Rayhunter. Adicione o RayScout quando observações de Wi-Fi, exportações com localização ou sensores Bluetooth opcionais ajudarem a responder a uma pergunta específica. Este resumo trata da versão 1.0.1 do RayScout, publicada em 2 de dezembro de 2026. Os recursos descritos vêm do código-fonte marcado e da documentação do projeto. [RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## O que o RayScout observa

| Entrada | RC400L padrão | O que esperar |
| --- | --- | --- |
| Wi-Fi | Sim | Observações de pontos de acesso de 2,4 e 5 GHz, com indícios do fabricante a partir de prefixos de endereços MAC. |
| Rede celular | Sim | Informações de célula do modem e um resumo separado dos alertas do Rayhunter. |
| Bluetooth Low Energy | Adicione um sensor | O módulo complementar XIAO ESP32-S3 documentado envia observações Bluetooth ao hub. |
| GPS | Adicione uma fonte de localização | Um telefone ou módulo compatível fornece a posição para registros geográficos. |
| LoRa | Adicione hardware compatível | O relé opcional Wio-SX1262 envia alertas por rádio. |

O RayScout usa as ferramentas de varredura Wi-Fi do hotspot e consulta o modem periodicamente para obter informações de célula. A varredura de Wi-Fi pode enviar tráfego normal de sondagem. Um relé LoRa transmite quando usado para alertas. O RC400L é um hotspot LTE. O suporte do RayScout à leitura de campos celulares mais recentes não adiciona um rádio 5G ao Orbic. [Documentação do RayScout na versão](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Manual do Orbic Speed 4G](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## Por que manter o Rayhunter instalado

**O Rayhunter analisa a sinalização celular do próprio hotspot** em busca de padrões associados a simuladores de estação rádio base. **O RayScout resume achados selecionados do Rayhunter** e os coloca ao lado das próprias observações. Abra a gravação original no Rayhunter quando precisar do nome da heurística, do horário ou da captura. Uma troca de célula no RayScout e um alerta do Rayhunter são evidências diferentes. Nenhum deles identifica quem opera um transmissor próximo. [Introdução do EFF ao Rayhunter](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [Achados do EFF em implantações iniciais](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

Suponha que seu próprio ponto de acesso apareça com um segundo endereço de rádio depois que você adiciona um nó mesh. O RayScout oferece um lugar para comparar observações. Confira o inventário de rádios do roteador antes de decidir que a nova entrada é inesperada. Se o Rayhunter sinalizar um evento celular no mesmo horário, examine e registre esse evento separadamente. Um horário coincidente, por si só, não justifica relacionar os dois.

## Ler o painel e cuidar das exportações

No Wi-Fi privado do Orbic, abra **`http://192.168.1.1:8090`** para o RayScout e **`http://192.168.1.1:8080`** para o Rayhunter. Os dois usam HTTP. Trate o Wi-Fi do hotspot como limite de acesso e não exponha as interfaces em redes compartilhadas ou públicas. O servidor do RayScout também oferece configurações e ações de exportação. [Documentação do painel do RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Guia da interface web do Rayhunter](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

O RayScout oferece exportações **WiGLE CSV, GeoJSON e KML**, além de envios opcionais para terceiros. Comece com uma exportação local. Confira coordenadas e identificadores de rádio antes de compartilhar. Um registro feito perto dos seus próprios equipamentos ainda pode incluir redes próximas ou vincular as observações à sua casa ou rota de viagem. [Documentação do RayScout na versão](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

Para trabalhar **somente localmente**, deixe as credenciais de envio vazias e bloqueie o acesso à Internet antes de abrir **Live Map & Radar (mapa ao vivo e radar)**. A guia abre em Street Map (mapa de ruas) por padrão e solicita blocos de mapa externos quando há uma localização disponível. A visualização de radar RSSI funciona offline. [Código-fonte do mapa e radar do RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## Escolher o próximo passo

Comece pelo [guia de instalação do RayScout](/articles/install-rayscout-orbic-rc400l/) para iniciar um painel simulado ou adicionar o hub a um RC400L já administrado. Consulte o [laboratório de privacidade Orbic com três painéis](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) para entender o papel do DagShell e a ordem de verificação dos serviços. A [comparação de dispositivos Rayhunter](/articles/rayhunter-device-comparison-2026-complete-review/) cobre as opções de hardware. O [guia de análise de segurança do Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) trata da revisão das gravações.

**Aviso da loja.** Para adquirir um Orbic preparado, consulte o [anúncio da STS Collective com firmware selecionável](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Procure o RayScout em anúncios com opção de DagShell e confirme o firmware antes de fazer o pedido. Use **SIMEONONSECURITY** para obter até 20% de desconto em itens elegíveis.
