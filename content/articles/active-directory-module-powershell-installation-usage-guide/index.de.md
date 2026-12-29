---
title: "Beherrschen der Active Directory-Verwaltung mit PowerShell: Handbuch zur Installation und Verwendung"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Installieren oder prüfen Sie RSAT, diagnostizieren Sie fehlende Active-Directory-Befehle und Domänenverbindungen und testen Sie den Zugriff mit einer Leseabfrage."
genre: ["Technologie", "Windows", "PowerShell", "Aktives Verzeichnis", "Verwaltung", "Skripting", "IT", "Automatisierung", "Windows-Server", "Microsoft"]
tags: ["Active Directory-Modul für PowerShell", "Importmodul aktives Verzeichnis in PowerShell", "Active Directory-Modul für Windows PowerShell", "Active Directory PowerShell-Installation", "Active Directory PowerShell installieren", "PowerShell installieren Active Directory-Modul Windows 10", "Active Directory PowerShell-Modul installieren Windows 10", "get active directory PowerShell-Modul", "AD-Verwaltung", "Windows Active Directory", "PowerShell-Cmdlets", "Abrufen von AD-Informationen", "AD-Objekte erstellen", "AD-Objekte ändern", "AD-Sicherheit verwalten", "AD-Benutzerverwaltung", "AD-Gruppenverwaltung", "AD ODER Management", "PowerShell-Skripterstellung", "Verwaltung von Windows Server", "Microsoft PowerShell", "AD-Aufgaben automatisieren", "Installation des PowerShell-Moduls", "AD-Verwaltungshandbuch", "Active Directory-Verwaltung", "AD-Sicherheitsmanagement", "PowerShell-Automatisierung", "Active Directory PowerShell-Befehle", "PowerShell Cmdlet-Referenz"]
cover: "/img/cover/An_image_depicting_a_network_of_interconnected.webp"
coverAlt: "Ein Bild, das ein Netzwerk aus miteinander verbundenen Servern und Benutzersymbolen darstellt und die Verwaltung und Automatisierung von Active Directory symbolisiert."
coverCaption: "Erschließen Sie die Möglichkeiten der Active Directory-Verwaltung mit PowerShell."
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

Die erste Meldung bedeutet, dass PowerShell den Befehl nicht findet. Prüfen Sie zuerst das Modul, dann die Shell und zuletzt die Verbindung zur Domäne. Der Importfehler zeigt, dass die aktuelle Shell keine gültige Moduldatei gefunden hat.

## Installation des Active Directory-Moduls für PowerShell

Starten Sie Windows PowerShell 5.1 (`powershell.exe`) auf dem Rechner, auf dem Sie die Cmdlets ausführen wollen. Eine leere Modulliste deutet auf fehlende RSAT-Komponenten oder einen abweichenden Modulsuchpfad hin.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10 und Windows 11 - PowerShell

Prüfen Sie unter einer unterstützten Pro- oder Enterprise-Edition von Windows 10 oder 11 den Status in einer Windows-PowerShell-Sitzung mit erhöhten Rechten. Folgen Sie bei `NotPresent` der [RSAT-Installationsanleitung von Microsoft](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) für die AD DS- und AD LDS-Tools. Danach lautet der Status `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Führen Sie den folgenden Befehl nur aus, wenn das Feature fehlt. Prüfen Sie danach erneut den Status.

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows Server

Prüfen Sie unter Windows Server das Feature in einer Windows-PowerShell-Sitzung mit erhöhten Rechten. Installieren Sie das AD-PowerShell-Feature bei Bedarf nach der [RSAT-Anleitung für Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools).

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Führen Sie den folgenden Befehl nur aus, wenn das Feature fehlt. Prüfen Sie danach erneut den Status.

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### Offline-Systeme

Nutzen Sie offline eine freigegebene, zur Windows-Version passende Quelle für Features on Demand oder die freigegebene Featurequelle für Windows Server.

## Importieren des Active Directory-Moduls in PowerShell

Importieren Sie das Modul und prüfen Sie den Befehl in derselben Shell. Die Ausgabe sollte `Get-ADDomain` mit der Quelle `ActiveDirectory` zeigen. Der Import erfordert keine lokalen Administratorrechte.

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

Funktioniert der Import nur in Windows PowerShell 5.1, prüfen Sie für PowerShell 7 (`pwsh.exe`) die [Modulkompatibilität laut Microsoft](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility). Nutzen Sie die funktionierende 5.1-Sitzung, bis Sie den Unterschied bei Shell oder Modulsuchpfad geklärt haben.

## Verbindung zum Domänencontroller prüfen

Findet der Befehl keinen Standardserver mit Active Directory Web Services (ADWS), prüfen Sie Firmennetz oder VPN, AD-DNS und TCP 9389 zu einem bekannten Domänencontroller. Ersetzen Sie den Beispielhostnamen durch den Namen eines Domänencontrollers, den Sie verwalten. `TcpTestSucceeded : True` bestätigt die TCP-Verbindung. Eine Abfrage benötigt weiterhin gültige Anmeldedaten und Lesezugriff.

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## Verwenden des Active Directory-Moduls für PowerShell

Nutzen Sie ein Domänenkonto mit den erforderlichen Rechten. Die Microsoft-Modulreferenz unten erläutert auch das Anlegen und Ändern von Objekten und Gruppenmitgliedschaften.

### Abrufen von Active Directory-Informationen

Um eine Active Directory (AD)-Umgebung effektiv zu verwalten, ist es wichtig, Informationen über verschiedene AD-Objekte, wie Benutzer, Gruppen und Organisationseinheiten (OUs), abzurufen. PowerShell bietet leistungsstarke Cmdlets, die den Abrufprozess vereinfachen.

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps) Mit diesem Cmdlet können Sie detaillierte Informationen über AD-Benutzer abrufen. Sie können Attribute wie Benutzernamen, Anzeigenamen, E-Mail-Adressen und mehr abrufen. Um beispielsweise alle Benutzer abzurufen, deren Benutzernamen mit "johndoe" beginnen, können Sie den folgenden Befehl ausführen:

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  Dieser Befehl gibt eine Liste der Benutzerobjekte zurück, die dem angegebenen Filter entsprechen.

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps) Mit dem Cmdlet "Get-ADGroup" können Sie Informationen über AD-Gruppen abrufen. Es bietet Zugriff auf Details wie Gruppenname, Mitglieder, Beschreibung und mehr. Um zum Beispiel alle Sicherheitsgruppen in der AD-Umgebung abzurufen, können Sie den folgenden Befehl ausführen:

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  Dadurch wird eine Liste der Sicherheitsgruppen im Active Directory angezeigt.

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps) Das Cmdlet "Get-ADOrganizationalUnit" wird zum Abrufen von Informationen über AD OUs verwendet. Es ermöglicht Ihnen den Zugriff auf Eigenschaften wie OU-Name, Beschreibung, übergeordnete OU und mehr. Um alle OUs in der Domäne abzurufen, können Sie den folgenden Befehl verwenden:

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  Wenn Sie diesen Befehl ausführen, wird eine Liste aller OUs im Active Directory angezeigt.

Mithilfe dieser leistungsstarken Cmdlets können Sie ganz einfach spezifische Informationen über AD-Benutzer, -Gruppen und -OUs abrufen und so eine effiziente Verwaltung Ihrer Active Directory-Umgebung ermöglichen.


Mit diesen Cmdlets können Sie bestimmte Attribute abrufen, Ergebnisse filtern und erweiterte Abfragen durchführen, um die gewünschten Informationen abzurufen.

## Referenzen

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## Zugriff mit einer schreibgeschützten Abfrage prüfen

Führen Sie [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) mit einem Konto mit Lesezugriff auf die Domäne aus. Ersetzen Sie `example.com` durch den DNS-Namen Ihrer Domäne und `dc01.example.com` durch den Namen Ihres Domänencontrollers. Die beiden Beispielwerte geben Ihre Domäne wieder. Die Abfrage prüft den Verzeichniszugriff anhand der Domäne selbst.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
