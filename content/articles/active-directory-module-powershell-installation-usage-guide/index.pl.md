---
title: "Mastering Active Directory Administration with PowerShell: Przewodnik instalacji i użytkowania"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Zainstaluj lub sprawdź RSAT, zdiagnozuj brak poleceń Active Directory i połączenie z domeną, a potem potwierdź dostęp zapytaniem tylko do odczytu."
genre: ["Technologia", "Windows", "PowerShell", "Active Directory", "Administracja", "Skrypty", "IT", "Automatyzacja", "Windows Server", "Microsoft"]
tags: ["moduł Active Directory dla PowerShell", "import modułu active directory w PowerShell", "moduł Active Directory dla Windows PowerShell", "active directory PowerShell install", "instalacja usługi Active Directory PowerShell", "PowerShell instaluje moduł katalogu aktywnego Windows 10", "instalacja modułu PowerShell Active Directory Windows 10", "pobierz moduł PowerShell Active Directory", "Administracja AD", "Usługa Windows Active Directory", "Polecenia cmdlet PowerShell", "pobieranie informacji AD", "tworzenie obiektów AD", "modyfikować obiekty AD", "zarządzanie zabezpieczeniami AD", "Zarządzanie użytkownikami AD", "Zarządzanie grupą AD", "Zarządzanie AD OR", "Skrypty PowerShell", "Administracja Windows Server", "Microsoft PowerShell", "automatyzacja zadań AD", "Instalacja modułu PowerShell", "Przewodnik administracyjny AD", "Zarządzanie usługą Active Directory", "Zarządzanie bezpieczeństwem AD", "Automatyzacja PowerShell", "Polecenia PowerShell usługi Active Directory", "Odniesienie do polecenia cmdlet PowerShell"]
cover: "/img/cover/An_image_depicting_a_network_of_interconnected.webp"
coverAlt: "Obraz przedstawiający sieć połączonych serwerów i ikon użytkowników, symbolizujący zarządzanie i automatyzację Active Directory."
coverCaption: "Odblokuj moc administracji Active Directory za pomocą PowerShell."
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

Pierwszy błąd oznacza, że PowerShell nie znajduje polecenia. Sprawdź moduł, powłokę i połączenie z domeną. Błąd importu oznacza, że bieżąca powłoka nie znalazła prawidłowego pliku modułu.

## Instalacja modułu Active Directory dla PowerShell

Otwórz Windows PowerShell 5.1 (`powershell.exe`) na komputerze, na którym użyjesz poleceń. Pusta lista zwykle wskazuje na brak RSAT lub moduł poza ścieżką wyszukiwania powłoki.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10 i Windows 11 - PowerShell

W obsługiwanej edycji Pro lub Enterprise systemu Windows 10 lub 11 sprawdź stan w sesji Windows PowerShell z podwyższonymi uprawnieniami. Przy stanie `NotPresent` skorzystaj z [instrukcji instalacji RSAT firmy Microsoft](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) dla narzędzi AD DS i AD LDS. Po instalacji pojawi się `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Uruchom poniższe polecenie tylko wtedy, gdy brakuje funkcji. Następnie sprawdź ponownie stan.

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows Server

W systemie Windows Server sprawdź funkcję w sesji Windows PowerShell z podwyższonymi uprawnieniami. W razie potrzeby użyj [instrukcji RSAT dla Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools), by zainstalować funkcję PowerShell dla AD.

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Uruchom poniższe polecenie tylko wtedy, gdy brakuje funkcji. Następnie sprawdź ponownie stan.

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### Systemy offline

Na komputerze bez dostępu do sieci użyj zatwierdzonego źródła funkcji na żądanie dla danej wersji Windows lub zatwierdzonego źródła funkcji Windows Server.

## Importowanie modułu Active Directory w PowerShell

Zaimportuj moduł i sprawdź polecenie w tej samej powłoce. Wynik powinien zawierać polecenie `Get-ADDomain` ze źródłem `ActiveDirectory`. Import nie wymaga uprawnień administratora lokalnego.

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

Jeśli import działa w Windows PowerShell 5.1, lecz nie działa w PowerShell 7 (`pwsh.exe`), sprawdź [tabelę zgodności modułów firmy Microsoft](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility) dla swojej wersji Windows i RSAT. Używaj sesji 5.1 do czasu ustalenia różnicy w powłoce lub ścieżce modułu.

## Sprawdź połączenie z kontrolerem domeny

Jeśli polecenie istnieje, lecz nie znajduje domyślnego serwera z Active Directory Web Services (ADWS), sprawdź sieć firmową lub VPN, DNS usługi AD i port TCP 9389 znanego kontrolera domeny. Zastąp przykładową nazwę hosta. `TcpTestSucceeded : True` potwierdza połączenie TCP. Zapytanie wymaga też ważnych poświadczeń i uprawnień do odczytu.

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## Korzystanie z modułu Active Directory dla PowerShell

Użyj konta domenowego z wymaganymi uprawnieniami. Dokumentacja modułu firmy Microsoft obejmuje także tworzenie i zmianę obiektów oraz członkostwo w grupach.

### Pobieranie informacji Active Directory

Aby efektywnie zarządzać środowiskiem Active Directory (AD), kluczowe jest pobieranie informacji o różnych obiektach AD, takich jak użytkownicy, grupy i jednostki organizacyjne (OU). PowerShell zapewnia potężne polecenia cmdlet, które upraszczają proces pobierania.

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps) To polecenie cmdlet umożliwia pobieranie szczegółowych informacji o użytkownikach AD. Można uzyskać atrybuty, takie jak nazwa użytkownika, nazwa wyświetlana, adres e-mail i inne. Na przykład, aby pobrać wszystkich użytkowników, których nazwa użytkownika zaczyna się od "johndoe", można uruchomić następujące polecenie:

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  To polecenie zwróci listę obiektów użytkownika pasujących do określonego filtra.

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps) Polecenie cmdlet Get-ADGroup umożliwia pobieranie informacji o grupach AD. Zapewnia dostęp do szczegółów, takich jak nazwa grupy, członkowie, opis i inne. Na przykład, aby pobrać wszystkie grupy zabezpieczeń w środowisku AD, można wykonać następujące polecenie:

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  Spowoduje to wyświetlenie listy grup zabezpieczeń w usłudze Active Directory.

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps) Polecenie cmdlet Get-ADOrganizationalUnit służy do pobierania informacji o jednostkach organizacyjnych AD. Umożliwia dostęp do właściwości, takich jak nazwa jednostki organizacyjnej, opis, nadrzędna jednostka organizacyjna i inne. Aby pobrać wszystkie jednostki organizacyjne w domenie, można użyć następującego polecenia:

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  Uruchomienie tego polecenia spowoduje wyświetlenie listy wszystkich jednostek OU w usłudze Active Directory.

Korzystając z tych zaawansowanych poleceń cmdlet, można łatwo pobrać określone informacje o użytkownikach, grupach i jednostkach OU usługi AD, umożliwiając wydajną administrację i zarządzanie środowiskiem Active Directory.


Te polecenia cmdlet umożliwiają pobieranie określonych atrybutów, filtrowanie wyników i wykonywanie zaawansowanych zapytań w celu pobrania żądanych informacji.

## Referencje

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## Potwierdź dostęp zapytaniem tylko do odczytu

Uruchom [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) z konta uprawnionego do odczytu domeny. Zastąp `example.com` nazwą DNS domeny, a `dc01.example.com` nazwą swojego kontrolera domeny. Dwie wartości w wyniku będą odzwierciedlały Twoją domenę. Zapytanie sprawdza dostęp do katalogu na poziomie samej domeny.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
