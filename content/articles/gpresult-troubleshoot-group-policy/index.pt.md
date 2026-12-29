---
title: "GPResult: diagnostique uma Política de Grupo ausente no Windows"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Use o GPResult para achar GPOs do Windows ausentes ou negados e identificar qual GPO definiu uma configuração."
genre: ["Administração do Windows", "Active Directory"]
tags: ["GPResult", "Política de Grupo", "Solução de problemas"]
cover: "/img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp"
coverAlt: "Engrenagens interligadas sobre fundo escuro."
coverCaption: ""
---

Por que uma configuração do Windows não chegou ao usuário ou computador de destino? O **GPResult** mostra o **Conjunto de Políticas Resultante (RSoP)** para uma conta ou um dispositivo específico. Use o relatório HTML para saber se um Objeto de Política de Grupo (GPO) está ausente, foi negado ou foi aplicado com outra política prevalecendo para a mesma configuração.

- **Onde executar.** Use o Prompt de Comando no dispositivo afetado com Windows 11 ou Windows Server, ingressado em um domínio do Active Directory.
- **O que você precisa.** Identifique o GPO e a configuração esperados. Use a sessão do usuário afetado para a política de usuário e um prompt com privilégios elevados para a política de computador.
- **Tempo e dificuldade.** Reserve cerca de 5–10 minutos para obter e ler o primeiro relatório. A leitura não exige alterações na política de domínio.

## Gere o relatório no computador afetado

Na sessão do usuário afetado, execute o primeiro comando para consultar a política de usuário. Para a política de computador, execute o segundo comando em um Prompt de Comando com privilégios elevados no mesmo dispositivo.

```bat
gpresult /scope user /h "%TEMP%\gp-user.html"
gpresult /scope computer /h "%TEMP%\gp-computer.html"
```

Abra o arquivo na pasta temporária da conta que executou o comando. Se o arquivo já existir, escolha um nome diferente para preservar o relatório anterior. Confira o usuário ou computador indicado no relatório e o horário do processamento antes de comparar os resultados. Para obter um resumo em texto, use `gpresult /scope user /r` ou `gpresult /scope computer /r` no mesmo escopo. A [referência do comando GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) lista as opções do relatório e os detalhes de cada plataforma.

No Windows ARM64, use `"%SystemRoot%\SysWOW64\gpresult.exe"` no lugar de `gpresult` com os mesmos argumentos. Se o [Windows Server Core](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/agpm-gpresult-not-working) rejeitar `/h`, use o resumo `/r` e confira o log de eventos conforme as instruções abaixo.

## Interprete o resultado e escolha o que verificar

| O que o relatório mostra | O que verificar |
| --- | --- |
| O GPO aparece entre as políticas negadas ou filtradas | Leia o motivo. Verifique o filtro de segurança, o filtro WMI ou se a seção correspondente do GPO está desabilitada. |
| O GPO não aparece em nenhuma das duas listas | Verifique a unidade organizacional (OU) da conta, os vínculos habilitados, a herança e os eventos de processamento da Política de Grupo. |
| O GPO foi aplicado, mas a configuração é diferente | Localize a configuração no relatório e verifique qual GPO a definiu. Compare a ordem de precedência no Console de Gerenciamento de Política de Grupo (GPMC). |

**Exemplo.** Ana entra em `PC-01` e espera que `Pilot-User` remova o comando Executar do menu Iniciar. O relatório de usuário mostra que o filtro de segurança negou `Pilot-User`. No GPMC, verifique se a conta pertence ao grupo piloto previsto e confira as permissões **Leitura** e **Aplicar Política de Grupo** do GPO. Após uma correção autorizada, saia da sessão, entre de novo e gere um novo relatório. Confirme se o GPO foi aplicado e definiu a configuração esperada. O exemplo ilustra o resultado a procurar no relatório.

Para políticas de usuário, confira também se a [conta do computador afetado tem permissão de leitura](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/cannot-apply-user-gpo-when-computer-objects-dont-have-read-permissions) para recuperar o GPO.

## Quando o GPResult não explica o problema

No computador afetado, abra o log **Operacional** da Política de Grupo no Visualizador de Eventos. Use o **ActivityID** para associar os eventos à ocorrência mais recente de falha no processamento. Siga o [guia da Microsoft para solucionar problemas de Política de Grupo](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) para rastrear esses eventos. Mantenha os relatórios dentro da sua organização. Eles podem conter nomes de contas, nomes de dispositivos e configurações de política.

Se o relatório indicar uma conta ou um vínculo incorreto, confira [como os GPOs do Windows se aplicam a usuários e computadores](/articles/what-are-gpos-group-policy-objects/) antes de alterar o escopo.
