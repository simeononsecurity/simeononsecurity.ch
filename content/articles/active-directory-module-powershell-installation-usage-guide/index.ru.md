---
title: "Mastering Active Directory Administration with PowerShell: Руководство по установке и использованию"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Установите или проверьте RSAT, выясните причину отсутствия команд Active Directory и проблем с подключением к домену, затем проверьте доступ запросом на чтение."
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

## Установка модуля Active Directory для PowerShell

Запустите Windows PowerShell 5.1 (`powershell.exe`) на компьютере, где нужны командлеты. Если список пуст, обычно отсутствует компонент RSAT или модуль находится вне пути поиска оболочки.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10 и Windows 11 - PowerShell

В поддерживаемых редакциях Pro и Enterprise Windows 10 и 11 проверьте состояние в сеансе Windows PowerShell с повышенными правами. Если указано `NotPresent`, установите средства AD DS и AD LDS по [инструкции Microsoft по RSAT](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools). После установки ожидается `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Выполните следующую команду только при отсутствии компонента, а затем снова проверьте состояние.

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows Server

В Windows Server проверьте компонент в сеансе Windows PowerShell с повышенными правами. При необходимости установите компонент AD PowerShell по [инструкции RSAT для Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools).

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Выполните следующую команду только при отсутствии компонента, а затем снова проверьте состояние.

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### Автономные системы

Для автономного компьютера используйте утверждённый источник компонентов по требованию для вашей версии Windows или утверждённый источник компонентов Windows Server.

## Импорт модуля Active Directory в PowerShell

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

## Использование модуля Active Directory для PowerShell

Используйте доменную учётную запись с нужными правами. Справочник Microsoft описывает также создание и изменение объектов и членство в группах.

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

## Ссылки

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## Проверка доступа одним запросом на чтение

Выполните [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) под учётной записью с правами на чтение домена. Замените `example.com` DNS-именем домена, а `dc01.example.com` именем контроллера домена. Два значения в выводе будут соответствовать вашему домену. Этот запрос проверяет доступ к каталогу через сам домен.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
