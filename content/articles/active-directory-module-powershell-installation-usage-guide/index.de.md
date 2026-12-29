---
title: "Beherrschen der Active Directory-Verwaltung mit PowerShell: Handbuch zur Installation und Verwendung"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Erfahren Sie, wie Sie das Active Directory-Modul für PowerShell effektiv installieren und verwenden, um Ihre Windows Active Directory-Verwaltungsaufgaben zu rationalisieren."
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

Starten Sie Windows PowerShell 5.1 (`powershell.exe`) auf dem Rechner, auf dem Sie die Cmdlets ausführen wollen. Eine leere Modulliste deutet auf fehlende RSAT-Komponenten oder einen abweichenden Modulsuchpfad hin.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

Wenn das Modul fehlt, führen Sie vor dem Import die passenden Installationsschritte unten aus.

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

## Einleitung

In der heutigen digitalen Landschaft erfordert die Verwaltung und Pflege von Benutzerkonten, Sicherheitsgruppen und anderen Ressourcen in einer Windows Active Directory (AD)-Umgebung effiziente und rationalisierte Prozesse. PowerShell, eine leistungsstarke, von Microsoft entwickelte Skriptsprache, bietet das **Active Directory-Modul**, um AD-Verwaltungsaufgaben zu erleichtern. Dieses Modul bietet eine breite Palette von Cmdlets, mit denen Administratoren verschiedene Vorgänge automatisieren und AD effektiv verwalten können. In diesem Artikel werden wir die Installation und Verwendung des Active Directory-Moduls für PowerShell untersuchen.

## Installation des Active Directory-Moduls für PowerShell

Um mit der Verwendung des Active Directory-Moduls für PowerShell zu beginnen, müssen Sie sicherstellen, dass es auf Ihrem System installiert ist. Der Installationsprozess kann je nach Betriebssystem variieren. Im Folgenden werden die Schritte zur Installation des Moduls unter **Windows 10**, **Windows 11** und **Windows Server** beschrieben:

### Windows 10 und Windows 11 - PowerShell

Prüfen Sie unter einer unterstützten Pro- oder Enterprise-Edition von Windows 10 oder 11 den Status in einer Windows-PowerShell-Sitzung mit erhöhten Rechten. Folgen Sie bei `NotPresent` der [RSAT-Installationsanleitung von Microsoft](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) für die AD DS- und AD LDS-Tools. Danach lautet der Status `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Führen Sie den folgenden Befehl nur aus, wenn das Feature fehlt. Prüfen Sie danach erneut den Status.

1. Öffnen Sie **Windows PowerShell** mit administrativen Rechten.
2. Führen Sie den folgenden Befehl aus, um das Modul zu installieren:

```powershell
Add-WindowsCapability -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0 -Online
```

1. Warten Sie, bis die Installation abgeschlossen ist. Sobald die Installation abgeschlossen ist, können Sie das Active Directory-Modul verwenden.

### Windows Server

Prüfen Sie unter Windows Server das Feature in einer Windows-PowerShell-Sitzung mit erhöhten Rechten. Installieren Sie das AD-PowerShell-Feature bei Bedarf nach der [RSAT-Anleitung für Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools).

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Führen Sie den folgenden Befehl nur aus, wenn das Feature fehlt. Prüfen Sie danach erneut den Status.

1. Öffnen Sie **Windows PowerShell** mit administrativen Rechten.
2. Führen Sie den folgenden Befehl aus, um das Modul zu installieren:

```powershell
Install-WindowsFeature -Name "RSAT-AD-PowerShell" -IncludeAllSubFeature
```

3. Warten Sie, bis die Installation abgeschlossen ist. Sobald die Installation abgeschlossen ist, können Sie das Active Directory-Modul verwenden.

### Offline-Systeme

Nutzen Sie offline eine freigegebene, zur Windows-Version passende Quelle für Features on Demand oder die freigegebene Featurequelle für Windows Server.

Prüfen Sie das optionale Community-Skript und verwenden Sie es nur mit Freigabe Ihrer Organisation:
- [Offine-PS-ActiveDirectory-Install](https://github.com/simeononsecurity/Offine-PS-ActiveDirectory-Install)

## Importieren des Active Directory-Moduls in PowerShell

Bevor Sie das Active Directory-Modul in PowerShell verwenden können, müssen Sie es in Ihre aktuelle Sitzung importieren. Führen Sie die folgenden Schritte aus, um das Modul zu importieren:

1. Starten Sie nach der RSAT-Installation eine normale **Windows PowerShell**-Sitzung.
2. Führen Sie den folgenden Befehl aus, um das Modul zu importieren:

```powershell
Import-Module ActiveDirectory
```

3. Das Active Directory-Modul wird importiert, und Sie können nun auf seine Cmdlets und Funktionen zugreifen.

## Verwenden des Active Directory-Moduls für PowerShell

Nachdem Sie das Active Directory-Modul importiert haben, können Sie die zahlreichen Cmdlets nutzen, um verschiedene Verwaltungsaufgaben auszuführen. Sehen wir uns einige häufig verwendete Cmdlets und ihre Funktionen an:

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

Verwenden Sie eine autorisierte Labordomäne und ein delegiertes Konto mit den nötigen Mindestberechtigungen. Verwenden Sie vorhandene Testidentitäten und eine übergeordnete Test-OU. Die Schreibbeispiele simulieren die Änderung mit `-WhatIf`. Entfernen Sie den Parameter nur aus einem einzelnen Befehl, wenn das Ziel bestätigt und die Änderung freigegeben ist. Das neue Benutzerkonto bleibt zunächst deaktiviert. Ersetzen Sie Beispielnamen und -pfade durch Werte aus Ihrem Labor.

### Erstellen und Verwalten von Active Directory-Objekten

Bei der Arbeit mit Active Directory (AD) bietet das Active Directory-Modul in PowerShell leistungsstarke Cmdlets zum Erstellen und Verwalten von AD-Objekten. Im Folgenden werden einige wichtige Cmdlets zum Erstellen von AD-Benutzern, Gruppen und Organisationseinheiten (OUs) vorgestellt.

- [**New-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-aduser?view=windowsserver2022-ps) Mit diesem Cmdlet können Sie einen neuen AD-Benutzer erstellen. Sie können Attribute wie den Benutzernamen, das Kennwort, die E-Mail-Adresse und mehr angeben. Um zum Beispiel einen neuen Benutzer mit dem Benutzernamen "john.doe" und dem Anzeigenamen "John Doe" zu erstellen, können Sie den folgenden Befehl verwenden:

  ```powershell
  New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf
  ```

  Mit diesem Befehl wird ein neuer Benutzer im Active Directory erstellt.

- [**New-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adgroup?view=windowsserver2022-ps) Mit dem Cmdlet "New-ADGroup" können Sie eine neue AD-Gruppe erstellen. Sie können Eigenschaften wie Gruppenname, Beschreibung, Gruppenumfang und mehr festlegen. Um eine neue Gruppe mit dem Namen "Marketing" und einer Beschreibung zu erstellen, können Sie den folgenden Befehl ausführen:

  ```powershell
  New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf
  ```

  Mit diesem Befehl wird eine neue Gruppe im Active Directory erstellt.

- [**New-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2022-ps) Mit dem Cmdlet New-ADOrganizationalUnit können Sie eine neue AD OU erstellen. Sie können Eigenschaften wie den OU-Namen, die übergeordnete OU und mehr angeben. Um beispielsweise eine neue OU mit dem Namen "Vertrieb" unter der OU "Abteilungen" zu erstellen, können Sie den folgenden Befehl ausführen:

  ```powershell
  New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf
  ```

  Mit diesem Befehl wird eine neue OU in der Active Directory-Hierarchie erstellt.

Mithilfe dieser Cmdlets können Sie problemlos neue AD-Benutzer, -Gruppen und -OUs mit den gewünschten Eigenschaften und Konfigurationen erstellen und so eine effiziente Verwaltung Ihrer Active Directory-Umgebung ermöglichen.


### Ändern von Active Directory-Objekten

Für die Änderung der Eigenschaften und Attribute vorhandener Active Directory (AD)-Objekte bietet das Active Directory-Modul in PowerShell mehrere nützliche Cmdlets. Im Folgenden werden diese Cmdlets zum Ändern von AD-Benutzern, -Gruppen und -Organisationseinheiten (OUs) erläutert.

- [**Set-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-aduser?view=windowsserver2022-ps) Mit dem Cmdlet "Set-ADUser" können Sie die Eigenschaften eines AD-Benutzers ändern. Sie können Attribute wie Anzeigename, E-Mail-Adresse, Telefonnummer und mehr aktualisieren. Um zum Beispiel die Telefonnummer eines Benutzers mit dem Benutzernamen "john.doe" zu ändern, können Sie den folgenden Befehl verwenden:

  ```powershell
  Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
  ```

  Mit diesem Befehl wird die Telefonnummer des angegebenen Benutzers im Active Directory geändert.

- [**Set-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adgroup?view=windowsserver2022-ps) Mit dem Cmdlet "Set-ADGroup" können Sie die Eigenschaften einer AD-Gruppe ändern. Sie können Attribute wie Gruppenbeschreibung, Mitgliedschaft, Gruppenumfang und mehr aktualisieren. Um die Beschreibung einer Gruppe namens "Marketing" in "Marketing Team" zu ändern, können Sie den folgenden Befehl ausführen:

  ```powershell
  Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
  ```

  Mit diesem Befehl wird die Beschreibung der angegebenen Gruppe im Active Directory aktualisiert.

- [**Set-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adorganizationalunit?view=windowsserver2022-ps) Mit dem Cmdlet Set-ADOrganizationalUnit können Sie die Eigenschaften einer AD OU ändern. Sie können Attribute wie den OU-Namen, die Beschreibung und mehr ändern. Um beispielsweise die Beschreibung einer OU mit dem Namen "Vertrieb" in "Vertriebsabteilung" zu ändern, können Sie den folgenden Befehl ausführen:

  ```powershell
  Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf
  ```

  Mit diesem Befehl wird die Beschreibung der angegebenen OU in der Active Directory-Hierarchie aktualisiert.

Mithilfe dieser Cmdlets können Sie die Eigenschaften und Attribute von AD-Objekten leicht ändern und die erforderlichen Aktualisierungen und Anpassungen vornehmen, um die Anforderungen Ihres Unternehmens zu erfüllen.


### Active Directory-Sicherheit verwalten

Neben der Verwaltung und Administration von Active Directory (AD)-Objekten bietet das Active Directory-Modul in PowerShell Cmdlets, die speziell für sicherheitsbezogene Aspekte von AD entwickelt wurden. Diese Cmdlets ermöglichen Administratoren die effiziente Verwaltung von Benutzerzugriff, Gruppenmitgliedschaften und kennwortbezogenen Aufgaben innerhalb der AD-Umgebung.

Hier sind einige häufig verwendete sicherheitsbezogene Cmdlets:

- [**Add-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/add-adgroupmember?view=windowsserver2022-ps) Mit diesem Cmdlet können Sie Mitglieder zu einer AD-Gruppe hinzufügen. Durch Angabe der AD-Gruppe und der Benutzerkonten oder Gruppen, die Sie hinzufügen möchten, können Sie die Zugriffskontrolle einfach verwalten. Um zum Beispiel einen Benutzer namens "JohnDoe" zur Gruppe "Managers" hinzuzufügen, können Sie den folgenden Befehl verwenden:

  ```powershell
  Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
  ```

- [**Remove-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/remove-adgroupmember?view=windowsserver2022-ps) Mit diesem Cmdlet können Sie Mitglieder aus einer AD-Gruppe entfernen. Durch Angabe der AD-Gruppe und der Benutzerkonten oder Gruppen, die Sie entfernen möchten, können Sie Gruppenmitgliedschaften effektiv verwalten. Um zum Beispiel einen Benutzer namens "JaneSmith" aus der Gruppe "Developers" zu entfernen, können Sie den folgenden Befehl verwenden:

  ```powershell
  Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
  ```

- [**Set-ADAccountPassword**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adaccountpassword?view=windowsserver2022-ps) Mit diesem Cmdlet können Sie das Kennwort für einen AD-Benutzer festlegen. Durch Angabe des Benutzerkontos und eines neuen Kennworts können Sie Kennwortrichtlinien durchsetzen und eine sichere Benutzerauthentifizierung gewährleisten. Hier ist ein Beispiel für das Festlegen eines neuen Kennworts für einen Benutzer namens "AmyJohnson":

  ```powershell
  Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
  ```

Mit diesen sicherheitsrelevanten Cmdlets können Administratoren den Benutzerzugriff, Gruppenmitgliedschaften und Kennwortrichtlinien innerhalb der Active Directory-Umgebung effektiv verwalten.

## Beispiel für ein Active Directory-Modulscript für PowerShell

Das Skript simuliert jedes Beispiel separat. Die späteren Beispiele setzen vorhandene Zielobjekte in der Labordomäne voraus. Die Simulation legt keine Objekte an. Testen Sie jeweils einen Befehl.

```powershell
# Active-Directory-Modul importieren
Import-Module ActiveDirectory

# Active-Directory-Informationen abrufen
Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
Get-ADGroup -Filter 'GroupCategory -eq "Security"'
Get-ADOrganizationalUnit -Filter *

# Neuen Active-Directory-Benutzer erstellen
New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf

# Neue Active-Directory-Gruppe erstellen
New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf

# Neue Active-Directory-Organisationseinheit erstellen
New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf

# Active-Directory-Objekte ändern
Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf

# Active-Directory-Sicherheit verwalten
Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
```

## Aktuelle RSAT- und PowerShell-Prüfungen

Microsoft stellt das Active Directory-Modul inzwischen über die Remote Server Administration Tools (RSAT) bereit. Installieren Sie das Feature auf unterstützten Windows-Clientversionen über eine erhöhte PowerShell-Sitzung bei Bedarf:

```powershell
Get-WindowsCapability -Online | Where-Object Name -like 'Rsat.ActiveDirectory.DS-LDS.Tools*'
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Verwenden Sie auf Windows Server den von Microsoft dokumentierten Ablauf für Serverfeatures:

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

Prüfen Sie das Modul, bevor Sie Verwaltungsbefehle ausführen:

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
Import-Module ActiveDirectory
Get-Command -Module ActiveDirectory
```

Die [Referenz zum ActiveDirectory-Modul](https://learn.microsoft.com/en-us/powershell/module/activedirectory/) erklärt, dass RSAT das Modul bereitstellt und listet die verfügbaren Cmdlets auf. Verwenden Sie die Version, die zum Hostbetriebssystem passt. Bei PowerShell 7 sind Kompatibilitätsaspekte zu beachten. Testen Sie das Modul daher auf einer Nicht-Produktionsarbeitsstation, bevor Sie einen etablierten Verwaltungsablauf ändern.

Als betriebliche Empfehlung gilt: Verwenden Sie `-WhatIf`, wenn ein Cmdlet es unterstützt, begrenzen Sie Abfragen mit `-Server`, wenn ein bestimmter Domänencontroller wichtig ist, und fordern Sie nur die für die Aufgabe erforderlichen Berechtigungen an. PowerShell dokumentiert `-WhatIf` unter den [allgemeinen Parametern](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters). Speichern Sie keine Passwörter im Befehlsverlauf oder in Skripten. Bevorzugen Sie eine sichere [Get-Credential-Eingabeaufforderung](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-credential), einen geschützten Geheimnisspeicher oder ein delegiertes Dienstkonto mit dokumentiertem Rotationsverfahren.

## Schlussfolgerung

Zusammenfassend lässt sich sagen, dass das **Active Directory-Modul für PowerShell** ein leistungsstarkes Tool ist, das eine effiziente und bequeme Verwaltung von Windows Active Directory ermöglicht. Durch die Installation und den Import des Moduls erhalten Sie Zugriff auf einen umfassenden Satz von **Cmdlets**, die verschiedene AD-bezogene Aufgaben vereinfachen.

Mit dem Active Directory-Modul können Sie eine Vielzahl von Operationen durchführen, wie z. B. das Abrufen von Informationen über AD-Objekte, das Erstellen neuer Objekte, das Ändern von Eigenschaften und die Verwaltung der Sicherheit. Mit diesem Modul können Administratoren administrative Aufgaben automatisieren, Arbeitsabläufe rationalisieren und das reibungslose Funktionieren von Active Directory-Umgebungen sicherstellen.

Durch die Nutzung von **PowerShell** und dem **Active Directory-Modul** können Sie Ihre AD-Verwaltungsfähigkeiten erweitern und die Effizienz der AD-Verwaltungsprozesse verbessern. Ganz gleich, ob Sie Systemadministrator, IT-Fachmann oder Active Directory-Manager sind, das Active Directory-Modul stattet Sie mit den erforderlichen Tools für die effektive Verwaltung Ihrer AD-Infrastruktur aus.

Nutzen Sie die Leistungsfähigkeit von **PowerShell** und dem **Active Directory-Modul**, um Ihre AD-Verwaltungsaufgaben zu rationalisieren, die Produktivität zu steigern und eine sichere und gut organisierte Active Directory-Umgebung zu erhalten.

## Referenzen

- [Install-WindowsFeature cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/servermanager/install-windowsfeature)
- [Import-Module cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/import-module)
- [Active Directory cmdlets in PowerShell - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/activedirectory)

## Zugriff mit einer schreibgeschützten Abfrage prüfen

Führen Sie [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) mit einem Konto mit Lesezugriff auf die Domäne aus. Ersetzen Sie `example.com` durch den DNS-Namen Ihrer Domäne und `dc01.example.com` durch den Namen Ihres Domänencontrollers. Die beiden Beispielwerte geben Ihre Domäne wieder. Die Abfrage prüft den Verzeichniszugriff anhand der Domäne selbst.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```console
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
