---
title: "Administração do Active Directory com PowerShell"
date: 2023-07-25
toc: true
draft: false
description: "Instale ou verifique o RSAT, diagnostique comandos ausentes do Active Directory e problemas de conexão com o domínio e confirme o acesso com uma consulta somente leitura."
genre:
- Tecnologia
- Windows
- PowerShell
- Active Directory
- Administração
- Scripting
- TI
- Automação
- Windows Server
- Microsoft
tags:
- módulo do active directory para PowerShell
- importar módulo active directory no PowerShell
- módulo do active directory para Windows PowerShell
- active directory PowerShell instalar
- instalar active directory PowerShell
- PowerShell instalar módulo active directory Windows 10
- instalar módulo active directory PowerShell Windows 10
- obter módulo active directory PowerShell
- administração AD
- Windows Active Directory
- cmdlets PowerShell
- recuperar informações AD
- criar objetos AD
- modificar objetos AD
- gerenciar segurança AD
- gerenciamento de usuários AD
- gerenciamento de grupos AD
- gerenciamento de UOs AD
- scripting PowerShell
- administração Windows Server
- Microsoft PowerShell
- automatizar tarefas AD
- instalação do módulo PowerShell
- guia de administração AD
- gerenciamento do Active Directory
- gerenciamento de segurança AD
- automação PowerShell
- comandos PowerShell do Active Directory
- referência de cmdlets PowerShell
cover: /img/cover/active-directory-module-powershell-installation-usage-guide.webp
coverAlt: Uma ilustração de uma tela de computador mostrando um console do PowerShell com cmdlets coloridos, cercado por representações abstratas de contas de usuário e grupos, com um fundo escuro.
coverCaption: Desbloqueie o Poder da Administração do Active Directory com PowerShell.
lastmod: 2026-12-29
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

O primeiro erro indica que o PowerShell não encontrou o comando. Verifique o módulo, o shell e a conexão com o domínio, nessa ordem. O erro de importação indica que o shell atual não encontrou um arquivo de módulo válido.

## Instalação do Módulo do Active Directory para PowerShell

Abra o Windows PowerShell 5.1 (`powershell.exe`) no computador em que usará os cmdlets. Uma lista vazia geralmente indica que falta o RSAT ou que o módulo está fora do caminho de pesquisa do shell.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10 e Windows 11 - PowerShell

Nas edições Pro ou Enterprise compatíveis do Windows 10 ou 11, verifique o estado em uma sessão elevada do Windows PowerShell. Se aparecer `NotPresent`, siga as [instruções da Microsoft para instalar o RSAT](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) para as ferramentas AD DS e AD LDS. Depois da instalação, o estado esperado é `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Execute o comando seguinte somente se o recurso estiver ausente. Em seguida, verifique o estado novamente.

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows Server

No Windows Server, verifique o recurso em uma sessão elevada do Windows PowerShell. Se necessário, siga as [instruções do RSAT para Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) para instalar o recurso de PowerShell para AD.

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Execute o comando seguinte somente se o recurso estiver ausente. Em seguida, verifique o estado novamente.

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### Sistemas Offline

Em um computador offline, use uma fonte aprovada de Recursos sob Demanda correspondente à versão do Windows ou a fonte de recursos aprovada para Windows Server.

## Importando o Módulo do Active Directory no PowerShell

Importe o módulo e verifique o comando no mesmo shell. A saída deve mostrar `Get-ADDomain` com origem `ActiveDirectory`. A importação não exige privilégios de administrador local.

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

Se funcionar no Windows PowerShell 5.1 e falhar no PowerShell 7 (`pwsh.exe`), consulte a [tabela de compatibilidade de módulos da Microsoft](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility) para sua versão do Windows e do RSAT. Use a sessão 5.1 até resolver a diferença no shell ou no caminho do módulo.

## Verifique a conexão com o controlador de domínio

Se o comando existir, mas não encontrar um servidor padrão com Active Directory Web Services (ADWS), verifique a rede corporativa ou VPN, o DNS do AD e a porta TCP 9389 de um controlador conhecido. Substitua o nome de host de exemplo. `TcpTestSucceeded : True` confirma a conexão TCP. A consulta também exige credenciais válidas e acesso de leitura.

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## Usando o Módulo do Active Directory para PowerShell

Use uma conta de domínio com as permissões necessárias. A referência da Microsoft também explica a criação e alteração de objetos e a associação a grupos.

### Recuperando Informações do Active Directory

Para gerenciar efetivamente um ambiente Active Directory (AD), você precisa recuperar informações sobre vários objetos do AD, como usuários, grupos e unidades organizacionais (UOs). O PowerShell fornece cmdlets poderosos que simplificam o processo de recuperação.

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps): Este cmdlet permite recuperar informações detalhadas sobre usuários do AD. Você pode obter atributos como nome de usuário, nome para exibição, endereço de e-mail e mais. Por exemplo, para recuperar todos os usuários cujos nomes de usuário começam com "johndoe", você pode executar o seguinte comando:

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  Este comando retornará uma lista de objetos de usuário que correspondem ao filtro especificado.

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps): Com o cmdlet Get-ADGroup, você pode buscar informações sobre grupos do AD. Ele fornece acesso a detalhes como nome do grupo, membros, descrição e mais. Por exemplo, para recuperar todos os grupos de segurança no ambiente AD, você pode executar o seguinte comando:

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  Isso fornecerá uma lista de grupos de segurança no Active Directory.

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps): O cmdlet Get-ADOrganizationalUnit é usado para recuperar informações sobre UOs do AD. Ele permite acessar propriedades como nome da UO, descrição, UO pai e mais. Para buscar todas as UOs no domínio, você pode usar o seguinte comando:

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  Executar este comando exibirá uma lista de todas as UOs no Active Directory.

Usando esses cmdlets poderosos, você pode facilmente recuperar informações específicas sobre usuários, grupos e UOs do AD, permitindo uma administração e gerenciamento eficientes do seu ambiente Active Directory.


Esses cmdlets permitem recuperar atributos específicos, filtrar resultados e realizar consultas avançadas para obter as informações desejadas.

## Referências

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## Confirme o acesso com uma consulta somente leitura

Execute [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) com uma conta autorizada a ler o domínio. Substitua `example.com` pelo nome DNS do domínio e `dc01.example.com` pelo nome do controlador de domínio. Os dois valores de saída corresponderão ao seu domínio. A consulta verifica o acesso ao diretório no próprio domínio.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
