---
title: "Mastering Active Directory Administration with PowerShell: Ghid de instalare și utilizare"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Descoperiți cum să instalați și să utilizați în mod eficient modulul Active Directory pentru PowerShell pentru a simplifica sarcinile de administrare a Windows Active Directory."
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

Deschide Windows PowerShell 5.1 (`powershell.exe`) pe calculatorul unde vei folosi cmdleturile. O listă goală indică de obicei că lipsește RSAT sau că modulul se află în afara căii de căutare a consolei.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

Dacă modulul lipsește, urmează pașii de instalare potriviți înainte de import.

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

## Introducere

În peisajul digital de astăzi, gestionarea și menținerea conturilor de utilizator, a grupurilor de securitate și a altor resurse într-un mediu Windows Active Directory (AD) necesită procese eficiente și simplificate. PowerShell, un limbaj de scripting puternic dezvoltat de Microsoft, oferă modulul **Active Directory** pentru a facilita sarcinile de administrare AD. Acest modul oferă o gamă largă de cmdlet-uri care permit administratorilor să automatizeze diverse operațiuni și să administreze AD în mod eficient. În acest articol, vom explora instalarea și utilizarea modulului Active Directory pentru PowerShell.

## Instalarea modulului Active Directory pentru PowerShell

Pentru a începe să utilizați modulul Active Directory pentru PowerShell, trebuie să vă asigurați că acesta este instalat pe sistemul dumneavoastră. Procesul de instalare poate varia în funcție de sistemul dumneavoastră de operare. Iată pașii de instalare a modulului pe **Windows 10**, **Windows 11** și **Windows Server**:

### Windows 10 și Windows 11 - PowerShell

În edițiile Pro sau Enterprise acceptate de Windows 10 și 11, verifică starea din Windows PowerShell cu drepturi ridicate. Dacă apare `NotPresent`, urmează [instrucțiunile Microsoft de instalare RSAT](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) pentru instrumentele AD DS și AD LDS. După instalare, starea așteptată este `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Rulează comanda următoare doar dacă funcția lipsește, apoi verifică din nou starea.

1. Deschideți **Windows PowerShell** cu privilegii administrative.
2. Rulați următoarea comandă pentru a instala modulul:

```powershell
Add-WindowsCapability -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0 -Online
```

1. Așteptați ca instalarea să se finalizeze. Odată terminată, puteți începe să utilizați modulul Active Directory.

### Windows Server

În Windows Server, verifică funcția din Windows PowerShell cu drepturi ridicate. Dacă lipsește, urmează [instrucțiunile RSAT pentru Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) pentru a instala funcția PowerShell pentru AD.

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Rulează comanda următoare doar dacă funcția lipsește, apoi verifică din nou starea.

1. Deschideți **Windows PowerShell** cu privilegii administrative.
2. Rulați următoarea comandă pentru a instala modulul:

```powershell
Install-WindowsFeature -Name "RSAT-AD-PowerShell" -IncludeAllSubFeature
```

3. Așteptați ca instalarea să se finalizeze. Odată terminată, puteți începe să utilizați modulul Active Directory.

### Sisteme offline

Pe un sistem fără conexiune, folosește o sursă aprobată de caracteristici la cerere pentru versiunea de Windows sau sursa aprobată de caracteristici pentru Windows Server.

Verifică scriptul opțional al comunității și folosește-l numai cu aprobarea organizației.
- [Offine-PS-ActiveDirectory-Install](https://github.com/simeononsecurity/Offine-PS-ActiveDirectory-Install)

## Importarea modulului Active Directory în PowerShell

Înainte de a putea utiliza modulul Active Directory în PowerShell, trebuie să îl importați în sesiunea curentă. Urmați acești pași pentru a importa modulul:

1. Deschide o sesiune **Windows PowerShell** obișnuită după instalarea RSAT.
2. 2. Executați următoarea comandă pentru a importa modulul:

```powershell
Import-Module ActiveDirectory
```

3. Modulul Active Directory va fi importat, iar acum puteți accesa cmdlet-urile și funcțiile sale.

## Utilizarea modulului Active Directory pentru PowerShell

Odată ce ați importat modulul Active Directory, puteți profita de setul său bogat de cmdlet-uri pentru a efectua diverse sarcini administrative. Să explorăm câteva cmdlet-uri utilizate în mod obișnuit și funcționalitățile acestora:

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

Folosește un domeniu de laborator autorizat și un cont delegat cu drepturile strict necesare. Alege identități de test existente și o unitate organizatorică părinte de test. Exemplele de scriere simulează modificarea cu `-WhatIf`. Elimină parametrul dintr-o singură comandă doar după confirmarea țintei și aprobarea modificării. Contul nou se creează dezactivat. Înlocuiește numele și căile de exemplu cu valorile din laborator.

### Crearea și gestionarea obiectelor Active Directory

Atunci când lucrați cu Active Directory (AD), modulul Active Directory din PowerShell oferă cmdlete puternice pentru crearea și gestionarea obiectelor AD. Să explorăm câteva cmdlet-uri esențiale pentru crearea de utilizatori, grupuri și unități organizaționale (OU) AD.

- [**New-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-aduser?view=windowsserver2022-ps) Acest cmdlet vă permite să creați un nou utilizator AD. Puteți specifica atribute cum ar fi numele de utilizator, parola, adresa de e-mail și multe altele. De exemplu, pentru a crea un nou utilizator cu numele de utilizator "john.doe" și numele de afișare "John Doe", puteți utiliza următoarea comandă:

  ```powershell
  New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf
  ```

  Această comandă va crea un nou utilizator în Active Directory.

- [**New-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adgroup?view=windowsserver2022-ps) cmdlet-ul New-ADGroup vă permite să creați un nou grup AD. Puteți seta proprietăți cum ar fi numele grupului, descrierea, domeniul de aplicare al grupului și multe altele. Pentru a crea un nou grup numit "Marketing" cu o descriere, puteți executa următoarea comandă:

  ```powershell
  New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf
  ```

  Această comandă va crea un nou grup în Active Directory.

- [**New-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2022-ps) Cu ajutorul cmdletului New-ADOrganizationalUnit, puteți crea o nouă AD OU. Puteți specifica proprietăți precum numele OU, OU părinte și altele. De exemplu, pentru a crea o nouă OU numită "Sales" (Vânzări) sub OU "Departments" (Departamente), puteți executa următoarea comandă:

  ```powershell
  New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf
  ```

  Această comandă va crea o nouă OU în ierarhia Active Directory.

Prin utilizarea acestor cmdlet-uri, puteți crea cu ușurință noi utilizatori, grupuri și OU-uri AD cu proprietățile și configurațiile dorite, permițând gestionarea eficientă a mediului Active Directory.


### Modificarea obiectelor Active Directory

Când vine vorba de modificarea proprietăților și atributelor obiectelor Active Directory (AD) existente, modulul Active Directory din PowerShell oferă câteva cmdlet-uri utile. Să explorăm aceste cmdlet-uri pentru modificarea utilizatorilor, grupurilor și unităților organizaționale (OU) AD.

- [**Set-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-aduser?view=windowsserver2022-ps) cmdlet-ul Set-ADUser vă permite să modificați proprietățile unui utilizator AD. Puteți actualiza atribute precum numele afișat, adresa de e-mail, numărul de telefon și multe altele. De exemplu, pentru a modifica numărul de telefon al unui utilizator cu numele de utilizator "john.doe", puteți utiliza următoarea comandă:

  ```powershell
  Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
  ```

  Această comandă va modifica numărul de telefon al utilizatorului specificat în Active Directory.

- [**Set-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adgroup?view=windowsserver2022-ps) Cu ajutorul cmdletului Set-ADGroup, puteți modifica proprietățile unui grup AD. Puteți actualiza atribute precum descrierea grupului, apartenența, domeniul de aplicare al grupului și multe altele. Pentru a modifica descrierea unui grup numit "Marketing" în "Marketing Team", puteți executa următoarea comandă:

  ```powershell
  Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
  ```

  Această comandă va actualiza descrierea grupului specificat în Active Directory.

- [**Set-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adorganizationalunit?view=windowsserver2022-ps) cmdlet-ul Set-ADOrganizationalUnit vă permite să modificați proprietățile unei OU AD. Puteți modifica atribute precum numele OU, descrierea și multe altele. De exemplu, pentru a modifica descrierea unei OU numite "Sales" în "Sales Department", puteți executa următoarea comandă:

  ```powershell
  Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf
  ```

  Această comandă va actualiza descrierea OU specificată în ierarhia Active Directory.

Prin utilizarea acestor cmdlet-uri, puteți modifica cu ușurință proprietățile și atributele obiectelor AD, efectuând actualizările și ajustările necesare pentru a satisface cerințele organizației dumneavoastră.


### Gestionarea securității Active Directory

Pe lângă gestionarea și administrarea obiectelor Active Directory (AD), modulul Active Directory din PowerShell oferă cmdlet-uri special concepute pentru a gestiona aspectele legate de securitate ale AD. Aceste cmdlet-uri le permit administratorilor să gestioneze eficient accesul utilizatorilor, apartenența la grupuri și sarcinile legate de parole în cadrul mediului AD.

Iată câteva cmdlet-uri legate de securitate utilizate în mod obișnuit:

- [**Add-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/add-adgroupmember?view=windowsserver2022-ps) Acest cmdlet vă permite să adăugați membri la un grup AD. Prin specificarea grupului AD și a conturilor de utilizatori sau a grupurilor pe care doriți să le adăugați, puteți gestiona cu ușurință controlul accesului. De exemplu, pentru a adăuga un utilizator numit "JohnDoe" la grupul "Managers", puteți utiliza următoarea comandă:

  ```powershell
  Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
  ```

- [**Remove-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/remove-adgroupmember?view=windowsserver2022-ps) Cu acest cmdlet, puteți elimina membri dintr-un grup AD. Prin specificarea grupului AD și a conturilor de utilizatori sau a grupurilor pe care doriți să le eliminați, puteți gestiona în mod eficient apartenența la grupuri. De exemplu, pentru a elimina un utilizator numit "JaneSmith" din grupul "Developers", puteți utiliza următoarea comandă:

  ```powershell
  Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
  ```

- [**Set-ADAccountPassword**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adaccountpassword?view=windowsserver2022-ps) Acest cmdlet vă permite să setați parola pentru un utilizator AD. Specificând contul de utilizator și furnizând o nouă parolă, puteți aplica politicile privind parolele și asigura o autentificare sigură a utilizatorilor. Iată un exemplu de setare a unei parole noi pentru un utilizator numit "AmyJohnson":

  ```powershell
  Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
  ```

Prin utilizarea acestor cmdlet-uri legate de securitate, administratorii pot gestiona în mod eficient accesul utilizatorilor, apartenența la grupuri și politicile privind parolele în cadrul mediului Active Directory.

## Exemplu de script de modul Active Directory pentru PowerShell

Scriptul simulează separat fiecare exemplu. Exemplele ulterioare cer obiecte de test deja existente, deoarece simularea nu creează obiecte. Testează câte o comandă.

```powershell
# Importă modulul Active Directory
Import-Module ActiveDirectory

# Obține informații din Active Directory
Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
Get-ADGroup -Filter 'GroupCategory -eq "Security"'
Get-ADOrganizationalUnit -Filter *

# Creează un utilizator Active Directory nou
New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf

# Creează un grup Active Directory nou
New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf

# Creează o unitate organizațională Active Directory nouă
New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf

# Modifică obiectele Active Directory
Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf

# Gestionează securitatea Active Directory
Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
```

## Verificări actuale pentru RSAT și PowerShell

Microsoft distribuie acum modulul Active Directory prin Remote Server Administration Tools (RSAT). Pe edițiile client Windows acceptate, instalați caracteristica la cerere dintr-o sesiune PowerShell cu privilegii ridicate:

```powershell
Get-WindowsCapability -Online | Where-Object Name -like 'Rsat.ActiveDirectory.DS-LDS.Tools*'
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Pe Windows Server, folosiți fluxul pentru caracteristici de server documentat de Microsoft:

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

Verificați modulul înainte de a rula comenzi administrative:

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
Import-Module ActiveDirectory
Get-Command -Module ActiveDirectory
```

[Referința modulului ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/) precizează că RSAT furnizează modulul și enumeră cmdleturile disponibile. Folosiți versiunea potrivită sistemului de operare gazdă. PowerShell 7 implică aspecte de compatibilitate, așa că testați modulul pe o stație de lucru care nu este de producție înainte de a schimba un flux administrativ existent.

Ca recomandare operațională, folosiți `-WhatIf` când cmdletul îl acceptă, limitați interogările cu `-Server` când contează un anumit controler de domeniu și solicitați doar permisiunile necesare sarcinii. PowerShell documentează `-WhatIf` în [parametrii comuni](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters). Nu păstrați parole în istoricul comenzilor sau în scripturi. Preferați promptul securizat [Get-Credential](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-credential), un seif protejat pentru secrete sau un cont de serviciu delegat, cu o procedură documentată de rotire.

## Concluzie

În concluzie, modulul **Active Directory pentru PowerShell** este un instrument puternic care permite gestionarea eficientă și comodă a Windows Active Directory. Prin instalarea și importarea modulului, veți avea acces la un set cuprinzător de **cmdlete** care simplifică diverse sarcini legate de AD.

Cu ajutorul modulului Active Directory, puteți efectua o gamă largă de operațiuni, cum ar fi recuperarea de informații despre obiectele AD, crearea de noi obiecte, modificarea proprietăților și gestionarea securității. Acest modul le permite administratorilor să automatizeze sarcinile administrative, să eficientizeze fluxurile de lucru și să asigure buna funcționare a mediilor Active Directory.

Prin utilizarea **PowerShell** și a **Modul Active Directory**, vă puteți spori capacitățile de administrare AD și puteți îmbunătăți eficiența proceselor de gestionare AD. Indiferent dacă sunteți administrator de sistem, profesionist IT sau manager Active Directory, modulul Active Directory vă echipează cu instrumentele necesare pentru a vă administra eficient infrastructura AD.

Profitați de puterea **PowerShell** și a **Modul Active Directory** pentru a vă eficientiza sarcinile de administrare AD, pentru a crește productivitatea și pentru a menține un mediu Active Directory sigur și bine organizat.

## Referințe

- [Install-WindowsFeature cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/servermanager/install-windowsfeature)
- [Import-Module cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/import-module)
- [Active Directory cmdlets in PowerShell - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/activedirectory)

## Confirmă accesul cu o interogare doar în citire

Rulează [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) cu un cont autorizat să citească domeniul. Înlocuiește `example.com` cu numele DNS al domeniului și `dc01.example.com` cu numele controlerului de domeniu. Cele două valori afișate vor reflecta domeniul tău. Interogarea verifică accesul la director prin domeniul însuși.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```console
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
