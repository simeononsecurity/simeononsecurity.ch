---
title: "使用 PowerShell 掌握 Active Directory 管理：安装和使用指南"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "安装或检查 RSAT，排查 Active Directory 命令缺失和域连接问题，再用只读 PowerShell 查询确认访问权限。"
genre: ["技术", "视窗", "PowerShell", "活动目录", "行政部门", "脚本", "信息技术", "自动化", "Windows 服务器", "微软"]
tags: ["PowerShell 的活动目录模块", "在 PowerShell 中导入活动目录模块", "Windows PowerShell 的活动目录模块", "活动目录 PowerShell 安装", "安装活动目录 PowerShell", "PowerShell 安装活动目录模块 Windows 10", "安装活动目录 PowerShell 模块 Windows 10", "获取活动目录 PowerShell 模块", "AD 管理", "Windows 活动目录", "PowerShell cmdlets", "检索 AD 信息", "创建 AD 对象", "修改 AD 对象", "管理 AD 安全", "AD 用户管理", "AD 组管理", "AD OR 管理", "PowerShell 脚本", "Windows 服务器管理", "微软 PowerShell", "自动执行 AD 任务", "安装 PowerShell 模块", "AD 管理指南", "活动目录管理", "AD 安全管理", "PowerShell 自动化", "活动目录 PowerShell 命令", "PowerShell cmdlet 参考"]
cover: "/img/cover/An_image_depicting_a_network_of_interconnected.webp"
coverAlt: "该图片描绘了一个由相互连接的服务器和用户图标组成的网络，象征着 Active Directory 管理和自动化。"
coverCaption: "用 PowerShell 释放 Active Directory 管理的威力。"
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

第一条错误 表示 PowerShell 找不到命令。依次检查模块、Shell 和域连接。 导入错误表示当前 Shell 未找到有效的模块文件。

## PowerShell Active Directory 模块的安装

在需要运行 cmdlet 的计算机上打开 Windows PowerShell 5.1（`powershell.exe`）。若列表为空，通常是未安装 RSAT 组件，或模块不在当前 Shell 的搜索路径中。

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10 和 Windows 11 - PowerShell

在受支持的 Windows 10 或 11 专业版或企业版上，以管理员身份打开 Windows PowerShell 并检查功能状态。若显示 `NotPresent`，请按照 [Microsoft 的 RSAT 安装步骤](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools)安装 AD DS 和 AD LDS 工具。安装后应显示 `Installed`。

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

仅在功能缺失时运行以下命令，之后重新检查状态。

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows 服务器

在 Windows Server 上，以管理员身份打开 Windows PowerShell 并检查功能状态。如需安装 AD PowerShell 功能，请参阅 [Windows Server 的 RSAT 安装说明](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools)。

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

仅在功能缺失时运行以下命令，之后重新检查状态。

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### 离线系统

对于离线计算机，请使用与 Windows 版本相符且经过批准的按需功能源，或使用经过批准的 Windows Server 功能源。

## 在 PowerShell 中导入 Active Directory 模块

在同一个 Shell 中导入模块并检查命令。结果应包含 `Get-ADDomain`，其来源为 `ActiveDirectory`。导入无需本地管理员权限。

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

如果 Windows PowerShell 5.1 可以导入而 PowerShell 7（`pwsh.exe`）失败，请参照 [Microsoft 模块兼容性表](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility)核对 Windows 和 RSAT 版本。在解决 Shell 或模块路径差异前，使用已验证可用的 5.1 会话。

## 检查与域控制器的连接

如果命令存在，但找不到运行 Active Directory Web Services（ADWS）的默认服务器，请检查企业网络或 VPN、AD DNS，以及已知域控制器的 TCP 9389 端口。用管理的域控制器名称替换示例主机名。`TcpTestSucceeded : True` 表示 TCP 连接成功。查询还需要有效凭据和读取权限。

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## 使用 PowerShell 的 Active Directory 模块

使用具备所需权限的域帐户。下文的 Microsoft 模块参考也介绍如何创建和修改对象及管理组成员身份。

### 检索活动目录信息

要有效管理 Active Directory (AD) 环境，检索有关各种 AD 对象（如用户、组和组织单位 (OU)）的信息至关重要。PowerShell 提供了功能强大的 cmdlet，可简化检索过程。

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps)通过此 cmdlet，您可以检索 AD 用户的详细信息。您可以获取用户名、显示名、电子邮件地址等属性。例如，要检索用户名以 "johndoe "开头的所有用户，可以运行以下命令：

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  该命令将返回与指定过滤器匹配的用户对象列表。

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps)使用 Get-ADGroup cmdlet 可以获取有关 AD 组的信息。它提供了对组名称、成员、描述等详细信息的访问。例如，要检索 AD 环境中的所有安全组，可以执行以下命令：

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  这将提供 Active Directory 中的安全组列表。

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps)Get-ADOrganizationalUnit cmdlet 用于检索有关 AD OU 的信息。它允许你访问 OU 名称、描述、父 OU 等属性。要获取域中的所有 OU，可以使用以下命令：

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  运行此命令将显示 Active Directory 中所有 OU 的列表。

通过使用这些功能强大的 cmdlet，您可以轻松检索有关 AD 用户、组和 OU 的特定信息，从而实现 Active Directory 环境的高效管理。


通过这些 cmdlet，您可以检索特定属性、过滤结果并执行高级查询，以获取所需的信息。

## 参考文献

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## 用一条只读查询确认访问权限

使用有权读取域的帐户运行 [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain)。将 `example.com` 替换为域的 DNS 名称，将 `dc01.example.com` 替换为域控制器名称。输出中的两个示例值会对应实际域。 此查询通过域本身验证目录访问。

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
