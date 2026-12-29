---
title: "Mastering Active Directory Administration with PowerShell: Руководство по установке и использованию"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Узнайте, как эффективно установить и использовать модуль Active Directory для PowerShell, чтобы упростить задачи администрирования Windows Active Directory."
genre: ["Технология", "Windows", "PowerShell", "Active Directory", "Администрация", "Скриптинг", "IT", "Автоматизация", "Windows Server", "Microsoft"]
tags: ["модуль активного каталога для PowerShell", "модуль импорта active directory в PowerShell", "модуль активного каталога для Windows PowerShell", "установка Active Directory PowerShell", "установить активный каталог PowerShell", "PowerShell установка модуля активного каталога Windows 10", "установить активный каталог PowerShell-модуль Windows 10", "получить модуль PowerShell активного каталога", "Администрирование AD", "Windows Active Directory", "Команды PowerShell", "получение информации об AD", "создание объектов AD", "изменять объекты AD", "управление безопасностью AD", "Управление пользователями AD", "Управление группами AD", "Управление AD OR", "Сценарии PowerShell", "Администрирование Windows Server", "Microsoft PowerShell", "автоматизация задач AD", "Установка модуля PowerShell", "Руководство по администрированию AD", "Управление Active Directory", "Управление безопасностью AD", "Автоматизация с помощью PowerShell", "Команды Active Directory PowerShell", "Справочник команд PowerShell"]
cover: "/img/cover/An_image_depicting_a_network_of_interconnected.webp"
coverAlt: "Изображение сети взаимосвязанных серверов и значков пользователей, символизирующее управление и автоматизацию Active Directory."
coverCaption: "Раскройте возможности администрирования Active Directory с помощью PowerShell."
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

Первая ошибка означает, что PowerShell не находит команду. Проверьте модуль, оболочку и подключение к домену. Ошибка импорта означает, что текущая оболочка не нашла допустимый файл модуля.

Запустите Windows PowerShell 5.1 (`powershell.exe`) на компьютере, где нужны командлеты. Если список пуст, обычно отсутствует компонент RSAT или модуль находится вне пути поиска оболочки.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

Если модуль отсутствует, выполните соответствующие шаги установки ниже перед импортом.

Импортируйте модуль и проверьте команду в той же оболочке. В выводе ожидается команда `Get-ADDomain` с источником `ActiveDirectory`. Для импорта права локального администратора не нужны.

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

Если импорт работает в Windows PowerShell 5.1, но не в PowerShell 7 (`pwsh.exe`), сверьте версии Windows и RSAT с [таблицей совместимости модулей Microsoft](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility). Используйте сеанс 5.1, пока выясняете различия в оболочках и путях поиска.

## Проверка соединения с контроллером домена

Если команда доступна, но не находит сервер по умолчанию с Active Directory Web Services (ADWS), проверьте корпоративную сеть или VPN, DNS домена и TCP-порт 9389 известного контроллера. Подставьте имя своего узла. `TcpTestSucceeded : True` подтверждает TCP-соединение. Для запроса также нужны действительные учётные данные и права на чтение.

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## Введение

В условиях современной цифровой среды управление и поддержка учетных записей пользователей, групп безопасности и других ресурсов в среде Windows Active Directory (AD) требует эффективных и рациональных процессов. PowerShell, мощный язык сценариев, разработанный компанией Microsoft, предлагает модуль **Active Directory** для облегчения задач администрирования AD. Этот модуль предоставляет широкий набор команд, позволяющих администраторам автоматизировать различные операции и эффективно управлять AD. В этой статье мы рассмотрим установку и использование модуля Active Directory для PowerShell.

## Установка модуля Active Directory для PowerShell

Чтобы начать использовать модуль Active Directory для PowerShell, необходимо убедиться, что он установлен на вашей системе. Процесс установки может отличаться в зависимости от операционной системы. Ниже описаны шаги по установке модуля на **Windows 10**, **Windows 11** и **Windows Server**:

### Windows 10 и Windows 11 - PowerShell

В поддерживаемых редакциях Pro и Enterprise Windows 10 и 11 проверьте состояние в сеансе Windows PowerShell с повышенными правами. Если указано `NotPresent`, установите средства AD DS и AD LDS по [инструкции Microsoft по RSAT](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools). После установки ожидается `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Выполните следующую команду только при отсутствии компонента, а затем снова проверьте состояние.

1. Откройте **Windows PowerShell** с правами администратора.
2. Выполните следующую команду для установки модуля:

```powershell
Add-WindowsCapability -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0 -Online
```

1. Дождитесь завершения установки. После завершения установки можно приступать к использованию модуля Active Directory.

### Windows Server

В Windows Server проверьте компонент в сеансе Windows PowerShell с повышенными правами. При необходимости установите компонент AD PowerShell по [инструкции RSAT для Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools).

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Выполните следующую команду только при отсутствии компонента, а затем снова проверьте состояние.

1. Откройте **Windows PowerShell** с правами администратора.
2. Выполните следующую команду для установки модуля:

```powershell
Install-WindowsFeature -Name "RSAT-AD-PowerShell" -IncludeAllSubFeature
```

3. Дождитесь завершения установки. После завершения установки можно приступать к использованию модуля Active Directory.

### Автономные системы

Для автономного компьютера используйте утверждённый источник компонентов по требованию для вашей версии Windows или утверждённый источник компонентов Windows Server.

Проверьте необязательный скрипт сообщества и используйте его только с разрешения организации.
- [Offine-PS-ActiveDirectory-Install](https://github.com/simeononsecurity/Offine-PS-ActiveDirectory-Install)

## Импорт модуля Active Directory в PowerShell

Прежде чем использовать модуль Active Directory в PowerShell, необходимо импортировать его в текущую сессию. Для импорта модуля выполните следующие действия:

1. После установки RSAT откройте обычный сеанс **Windows PowerShell**.
2. Выполните следующую команду для импорта модуля:

```powershell
Import-Module ActiveDirectory
```

3. Модуль Active Directory будет импортирован, и теперь вы можете получить доступ к его командам и функциям.

## Использование модуля Active Directory для PowerShell

Импортировав модуль Active Directory, можно использовать богатый набор команд для выполнения различных административных задач. Давайте рассмотрим некоторые часто используемые команды и их функциональные возможности:

### Получение информации о Active Directory

Для эффективного управления средой Active Directory (AD) очень важно получать информацию о различных объектах AD, таких как пользователи, группы и организационные единицы (OU). PowerShell предоставляет мощные команды, которые упрощают процесс получения информации.

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps) Эта команда позволяет получить подробную информацию о пользователях AD. Вы можете получить такие атрибуты, как имя пользователя, отображаемое имя, адрес электронной почты и т.д. Например, для получения всех пользователей, чьи имена начинаются с "johndoe", можно выполнить следующую команду:

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  Эта команда вернет список пользовательских объектов, соответствующих указанному фильтру.

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps) С помощью команды Get-ADGroup можно получить информацию о группах AD. Она предоставляет доступ к таким сведениям, как имя группы, ее члены, описание и т.д. Например, чтобы получить все группы безопасности в среде AD, можно выполнить следующую команду:

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  В результате будет получен список групп безопасности в Active Directory.

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps) Команда Get-ADOrganizationalUnit используется для получения информации об OU AD. Она позволяет получить доступ к таким свойствам, как имя OU, описание, родительская OU и т.д. Чтобы получить все OU в домене, можно воспользоваться следующей командой:

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  Выполнение этой команды выводит список всех OU в Active Directory.

Используя эти мощные команды, вы можете легко получить конкретную информацию о пользователях, группах и OUs AD, что позволяет эффективно администрировать и управлять средой Active Directory.


Эти команды позволяют получать определенные атрибуты, фильтровать результаты и выполнять расширенные запросы для получения нужной информации.

Используйте разрешённый тестовый домен и делегированную учётную запись с минимальными правами. Выберите существующие тестовые учётные записи и родительское подразделение для тестов. Примеры записи показывают предполагаемое изменение с параметром `-WhatIf`. Удаляйте параметр из отдельной команды только после проверки цели и согласования изменения. Новая учётная запись создаётся отключённой. Замените примеры имён и путей значениями из лаборатории.

### Создание и управление объектами Active Directory

При работе с Active Directory (AD) модуль Active Directory в PowerShell предлагает мощные команды для создания и управления объектами AD. Рассмотрим некоторые важные команды для создания пользователей, групп и организационных единиц (OU) AD.

- [**New-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-aduser?view=windowsserver2022-ps) Эта команда позволяет создать нового пользователя AD. Вы можете указать такие атрибуты, как имя пользователя, пароль, адрес электронной почты и т.д. Например, для создания нового пользователя с именем пользователя "john.doe" и отображаемым именем "John Doe" можно использовать следующую команду:

  ```powershell
  New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf
  ```

  Эта команда создаст нового пользователя в Active Directory.

- [**New-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adgroup?view=windowsserver2022-ps) Команда New-ADGroup позволяет создать новую группу AD. При этом можно задать такие свойства, как имя группы, описание, область действия группы и т.д. Чтобы создать новую группу с именем "Маркетинг" и описанием, можно выполнить следующую команду:

  ```powershell
  New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf
  ```

  Эта команда создаст новую группу в Active Directory.

- [**New-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2022-ps) С помощью команды New-ADOrganizationalUnit можно создать новое подразделение AD OU. При этом можно указать такие свойства, как имя OU, родительское OU и т.д. Например, чтобы создать новую OU с именем "Sales" в OU "Departments", можно выполнить следующую команду:

  ```powershell
  New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf
  ```

  Эта команда создаст новую OU в иерархии Active Directory.

Используя эти команды, можно легко создавать новых пользователей, группы и OU AD с необходимыми свойствами и конфигурациями, что позволяет эффективно управлять средой Active Directory.


### Изменение объектов Active Directory

Когда необходимо изменить свойства и атрибуты существующих объектов Active Directory (AD), модуль Active Directory в PowerShell предоставляет несколько полезных команд. Давайте рассмотрим эти команды для изменения пользователей, групп и организационных единиц (OU) AD.

- [**Set-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-aduser?view=windowsserver2022-ps) Команда Set-ADUser позволяет изменять свойства пользователя AD. Можно обновить такие атрибуты, как отображаемое имя, адрес электронной почты, номер телефона и т.д. Например, чтобы изменить номер телефона пользователя с именем "john.doe", можно воспользоваться следующей командой:

  ```powershell
  Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
  ```

  Эта команда изменит телефонный номер указанного пользователя в Active Directory.

- [**Set-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adgroup?view=windowsserver2022-ps) С помощью команды Set-ADGroup можно изменять свойства группы AD. Можно обновить такие атрибуты, как описание группы, членство в ней, область действия группы и т.д. Чтобы изменить описание группы с именем "Marketing" на "Marketing Team", можно выполнить следующую команду:

  ```powershell
  Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
  ```

  Эта команда обновляет описание указанной группы в Active Directory.

- [**Set-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adorganizationalunit?view=windowsserver2022-ps) Команда Set-ADOrganizationalUnit позволяет изменять свойства AD OU. Можно изменить такие атрибуты, как имя OU, описание и т.д. Например, чтобы изменить описание OU с именем "Sales" на "Sales Department", можно выполнить следующую команду:

  ```powershell
  Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf
  ```

  Эта команда обновляет описание указанного OU в иерархии Active Directory.

Используя эти команды, вы можете легко изменять свойства и атрибуты объектов AD, внося необходимые обновления и корректировки в соответствии с требованиями вашей организации.


### Управление безопасностью Active Directory

Помимо управления и администрирования объектов Active Directory (AD), модуль Active Directory в PowerShell содержит команды, специально разработанные для работы с аспектами безопасности AD. Эти команды позволяют администраторам эффективно управлять доступом пользователей, членством в группах и задачами, связанными с паролями, в среде AD.

Ниже приведены некоторые часто используемые команды, связанные с безопасностью:

- [**Add-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/add-adgroupmember?view=windowsserver2022-ps) Эта команда позволяет добавить членов в группу AD. Указав группу AD и учетные записи пользователей или группы, которые необходимо добавить, можно легко управлять контролем доступа. Например, чтобы добавить пользователя с именем "JohnDoe" в группу "Managers", можно воспользоваться следующей командой:

  ```powershell
  Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
  ```

- [**Remove-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/remove-adgroupmember?view=windowsserver2022-ps) С помощью этой команды можно удалить членов группы AD. Указав группу AD и учетные записи пользователей или группы, которые необходимо удалить, можно эффективно управлять членством в группах. Например, чтобы удалить пользователя с именем "JaneSmith" из группы "Developers", можно воспользоваться следующей командой:

  ```powershell
  Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
  ```

- [**Set-ADAccountPassword**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adaccountpassword?view=windowsserver2022-ps) Эта команда позволяет задать пароль для пользователя AD. Указав учетную запись пользователя и задав новый пароль, можно обеспечить соблюдение политик паролей и надежную аутентификацию пользователей. Ниже приведен пример установки нового пароля для пользователя с именем "AmyJohnson":

  ```powershell
  Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
  ```

Используя эти команды, связанные с безопасностью, администраторы могут эффективно управлять доступом пользователей, членством в группах и политиками паролей в среде Active Directory.

## Пример сценария модуля Active Directory для PowerShell

Скрипт показывает действие каждого примера отдельно. Для последующих примеров нужны уже существующие тестовые объекты. Предварительный просмотр не создаёт их. Проверяйте по одной команде.

```powershell
# Импортировать модуль Active Directory
Import-Module ActiveDirectory

# Получить сведения Active Directory
Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
Get-ADGroup -Filter 'GroupCategory -eq "Security"'
Get-ADOrganizationalUnit -Filter *

# Создать пользователя Active Directory
New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf

# Создать группу Active Directory
New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf

# Создать подразделение Active Directory
New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf

# Изменить объекты Active Directory
Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf

# Управлять безопасностью Active Directory
Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
```

## Текущие проверки RSAT и PowerShell

Теперь Microsoft распространяет модуль Active Directory через Remote Server Administration Tools (RSAT). В поддерживаемых клиентских версиях Windows установите компонент по запросу из сеанса PowerShell с повышенными правами:

```powershell
Get-WindowsCapability -Online | Where-Object Name -like 'Rsat.ActiveDirectory.DS-LDS.Tools*'
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

В Windows Server используйте описанный Microsoft способ установки серверных компонентов:

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

Перед выполнением команд администрирования проверьте модуль:

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
Import-Module ActiveDirectory
Get-Command -Module ActiveDirectory
```

В [справочнике модуля ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/) указано, что RSAT поставляет модуль и перечислены доступные командлеты. Используйте версию для вашей операционной системы. В PowerShell 7 есть особенности совместимости, поэтому проверьте модуль на рабочей станции вне производственной среды, прежде чем менять установленный процесс администрирования.

Практическая рекомендация: используйте `-WhatIf`, если командлет его поддерживает, ограничивайте запросы параметром `-Server`, когда важен конкретный контроллер домена, и запрашивайте только необходимые для задачи разрешения. PowerShell описывает `-WhatIf` среди [общих параметров](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters). Не храните пароли в истории команд или сценариях. Используйте безопасный [запрос Get-Credential](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-credential), защищенное хранилище секретов или делегированную учетную запись службы с документированной процедурой ротации.

## Заключение

В заключение следует отметить, что модуль **Active Directory для PowerShell** - это мощный инструмент, позволяющий эффективно и удобно управлять Windows Active Directory. Установив и импортировав модуль, вы получаете доступ к обширному набору **компонентов**, упрощающих выполнение различных задач, связанных с AD.

С помощью модуля Active Directory можно выполнять широкий спектр операций, таких как получение информации об объектах AD, создание новых объектов, изменение свойств и управление безопасностью. Этот модуль позволяет администраторам автоматизировать административные задачи, оптимизировать рабочие процессы и обеспечить бесперебойное функционирование среды Active Directory.

Используя **PowerShell** и модуль **Active Directory**, вы сможете расширить свои возможности по администрированию AD и повысить эффективность процессов управления AD. Независимо от того, являетесь ли вы системным администратором, ИТ-специалистом или менеджером Active Directory, модуль Active Directory предоставляет вам необходимые инструменты для эффективного управления инфраструктурой AD.

Воспользуйтесь возможностями **PowerShell** и модуля **Active Directory**, чтобы упростить задачи администрирования AD, повысить производительность и поддерживать безопасную и хорошо организованную среду Active Directory.

## Ссылки

- [Install-WindowsFeature cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/servermanager/install-windowsfeature)
- [Import-Module cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/import-module)
- [Active Directory cmdlets in PowerShell - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/activedirectory)

## Проверка доступа одним запросом на чтение

Выполните [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) под учётной записью с правами на чтение домена. Замените `example.com` DNS-именем домена, а `dc01.example.com` именем контроллера домена. Два значения в выводе будут соответствовать вашему домену. Этот запрос проверяет доступ к каталогу через сам домен.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```console
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
