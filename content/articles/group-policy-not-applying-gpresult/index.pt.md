---
title: "A Política de Grupo não é aplicada? Descubra a causa com o GPResult"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "O GPResult mostra vínculos de GPO ausentes, bloqueios do filtro de segurança e configurações de uma GPO prioritária."
genre: ["Administração do Windows", "Solução de problemas de sistemas"]
tags: ["Política de Grupo", "GPResult", "Active Directory", "Precedência de GPOs"]
cover: "/img/cover/group-policy-gpresult-diagnostics.webp"
coverAlt: "Ilustração de uma lupa sobre folhas de relatórios sobrepostas ao lado de uma estação de trabalho"
coverCaption: ""
---

Você configurou uma política de computador no Active Directory, mas a estação de trabalho continua usando a configuração antiga. Por que a Política de Grupo não é aplicada? Execute o GPResult no computador afetado e verifique três pontos, nesta ordem. **A GPO está no escopo? O computador passou pela filtragem de segurança? Qual GPO definiu a configuração?**

Ao final deste exercício, você terá seis relatórios HTML e um registro de diagnóstico que associa cada alteração ao seu resultado. Para revisar os vínculos e a herança, leia a [introdução aos Objetos de Política de Grupo](/articles/what-are-gpos-group-policy-objects/).

<!--more-->

## Prepare uma unidade organizacional de teste e gere os relatórios

Use um domínio do Active Directory fora do ambiente de produção, uma unidade organizacional (OU) chamada `GPResult-Lab` e uma estação de trabalho Windows 11 Pro ou Enterprise x64 chamada `LAB-PC01` e ingressada no domínio. Coloque a **conta do computador** diretamente na OU de teste. Use uma conta autorizada a gerenciar as GPOs de teste e seus vínculos. Você também precisa de acesso de administrador local no cliente.

No Console de Gerenciamento de Política de Grupo (GPMC), crie duas GPOs sem vínculos, chamadas `LAB-GP-Target` e `LAB-GP-Override`. Em cada uma, edite **Configuração do Computador > Políticas > Modelos Administrativos > Sistema > Exibir mensagens de status altamente detalhadas**. Defina a configuração como **Habilitado** na GPO de destino e como **Desabilitado** na segunda GPO. Mantenha a configuração do computador habilitada nas duas GPOs, preserve a filtragem de segurança padrão e não adicione filtros WMI. Antes de começar, verifique em Herança de Política de Grupo na OU de teste se há GPOs concorrentes. A Microsoft documenta a [configuração de mensagens de status detalhadas](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-admx-logon#verbosestatus).

No `LAB-PC01`, execute os comandos a seguir em um **Prompt de Comando** com privilégios elevados. Use uma nova pasta local a cada execução. Aguarde o processamento bem-sucedido da política de computador antes de salvar o relatório. Execute um comando de cada vez. Pare se a preparação da pasta ou a atualização da política falhar.

```cmd
set "GPRESULT_RUN=%USERPROFILE%\GPResult-Lab-%RANDOM%-%RANDOM%"
mkdir "%GPRESULT_RUN%" && cd /d "%GPRESULT_RUN%"
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-before.html
```

Abra o HTML e confira o nome do computador, o horário do último processamento da política e o controlador de domínio. Nos resultados do computador, procure o nome da GPO, depois a configuração da política e a **GPO vencedora** correspondente. O GPResult lê o último Conjunto de Políticas Resultante (RSoP) processado. O GPUpdate solicita um novo ciclo de processamento. Consulte as referências da Microsoft sobre os comandos [GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) e [GPUpdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate).

## Compare três pares de relatórios de antes e depois

Estes **exemplos de trechos de relatórios** mostram os resultados esperados. Gere seus próprios arquivos HTML no Windows e use as mensagens exatas dos relatórios no registro de diagnóstico.

### 1. A GPO está fora do escopo

Enquanto as duas GPOs estiverem sem vínculo, `LAB-GP-Target` não deve aparecer nem na lista de GPOs aplicadas nem na lista de GPOs negadas em `01-scope-before.html`. No GPMC, confirme que a GPO de destino não tem vínculo com `GPResult-Lab` nem com um contêiner pai ou site aplicável. Vincule a GPO de destino à OU de teste. Deixe a segunda GPO sem vínculo.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-after.html
```

| Relatório | Trecho esperado |
|--------|------------------|
| **Antes** | `LAB-GP-Target` ausente |
| **Depois** | `LAB-GP-Target` aplicada. A GPO de destino prevalece com **Habilitado**. |

### 2. A filtragem de segurança impede a aplicação da GPO

Mantenha a GPO de destino vinculada. Nas permissões em **Delegação > Avançado**, mantenha a permissão de **Leitura** para **Usuários Autenticados** e desmarque **Permitir** para **Aplicar Política de Grupo**. Deixe a caixa Negar desmarcada e confirme que o computador de teste não recebe de outra forma a permissão para aplicar a política. Atualize a política e salve o relatório de antes da alteração.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-before.html
```

Na GPO de destino, em **Escopo > Filtragem de Segurança**, adicione `LAB-PC01` como objeto de computador. Verifique se o computador agora tem as permissões **Leitura** e **Aplicar Política de Grupo**. Atualize a política e salve o relatório de depois da alteração. Se o computador não aparecer, selecione **Tipos de objeto > Computadores** na janela de seleção.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-after.html
```

| Relatório | Trecho esperado |
|--------|------------------|
| **Antes** | `LAB-GP-Target` aparece como negada pela filtragem de segurança |
| **Depois** | `LAB-GP-Target` aplicada. A GPO de destino prevalece com **Habilitado**. |

### 3. Outra GPO determina a configuração

Mantenha as permissões que funcionam na GPO de destino. Vincule `LAB-GP-Override` à mesma OU e coloque essa GPO na **posição 1 da ordem dos vínculos**. Dentro de uma OU, o vínculo com o menor número de ordem normalmente tem precedência. Consulte as [regras de processamento da Política de Grupo](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing) da Microsoft.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-before.html
```

Na guia **Objetos de Política de Grupo Vinculados** da OU, mova `LAB-GP-Target` para a posição 1 da ordem dos vínculos. Mantenha os dois vínculos habilitados. Atualize a política e salve o relatório de depois da alteração.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-after.html
```

| Relatório | Trecho esperado |
|--------|------------------|
| **Antes** | As duas GPOs foram aplicadas. A segunda GPO prevalece com **Desabilitado**. |
| **Depois** | As duas GPOs foram aplicadas. A GPO de destino prevalece com **Habilitado**. |

## Salve o registro de diagnóstico e restaure o ambiente de teste

Use este exemplo preenchido como modelo. Anexe cada par de relatórios ao chamado ou salve-o no repositório de evidências aprovado. Inclua **o horário do processamento e o controlador de domínio de cada relatório**. Restrinja o acesso aos arquivos HTML, pois eles identificam computadores, contas, grupos e configurações de política.

| Campo do registro | Exemplo do exercício |
|--------------|-------------|
| **Destino** | `LAB-PC01`, escopo de computador, OU `GPResult-Lab` |
| **Configuração esperada** | Exibir mensagens de status altamente detalhadas, **Habilitado** |
| **Escopo** | `01-scope-before.html` / `01-scope-after.html`. Vínculo adicionado à OU. A GPO de destino ficou visível e foi aplicada. |
| **Segurança** | `02-security-before.html` / `02-security-after.html`. O computador de teste recebeu as permissões de leitura e aplicação da política. A negação deixou de ocorrer. |
| **Precedência** | `03-precedence-before.html` / `03-precedence-after.html`. A GPO de destino foi movida para a posição 1 na ordem dos vínculos. A GPO de destino passou a prevalecer no lugar da segunda GPO. |

Copie estes campos para o chamado de cada arquivo HTML.

```text
Arquivo do relatório:
Horário da captura e fuso horário:
Horário do último processamento da política do computador:
Controlador de domínio:
Estado do GPO ou motivo da negação:
GPO vencedor e valor da configuração:
```

Se o relatório continuar desatualizado ou a atualização falhar, abra **Visualizador de Eventos > Logs de Aplicativos e Serviços > Microsoft > Windows > GroupPolicy > Operacional**. Localize o ciclo que falhou pelo **ActivityID**, depois confira o erro registrado e o controlador de domínio que processou a política. Após uma alteração, verifique se o cliente recebeu o novo estado da GPO e do vínculo pela replicação do domínio antes de fazer outras mudanças. Se o problema afetar uma política de usuário, colete os resultados na sessão do usuário afetado com `gpresult /scope user /h user.html`. O [guia de solução de problemas da Política de Grupo](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) da Microsoft explica como correlacionar os eventos.

Ao terminar, remova somente os dois vínculos de teste, atualize a política de computador e gere um relatório final. Verifique se as duas GPOs de teste estão ausentes e compare a configuração com o estado inicial. Guarde o par de relatórios de cada decisão para que a próxima pessoa responsável pela administração saiba o que mudou e por quê.
