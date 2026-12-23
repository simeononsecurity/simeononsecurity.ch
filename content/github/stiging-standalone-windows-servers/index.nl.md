---
title: "Windows Server STIG-naleving automatiseren met STIG-scripts"
date: 2020-09-09
lastmod: 2026-12-23
description: "Historische STIG-automatisering voor Windows Server 2012 R2, 2016 en 2019 en beoordeling van actuele baselines."
---

## Historisch toepassingsgebied

Het [STIG-script voor zelfstandige Windows-servers](https://github.com/simeononsecurity/Standalone-Windows-Server-STIG-Script) is een historische referentie voor het automatiseren van beveiligingsinstellingen op oudere zelfstandige servers. De README vermeldt deze baselines voor het besturingssysteem:

- Windows Server 2012 R2: STIG V3R2
- Windows Server 2016: STIG V2R2
- Windows Server 2019: STIG V2R2

Dit zijn historische revisies, geen actuele baselines of bewijs van compatibiliteit met Windows Server 2022 of 2025. Gebruik de afzonderlijke automatisering voor Windows 10/11-clients niet op een server.

## Actuele vereisten beoordelen

Security Technical Implementation Guides (STIG's) beschrijven configuratievereisten voor specifieke producten en versies. Automatisering vermindert herhaald configuratiewerk, maar een voltooid script bewijst geen naleving. Beoordeel instellingen die van toepassing zijn op de serverrollen, hardware, geïnstalleerde toepassingen en het beveiligingsbeleid.

- Raadpleeg de [STIG-catalogus van het DoD](https://www.cyber.mil/stigs) voor de actuele vereisten en revisies.
- Controleer de editie van het besturingssysteem en de status van beveiligingsupdates aan de hand van het [levenscyclusbeleid van Microsoft](https://learn.microsoft.com/en-us/lifecycle/).
- Vergelijk instellingen met de [Microsoft Security Compliance Toolkit](https://www.microsoft.com/en-us/download/details.aspx?id=55319). Een Microsoft-baseline vervangt de toepasselijke STIG niet.

## Voordat u configuratiewijzigingen toepast

1. Controleer de serverspecifieke broncode en elke beleidswijziging. Voer een gedownload script niet rechtstreeks uit.
2. Maak back-ups van bestaand beleid en gegevens en stel een herstelplan op.
3. Test vóór productie-implementatie in een geïsoleerde omgeving die overeenkomt met de doelserver.
4. Controleer na goedgekeurde implementatie de werking van de diensten en elke STIG-controle. Leg uitzonderingen en handmatige controles afzonderlijk vast.

Het historische script is geen geverifieerde installatiehandleiding voor moderne Windows Server-versies en garandeert geen naleving.
