---
title: "Mastering Active Directory Administration with PowerShell: Ghid de instalare și utilizare"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Instalează sau verifică RSAT, diagnostichează comenzile Active Directory lipsă și conexiunea la domeniu, apoi confirmă accesul cu o interogare doar în citire."
genre: ["Tehnologie", "Windows", "PowerShell", "Active Directory", "Administrație", "Scripting", "IT", "Automatizare", "Windows Server", "Microsoft"]
tags: ["modulul Active Directory pentru PowerShell", "modulul de import Active Directory în PowerShell", "modulul Active Directory pentru Windows PowerShell", "instalare PowerShell Active Directory", "instalați Active Directory PowerShell", "PowerShell instalați modulul Active Directory Windows 10", "instalați Active Directory PowerShell modul PowerShell Windows 10", "obțineți modulul PowerShell Active Directory", "Administrarea AD", "Windows Active Directory", "Comandamente PowerShell cmdlet", "recuperarea informațiilor AD", "crearea de obiecte AD", "modificarea obiectelor AD", "gestionați securitatea AD", "Gestionarea utilizatorilor AD", "Gestionarea grupurilor AD", "Managementul AD OR", "Scripting PowerShell", "Administrare Windows Server", "Microsoft PowerShell", "automatizarea sarcinilor AD", "Instalarea modulului PowerShell", "Ghid de administrare AD", "Gestionarea Active Directory", "Gestionarea securității AD", "Automatizarea PowerShell", "Comenzi PowerShell pentru Active Directory", "Referință la cmdlet PowerShell"]
cover: "/img/cover/An_image_depicting_a_network_of_interconnected.webp"
coverAlt: "O imagine reprezentând o rețea de servere interconectate și pictograme de utilizator, simbolizând gestionarea și automatizarea Active Directory."
coverCaption: "Eliberați puterea administrării Active Directory cu PowerShell."
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

Prima eroare înseamnă că PowerShell nu găsește comanda. Verifică modulul, apoi consola și conexiunea la domeniu. Eroarea de import arată că mediul curent nu a găsit un fișier de modul valid.

## Instalarea modulului Active Directory pentru PowerShell

Deschide Windows PowerShell 5.1 (`powershell.exe`) pe calculatorul unde vei folosi cmdleturile. O listă goală indică de obicei că lipsește RSAT sau că modulul se află în afara căii de căutare a consolei.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10 și Windows 11 - PowerShell

În edițiile Pro sau Enterprise acceptate de Windows 10 și 11, verifică starea din Windows PowerShell cu drepturi ridicate. Dacă apare `NotPresent`, urmează [instrucțiunile Microsoft de instalare RSAT](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) pentru instrumentele AD DS și AD LDS. După instalare, starea așteptată este `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Rulează comanda următoare doar dacă funcția lipsește, apoi verifică din nou starea.

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows Server

În Windows Server, verifică funcția din Windows PowerShell cu drepturi ridicate. Dacă lipsește, urmează [instrucțiunile RSAT pentru Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) pentru a instala funcția PowerShell pentru AD.

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Rulează comanda următoare doar dacă funcția lipsește, apoi verifică din nou starea.

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### Sisteme offline

Pe un sistem fără conexiune, folosește o sursă aprobată de caracteristici la cerere pentru versiunea de Windows sau sursa aprobată de caracteristici pentru Windows Server.

## Importarea modulului Active Directory în PowerShell

Importă modulul și verifică comanda în aceeași consolă. Ar trebui să vezi `Get-ADDomain` cu sursa `ActiveDirectory`. Importul nu necesită drepturi de administrator local.

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

Dacă importul reușește în Windows PowerShell 5.1, dar nu în PowerShell 7 (`pwsh.exe`), consultă [tabelul Microsoft de compatibilitate](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility) pentru versiunile de Windows și RSAT. Folosește sesiunea 5.1 până rezolvi diferența de consolă sau de cale a modulului.

## Verifică legătura cu controlerul de domeniu

Dacă există comanda, dar nu găsește un server implicit cu Active Directory Web Services (ADWS), verifică rețeaua internă sau VPN, DNS-ul AD și portul TCP 9389 al unui controler cunoscut. Înlocuiește numele din exemplu. `TcpTestSucceeded : True` confirmă conexiunea TCP. Interogarea necesită și acreditări valide și acces de citire.

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## Utilizarea modulului Active Directory pentru PowerShell

Folosește un cont de domeniu cu drepturile necesare. Referința Microsoft descrie și crearea, modificarea obiectelor și apartenența la grupuri.

### Recuperarea informațiilor din Active Directory

Pentru a gestiona eficient un mediu Active Directory (AD), este esențial să recuperați informații despre diverse obiecte AD, cum ar fi utilizatorii, grupurile și unitățile organizaționale (OU). PowerShell oferă cmdlet-uri puternice care simplifică procesul de recuperare.

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps) Acest cmdlet vă permite să preluați informații detaliate despre utilizatorii AD. Puteți obține atribute precum numele de utilizator, numele afișat, adresa de e-mail și multe altele. De exemplu, pentru a prelua toți utilizatorii ale căror nume de utilizator încep cu "johndoe", puteți rula următoarea comandă:

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  Această comandă va returna o listă de obiecte de utilizator care se potrivesc cu filtrul specificat.

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps) Cu ajutorul cmdletului Get-ADGroup, puteți prelua informații despre grupurile AD. Acesta oferă acces la detalii precum numele grupului, membrii, descrierea și multe altele. De exemplu, pentru a prelua toate grupurile de securitate din mediul AD, puteți executa următoarea comandă:

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  Aceasta va furniza o listă a grupurilor de securitate din Active Directory.

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps) cmdlet-ul Get-ADOrganizationalUnit se utilizează pentru a prelua informații despre AD OUs. Acesta vă permite să accesați proprietăți precum numele OU, descrierea, OU părinte și multe altele. Pentru a prelua toate OU-urile din domeniu, puteți utiliza următoarea comandă:

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  Rularea acestei comenzi va afișa o listă a tuturor OU-urilor din Active Directory.

Prin utilizarea acestor cmdlet-uri puternice, puteți prelua cu ușurință informații specifice despre utilizatorii, grupurile și OU-urile AD, permițând administrarea și gestionarea eficientă a mediului Active Directory.


Aceste cmdlet-uri vă permit să preluați atribute specifice, să filtrați rezultatele și să efectuați interogări avansate pentru a obține informațiile dorite.

## Referințe

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## Confirmă accesul cu o interogare doar în citire

Rulează [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) cu un cont autorizat să citească domeniul. Înlocuiește `example.com` cu numele DNS al domeniului și `dc01.example.com` cu numele controlerului de domeniu. Cele două valori afișate vor reflecta domeniul tău. Interogarea verifică accesul la director prin domeniul însuși.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
