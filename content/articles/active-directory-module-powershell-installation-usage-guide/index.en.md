---
title: "Active Directory Administration with PowerShell"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Install or verify RSAT, diagnose missing Active Directory commands and domain connectivity, and confirm access with a read-only PowerShell query."
genre: ["Technology", "Windows", "PowerShell", "Active Directory", "Administration", "Scripting", "IT", "Automation", "Windows Server", "Microsoft"]
tags: ["active directory module for PowerShell", "import module active directory in PowerShell", "active directory module for Windows PowerShell", "active directory PowerShell install", "install active directory PowerShell", "PowerShell install active directory module Windows 10", "install active directory PowerShell module Windows 10", "get active directory PowerShell module", "AD administration", "Windows Active Directory", "PowerShell cmdlets", "retrieve AD information", "create AD objects", "modify AD objects", "manage AD security", "AD user management", "AD group management", "AD OU management", "PowerShell scripting", "Windows Server administration", "Microsoft PowerShell", "automate AD tasks", "PowerShell module installation", "AD administration guide", "Active Directory management", "AD security management", "PowerShell automation", "Active Directory PowerShell commands", "PowerShell cmdlet reference"]
cover: "/img/cover/active-directory-module-powershell-installation-usage-guide.webp"
coverAlt: "An illustration of a computer screen showing a PowerShell console with colorful cmdlets, surrounded by abstract representations of user accounts and groups, set against a dark background."
coverCaption: "Unlock the Power of Active Directory Administration with PowerShell."
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

The first error means PowerShell could not find the command. Check the module, then the shell, then the connection to the domain. The import error indicates the current shell did not find a valid module file.

## Installation of the Active Directory Module for PowerShell

Start with Windows PowerShell 5.1 (`powershell.exe`). Run this on the computer where you need the cmdlets. An empty module listing usually means the RSAT component is missing or outside this shell's module path.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10 and Windows 11 - PowerShell

On supported Windows 10 and 11 Pro or Enterprise systems, check the feature state from an elevated Windows PowerShell session. If the state is `NotPresent`, follow [Microsoft's RSAT installation steps](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) for AD DS and AD LDS Tools. Expect `Installed` after setup.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Run the following command only if the feature is missing, then repeat the state check.

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows Server

On Windows Server, check the feature from an elevated Windows PowerShell session. If needed, use the [Windows Server RSAT instructions](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) to install the AD PowerShell feature.

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Run the following command only if the feature is missing, then repeat the state check.

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### Offline Systems

For an offline host, use an approved Features on Demand source matching the Windows release, or the approved feature source for Windows Server.

## Importing the Active Directory Module in PowerShell

Import the module and check the command in the same shell. Expect a command named `Get-ADDomain` with source `ActiveDirectory`. A successful import does not require local administrator rights.

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

If this works in Windows PowerShell 5.1 but fails in PowerShell 7 (`pwsh.exe`), check [Microsoft's module compatibility table](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility) for your Windows version and RSAT tools. Use the working 5.1 session while you resolve the shell or module-path difference.

## Check connectivity to the domain controller

If the command exists but reports that no default server running Active Directory Web Services (ADWS) was found, check the corporate network or VPN, AD DNS, and TCP 9389 to a known domain controller. Replace the example hostname with a controller you administer. `TcpTestSucceeded : True` confirms TCP connectivity. A query still needs valid credentials and read access.

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## Using the Active Directory Module for PowerShell

Use domain credentials with the access each operation requires. The Microsoft module reference below also covers object creation, changes, and group membership.

### Retrieving Active Directory Information

To effectively manage an Active Directory (AD) environment, you need to retrieve information about various AD objects, such as users, groups, and organizational units (OUs). PowerShell provides powerful cmdlets that simplify the retrieval process.

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps): This cmdlet allows you to retrieve detailed information about AD users. You can obtain attributes like username, display name, email address, and more. For example, to retrieve all users whose usernames start with "johndoe," you can run the following command:

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  This command will return a list of user objects that match the specified filter.

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps): With the Get-ADGroup cmdlet, you can fetch information about AD groups. It provides access to details such as group name, members, description, and more. For instance, to retrieve all security groups in the AD environment, you can execute the following command:

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  This will provide a list of security groups in the Active Directory.

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps): The Get-ADOrganizationalUnit cmdlet is used to retrieve information about AD OUs. It allows you to access properties like OU name, description, parent OU, and more. To fetch all OUs in the domain, you can use the following command:

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  Running this command will display a list of all OUs in the Active Directory.

By using these powerful cmdlets, you can easily retrieve specific information about AD users, groups, and OUs, enabling efficient administration and management of your Active Directory environment.


These cmdlets allow you to retrieve specific attributes, filter results, and perform advanced queries to fetch the desired information.

## References

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## Confirm access with one read-only query

Run [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) with an account allowed to read the domain. Replace `example.com` with your domain DNS name and `dc01.example.com` with your domain controller. The two example values below will reflect your domain. This checks directory access using the domain itself.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
