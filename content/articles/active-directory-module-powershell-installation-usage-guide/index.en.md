---
title: "Active Directory Administration with PowerShell"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Discover how to effectively install and use the Active Directory module for PowerShell to simplify your Windows Active Directory administration tasks."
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

Start with Windows PowerShell 5.1 (`powershell.exe`). Run this on the computer where you need the cmdlets. An empty module listing usually means the RSAT component is missing or outside this shell's module path.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

If the module is missing, use the matching installation steps below before importing it.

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

## Introduction

Today managing and maintaining user accounts, security groups, and other resources in a Windows Active Directory (AD) environment requires efficient and simplified processes. PowerShell, a powerful scripting language developed by Microsoft, offers the **Active Directory module** to facilitate AD administration tasks. This module provides many cmdlets that enable administrators to automate various operations and manage AD effectively. In this article, we will explore the installation and usage of the Active Directory module for PowerShell.

## Installation of the Active Directory Module for PowerShell

To begin using the Active Directory module for PowerShell, you need to ensure that it is installed on your system. The installation process may vary depending on your operating system. Here are the steps for installing the module on **Windows 10**, **Windows 11**, and **Windows Server**:

### Windows 10 and Windows 11 - PowerShell

On supported Windows 10 and 11 Pro or Enterprise systems, check the feature state from an elevated Windows PowerShell session. If the state is `NotPresent`, follow [Microsoft's RSAT installation steps](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) for AD DS and AD LDS Tools. Expect `Installed` after setup.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Run the following command only if the feature is missing, then repeat the state check.

1. Open **Windows PowerShell** with administrative privileges.
2. Run the following command to install the module:

```powershell
Add-WindowsCapability -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0 -Online
```

1. Wait for the installation to complete. Once finished, you can start using the Active Directory module.

### Windows Server 

On Windows Server, check the feature from an elevated Windows PowerShell session. If needed, use the [Windows Server RSAT instructions](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) to install the AD PowerShell feature.

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Run the following command only if the feature is missing, then repeat the state check.

1. Open **Windows PowerShell** with administrative privileges.
2. Run the following command to install the module:

```powershell
Install-WindowsFeature -Name "RSAT-AD-PowerShell" -IncludeAllSubFeature
```

3. Wait for the installation to complete. Once finished, you can start using the Active Directory module.

### Offline Systems

For an offline host, use an approved Features on Demand source matching the Windows release, or the approved feature source for Windows Server.

Review the optional community script and use it only if your organization approves it:
- [Offine-PS-ActiveDirectory-Install](https://github.com/simeononsecurity/Offine-PS-ActiveDirectory-Install)

## Importing the Active Directory Module in PowerShell

Before you can use the Active Directory module in PowerShell, you need to import it into your current session. Follow these steps to import the module:

1. Open a regular **Windows PowerShell** session after RSAT is installed.
2. Execute the following command to import the module:

```powershell
Import-Module ActiveDirectory
```

3. The Active Directory module will be imported, and you can now access its cmdlets and functions.

## Using the Active Directory Module for PowerShell

With the Active Directory module imported, you can leverage its rich set of cmdlets to perform various administrative tasks. Here's a look at some commonly used cmdlets and their functionalities:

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

Use an authorized lab domain and a delegated account with only the permissions needed. Use existing test identities and a test parent OU. The write examples use `-WhatIf` to preview the operation. Only remove it from an individual command after you confirm the target and have approval to make the change. The new user starts disabled. Replace the example names and paths with your lab values.

### Creating and Managing Active Directory Objects

When working with Active Directory (AD), the Active Directory module in PowerShell offers powerful cmdlets for creating and managing AD objects. Here's a look at some essential cmdlets for creating AD users, groups, and organizational units (OUs).

- [**New-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-aduser?view=windowsserver2022-ps): This cmdlet allows you to create a new AD user. You can specify attributes such as username, password, email address, and more. For example, to create a new user with the username "john.doe" and the display name "John Doe," you can use the following command:

  ```powershell
  New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf
  ```

  This command will create a new user in the Active Directory.

- [**New-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adgroup?view=windowsserver2022-ps): The New-ADGroup cmdlet enables you to create a new AD group. You can set properties such as group name, description, group scope, and more. To create a new group named "Marketing" with a description, you can execute the following command:

  ```powershell
  New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf
  ```

  This command will create a new group in the Active Directory.

- [**New-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2022-ps): With the New-ADOrganizationalUnit cmdlet, you can create a new AD OU. You can specify properties like OU name, parent OU, and more. For example, to create a new OU named "Sales" under the "Departments" OU, you can run the following command:

  ```powershell
  New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf
  ```

  This command will create a new OU in the Active Directory hierarchy.

By using these cmdlets, you can easily create new AD users, groups, and OUs with the desired properties and configurations, enabling efficient management of your Active Directory environment.


### Modifying Active Directory Objects

When it comes to modifying the properties and attributes of existing Active Directory (AD) objects, the Active Directory module in PowerShell provides several useful cmdlets. Here's a look at these cmdlets for modifying AD users, groups, and organizational units (OUs).

- [**Set-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-aduser?view=windowsserver2022-ps): The Set-ADUser cmdlet allows you to modify properties of an AD user. You can update attributes such as display name, email address, telephone number, and more. For example, to change the telephone number of a user with the username "john.doe," you can use the following command:

  ```powershell
  Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
  ```

  This command will modify the telephone number of the specified user in the Active Directory.

- [**Set-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adgroup?view=windowsserver2022-ps): With the Set-ADGroup cmdlet, you can modify properties of an AD group. You can update attributes like group description, membership, group scope, and more. To change the description of a group named "Marketing" to "Marketing Team," you can execute the following command:

  ```powershell
  Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
  ```

  This command will update the description of the specified group in the Active Directory.

- [**Set-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adorganizationalunit?view=windowsserver2022-ps): The Set-ADOrganizationalUnit cmdlet allows you to modify properties of an AD OU. You can change attributes such as OU name, description, and more. For example, to modify the description of an OU named "Sales" to "Sales Department," you can run the following command:

  ```powershell
  Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf
  ```

  This command will update the description of the specified OU in the Active Directory hierarchy.

By using these cmdlets, you can easily modify the properties and attributes of AD objects, making necessary updates and adjustments to meet your organization's requirements.


### Managing Active Directory Security

In addition to managing and administering Active Directory (AD) objects, the Active Directory module in PowerShell provides cmdlets specifically designed to handle security-related aspects of AD. These cmdlets help administrators to efficiently manage user access, group memberships, and password-related tasks within the AD environment.

Here are some commonly used security-related cmdlets:

- [**Add-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/add-adgroupmember?view=windowsserver2022-ps): This cmdlet allows you to add members to an AD group. By specifying the AD group and the user accounts or groups you want to add, you can easily manage access control. For example, to add a user named "JohnDoe" to the "Managers" group, you can use the following command:

  ```powershell
  Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
  ```

- [**Remove-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/remove-adgroupmember?view=windowsserver2022-ps): With this cmdlet, you can remove members from an AD group. By specifying the AD group and the user accounts or groups you want to remove, you can effectively manage group memberships. For instance, to remove a user named "JaneSmith" from the "Developers" group, you can use the following command:

  ```powershell
  Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
  ```

- [**Set-ADAccountPassword**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adaccountpassword?view=windowsserver2022-ps): This cmdlet enables you to set the password for an AD user. By specifying the user account and providing a new password, you can enforce password policies and ensure secure user authentication. Here's an example of setting a new password for a user named "AmyJohnson":

  ```powershell
  Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
  ```

By using these security-related cmdlets, administrators can effectively manage user access, group memberships, and password policies within the Active Directory environment.

## Example Active Directory module script for PowerShell

The script previews each example independently. The later examples need their target objects to exist in the lab because a preview does not create them. Test one command at a time.

```powershell
# Import Active Directory module
Import-Module ActiveDirectory

# Retrieve Active Directory information
Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
Get-ADGroup -Filter 'GroupCategory -eq "Security"'
Get-ADOrganizationalUnit -Filter *

# Create a new Active Directory user
New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf

# Create a new Active Directory group
New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf

# Create a new Active Directory organizational unit
New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf

# Modify Active Directory objects
Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf

# Manage Active Directory security
Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
```

## Current RSAT and PowerShell Checks

Microsoft now distributes the Active Directory module through Remote Server Administration Tools. On supported Windows client editions, install the feature on demand from an elevated PowerShell session:

```powershell
Get-WindowsCapability -Online | Where-Object Name -like 'Rsat.ActiveDirectory.DS-LDS.Tools*'
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

On Windows Server, use the server feature workflow documented by Microsoft:

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

Verify the module before running administrative commands:

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
Import-Module ActiveDirectory
Get-Command -Module ActiveDirectory
```

The [ActiveDirectory module reference](https://learn.microsoft.com/en-us/powershell/module/activedirectory/) states that RSAT supplies the module and lists the available cmdlets. Use the version that matches the host operating system. PowerShell 7 has compatibility considerations, so test the module on a non-production workstation before changing an established administration workflow.

As an operational recommendation, use `-WhatIf` where a cmdlet supports it, scope queries with `-Server` when a specific domain controller matters, and request only the permissions required for the task. PowerShell documents `-WhatIf` in its [common parameters](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters). Avoid placing passwords in command history or scripts. Prefer a secure [Get-Credential prompt](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-credential), a protected secret store, or a delegated service account with a documented rotation process.

## Conclusion

Wrapping up, the **Active Directory module for PowerShell** is a powerful tool that enables efficient and convenient management of Windows Active Directory. By installing and importing the module, you gain access to a comprehensive set of **cmdlets** that simplify various AD-related tasks.

With the Active Directory module, you can perform many operations such as retrieving information about AD objects, creating new objects, modifying properties, and managing security. This module helps administrators to automate administrative tasks, simplify workflows, and ensure the smooth functioning of Active Directory environments.

By using **PowerShell** and the **Active Directory module**, you can enhance your AD administration capabilities and improve the efficiency of AD management processes. Whether you're a system administrator, IT professional, or Active Directory manager, the Active Directory module equips you with the necessary tools to effectively manage your AD infrastructure.

Embrace the power of **PowerShell** and the **Active Directory module** to simplify your AD administration tasks, increase productivity, and maintain a secure and well-organized Active Directory environment.

## References

- [Install-WindowsFeature cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/servermanager/install-windowsfeature)
- [Import-Module cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/import-module)
- [Active Directory cmdlets in PowerShell - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/activedirectory)

## Confirm access with one read-only query

Run [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) with an account allowed to read the domain. Replace `example.com` with your domain DNS name and `dc01.example.com` with your domain controller. The two example values below will reflect your domain. This checks directory access using the domain itself.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```console
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
