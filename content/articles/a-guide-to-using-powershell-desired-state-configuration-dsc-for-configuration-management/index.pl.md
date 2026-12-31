---
title: "PowerShell DSC: przewodnik dla początkujących"
date: 2023-04-02
lastmod: 2026-12-31
toc: true
draft: false
description: "Poznaj możliwości PowerShell Desired State Configuration (DSC), aby zautomatyzować i zarządzać konfiguracjami systemu w celu zapewnienia bezpiecznego i zgodnego środowiska."
tags: ["PowerShell", "DSC", "Zarządzanie konfiguracją", "Automatyzacja", "Windows", "Administracja systemem", "Najlepsze praktyki", "Zgodność", "Bezpieczeństwo", "Infrastruktura", "DevOps", "Konfiguracja serwera", "Testowanie", "Git", "Kontrola źródła", "Przepisy rządowe", "NIST", "CIS", "Dryft konfiguracji", "Zasoby niestandardowe"]
cover: "/img/cover/a-guide-to-using-powershell-desired-state-configuration-dsc-for-configuration-management.webp"
coverAlt: "Kreskówkowy obraz pewnego siebie administratora systemu z peleryną superbohatera, stojącego obok dobrze zorganizowanej szafy serwerowej, trzymającego skrypt PowerShell DSC w jednej ręce i tarczę z logo Windows w drugiej, chroniącego serwery przed dryfem konfiguracji i zagrożeniami bezpieczeństwa."
coverCaption: ""
---

**Przewodnik po używaniu PowerShell Desired State Configuration (DSC) do zarządzania konfiguracją**

______

## Wprowadzenie

PowerShell Desired State Configuration (**DSC**) to potężne i **niezbędne narzędzie** dla administratorów IT i specjalistów DevOps, pozwalające im zautomatyzować wdrażanie i konfigurację systemów Windows i Linux. Ten artykuł zawiera kompleksowy przewodnik po używaniu PowerShell DSC do zarządzania konfiguracją, w tym najlepsze praktyki, przepisy rządowe i przydatne odniesienia.

______

## Pierwsze kroki z PowerShell Desired State Configuration

### Czym jest konfiguracja pożądanego stanu PowerShell?

PowerShell Desired State Configuration (**DSC**) to **język deklaratywny** wbudowany w PowerShell, który umożliwia administratorom automatyzację konfiguracji systemów, aplikacji i usług. Zapewnia **znormalizowany i spójny** sposób zarządzania konfiguracjami i zapewnienia, że systemy pozostaną w pożądanym stanie.

### Instalacja PowerShell DSC

W poniższym przykładzie z IIS użyj **Windows PowerShell 5.1 i DSC 1.1**. Windows PowerShell zawiera DSC. W starszych wersjach Windows użyj [Windows Management Framework 5.1](https://www.microsoft.com/en-us/download/details.aspx?id=54616) tylko wtedy, gdy strona pobierania wymienia twój system i potrzebujesz aktualizacji Windows PowerShell do wersji 5.1.

W nowych konfiguracjach na Windows, Linux lub macOS rozważ **Microsoft DSC v3**. Narzędzie `dsc` odczytuje JSON lub YAML i działa na żądanie bez lokalnego menedżera konfiguracji. Poniższy przykład z IIS używa PowerShell i MOF. Przed przeniesieniem zapoznaj się z [przewodnikiem po zasobach i adapterach DSC v3](https://learn.microsoft.com/en-us/powershell/dsc/overview?view=dsc-3.0).

______

## Tworzenie i stosowanie konfiguracji DSC

### Zapisywanie konfiguracji DSC

Konfiguracja DSC to **skrypt PowerShell** opisujący pożądany stan systemu. Składa się z jednego lub więcej **zasobów DSC**, które definiują ustawienia i właściwości wymagane dla komponentów systemu. Oto przykład prostej konfiguracji DSC, która instaluje rolę Web Server (IIS) na serwerze Windows:

```powershell
Configuration InstallIIS {
    Import-DscResource -ModuleName PSDesiredStateConfiguration

    Node 'localhost' {
        WindowsFeature IIS {
            Ensure = 'Present'
            Name   = 'Web-Server'
        }
    }
}
```
### Stosowanie konfiguracji DSC
Po napisaniu konfiguracji DSC można zastosować ją do systemu docelowego za pomocą polecenia cmdlet **Start-DscConfiguration**. Najpierw należy skompilować skrypt konfiguracyjny, uruchamiając go w PowerShell:

```powershell
InstallIIS
```

Spowoduje to wygenerowanie pliku **MOF** (Managed Object Format) zawierającego skompilowaną konfigurację. Następnie należy zastosować konfigurację do systemu docelowego za pomocą następującego polecenia:

```powershell
Start-DscConfiguration -Path .\InstallIIS -Wait -Verbose
```

## Najlepsze praktyki korzystania z PowerShell DSC

### Modularyzacja konfiguracji

Twórz **modułowe i wielokrotnego użytku** konfiguracje, rozdzielając różne komponenty swojej infrastruktury na **poszczególne zasoby DSC**. Takie podejście pozwala na łatwe **utrzymanie i skalowanie** konfiguracji w miarę rozwoju środowiska.

### Użyj Kontroli Źródła

Zawsze przechowuj konfiguracje DSC i niestandardowe zasoby w **systemie kontroli źródeł**, takim jak Git. Praktyka ta umożliwia śledzenie zmian, współpracę z zespołem i łatwe przywracanie poprzednich wersji konfiguracji w razie potrzeby.

### Testuj swoje konfiguracje

**Testowanie** jest kluczowym aspektem zarządzania konfiguracją. Przed wdrożeniem konfiguracji DSC należy przetestować ją w **środowisku nieprodukcyjnym**, aby upewnić się, że działa zgodnie z oczekiwaniami i nie wprowadza żadnych niezamierzonych konsekwencji. Możesz również użyć narzędzi takich jak [Pester](https://github.com/pester/Pester) do automatycznego testowania konfiguracji DSC.

______

## Przepisy i wytyczne rządowe

### Wytyczne NIST

Narodowy Instytut Standardów i Technologii (NIST) zapewnia wytyczne dotyczące zarządzania konfiguracją systemu. W szczególności publikacja [NIST SP 800-53](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) zawiera sekcję (CM-2) dotyczącą konfiguracji bazowych, istotną dla stosowania DSC. Wytyczne te podkreślają znaczenie utrzymywania, monitorowania i kontrolowania zmian w konfiguracji systemu. PowerShell DSC może pomóc organizacjom w przestrzeganiu tych wytycznych, zapewniając spójny i zautomatyzowany sposób zarządzania konfiguracjami systemu.

### Federalna ustawa z 2014 r. o modernizacji bezpieczeństwa informacji (FISMA) {#federalna-ustawa-o-zarządzaniu-bezpieczeństwem-informacji-fisma}

[Federalna ustawa z 2014 r. o modernizacji bezpieczeństwa informacji (FISMA)](https://www.cisa.gov/topics/cyber-threats-and-advisories/federal-information-security-modernization-act) zobowiązuje agencje federalne do opracowania, udokumentowania i wdrożenia programu bezpieczeństwa informacji obejmującego całą agencję. Użyj PowerShell DSC, aby stosować zatwierdzone ustawienia systemu w ramach zarządzania konfiguracją.
______

## Wnioski

PowerShell Desired State Configuration (DSC) to potężne i elastyczne narzędzie do automatyzacji wdrażania i zarządzania konfiguracjami systemu. Postępując zgodnie z najlepszymi praktykami i przestrzegając przepisów rządowych, możesz zapewnić, że systemy Twojej organizacji pozostaną w pożądanym stanie przy jednoczesnym zachowaniu zgodności. Nie zapomnij skorzystać z zasobów udostępnionych w tym artykule, aby lepiej zrozumieć PowerShell DSC i usprawnić procesy zarządzania konfiguracją.
______

## Referencje

- [Oficjalna dokumentacja PowerShell Desired State Configuration (DSC)](https://learn.microsoft.com/en-us/powershell/dsc/getting-started/wingettingstarted?view=dsc-1.1)
- [NIST SP 800-53 - Security and Privacy Controls for Federal Information Systems and Organizations](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
- [Federalna ustawa z 2014 r. o modernizacji bezpieczeństwa informacji (FISMA)](https://www.cisa.gov/topics/cyber-threats-and-advisories/federal-information-security-modernization-act)
- [Pester - framework testowy PowerShell](https://github.com/pester/Pester)
- [Poradnik dla początkujących: szyfrowanie w celu ochrony danych](https://simeononsecurity.com/articles/a-beginners-guide-to-using-encryption-for-data-protection/)
- [Dobre praktyki instalowania poprawek zabezpieczeń w systemie Windows](https://simeononsecurity.com/articles/best-practices-for-installing-security-patches-on-windows/)




