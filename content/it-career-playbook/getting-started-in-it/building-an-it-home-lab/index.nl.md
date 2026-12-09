---
title: "Een IT-homelab bouwen in 2026"
draft: false
toc: true
date: 2026-07-22
lastmod: 2026-12-08
description: "In 2026 is een goed gedocumenteerd IT-homelab het belangrijkste dat je voor je carrière kunt bouwen. Certificeringen zijn afvinklijstjes. Je homelab bewijst dat je het werk echt kunt doen."
tags: ["IT-homelab voor 2026", "IT-homelab bouwen", "homelab-carrière", "homelab als IT-portfolio", "homelab met Proxmox", "homelab voor werkzoekenden", "IT-lab opzetten", "homelab-documentatie carrière", "homelab op GitHub", "IT-carrière bewijs van werk"]
coverAlt: "Een moderne IT-homelab-opstelling met meerdere servers en een werkstation, met virtuele machines op schermen en een wandmonitor met monitoringdashboards, alles tegen een donkere achtergrond."
coverCaption: ""
cover: "/img/cover/it-home-lab-setup-2026-portfolio.webp"
---

[Klik hier om terug te gaan naar het IT Career Playbook](/it-career-playbook-start/)

**Een goed beheerd en gedocumenteerd homelab is het belangrijkste dat je in 2026 voor je IT-carrière kunt bouwen.** Geen certificering. Geen diploma. Geen LinkedIn-aanbeveling. Een echte, draaiende, gedocumenteerde omgeving die bewijst dat je systemen hebt uitgerold, ze hebt gesloopt, gerepareerd, geautomatiseerd en van elk incident hebt geleerd. *In een tijd van AI-gegenereerde cv's en diploma-inflatie is het homelab het enige dat je niet kunt faken.*

## Waarom het homelab in 2026 meer telt dan ooit

**AI heeft veranderd hoe "gekwalificeerd" eruitziet.** Generatieve AI schrijft voor iedereen een overtuigend cv. AI-hulpmiddelen voor examentraining helpen iemand een CompTIA-examen te halen zonder ooit echte hardware aan te raken. Wervingsmanagers zien het resultaat: een stroom sollicitanten die kan uitleggen hoe iets werkt, maar het niet kan oplossen wanneer het op een live systeem stukgaat.

Het homelab snijdt daar direct doorheen. Wanneer je in een sollicitatiegesprek zit en vertelt:

- "Mijn Proxmox-cluster had een corruptie in de opslagpool na een mislukte ZFS-scrub. Zo heb ik het gediagnosticeerd, uit de back-up hersteld en de postmortem geschreven."
- "Ik heb 90% van mijn gebruikerprovisionering geautomatiseerd met Ansible en Vault. Hier is de repo."
- "Ik draaide een Wazuh SIEM met eigen detectieregels en documenteerde drie rondes voor het afstellen van false positives."

...dat heeft geen AI voor je geschreven. Interviewers weten dat. Het homelab is je bewijs van werk.

## De mentaliteitsverandering: homelab als doorlopende oefening

Bouw geen homelab voor één certificering en laat het daarna liggen. Dat is het verkeerde model. Zie het homelab als je permanente professionele oefenomgeving: iets waar je continu aan toevoegt, wat je sloopt, herbouwt, documenteert en laat groeien tijdens je hele carrière.

De beste homelabs in 2026 zien er zo uit:

- **Draait altijd**: diensten zijn live, gemonitord en sturen meldingen.
- **Continu gedocumenteerd**: elke grote wijziging staat in een runbook of incidentrapport.
- **Versiebeheerd**: infrastructuurconfiguraties en scripts staan in een git-repo.
- **Publiek te vinden**: je GitHub of portfoliopagina linkt naar de documentatie en architectuurdiagrammen.
- **Bewust stukgemaakt en gerepareerd**: je voert opzettelijk storingen in om incidentrespons te oefenen.

## Wat je bouwt (per carrièredoel)

### Richting IT-support en systeembeheer

| Onderdeel | Wat je bouwt | Waarom het telt |
|---|---|---|
| **Hypervisor** | Proxmox VE-cluster (2 tot 3 nodes) | Ervaring met meerdere nodes laat zien hoe productie eruitziet |
| **Active Directory** | Windows Server 2022-domein met GPO's, OU-structuur en groepsbeleid | AD staat in elk bedrijf, ken het door en door |
| **Linux-servers** | Ubuntu- en Rocky Linux-VM's met echte diensten (Nginx, Samba en beveiligde SSH) | Linux zit overal in |
| **Monitoring** | Zabbix of een Grafana plus Prometheus-stack die alle VM's monitort | Observability is een vereiste vaardigheid |
| **Back-up** | Veeam of Proxmox Backup Server met geteste herstelprocedures | Ongeteste back-ups zijn geen back-ups |
| **Ticketing** | Freshdesk of osTicket op een VM | Oefen de workflow waarin je op je werk leeft |
| **Netwerk** | VLAN's, pfSense- of OPNsense-firewall, managed switch en IDS | Echte netwerksegmentatie en verkeersanalyse |

### Richting cloud en DevOps

| Onderdeel | Wat je bouwt | Waarom het telt |
|---|---|---|
| **IaC** | Terraform-beheerde AWS- of Azure-resources in een gratis account | IaC is nu de basis, het niet kennen is een rode vlag |
| **CI/CD** | GitHub Actions- of GitLab CI-pipeline voor minstens één uitgerolde dienst | Geautomatiseerde pipelines zijn het minimum |
| **Containers** | Docker Compose-lab dat doorgroeit naar k3s of K8s | Containerorkestratie is vereist bij de meeste cloudbedrijven |
| **Monitoring** | Datadog gratis tier of zelf gehoste Prometheus en Grafana | Lever niets wat je niet kunt observeren |
| **Secretsbeheer** | HashiCorp Vault | Hardgecodeerde inloggegevens in je repo's beëindigen sollicitatiegesprekken |

### Richting security

| Onderdeel | Wat je bouwt | Waarom het telt |
|---|---|---|
| **SIEM** | Wazuh of Security Onion die van alle homelab-assets verzamelt | Alertmoeheid en afstellen zijn het echte werk |
| **Kwetsbaarheidsscans** | OpenVAS of Tenable Nessus Essentials | Draai regelmatige scans, documenteer en verhelp bevindingen |
| **Aanvalslab** | Geïsoleerd VLAN met Metasploitable en DVWA voor geoefende aanvallen | Offensief bewustzijn maakt betere verdedigers |
| **Firewall en IDS** | Suricata op OPNsense met eigen regels | Regels schrijven is een onderscheidende vaardigheid |
| **Threat intel** | MISP of OpenCTI die publieke threatfeeds gebruikt | Threatintel-integratie is een seniorvaardigheid die de meeste junioren missen |

## Het documentatiesysteem dat je aan een baan helpt

De documentatie van je homelab is net zo belangrijk als het lab zelf. Een veelgemaakte fout: een complexe omgeving bouwen en niets opschrijven. De documentatie is wat je in gesprekken deelt, op je cv noemt en publiek plaatst om geloofwaardigheid op te bouwen.

Structureer je documentatie met:

1. **Architectuurdiagram**: een netwerk- of systeemdiagram met elk component, elke VLAN en elke verbinding. Gebruik draw.io of Excalidraw, exporteer als PNG en commit naar GitHub.
2. **Diensteninventaris**: een tabel met elke draaiende dienst, het doel, de host en de huidige status.
3. **Runbooks**: stapsgewijze procedures voor gewone taken (back-up herstellen, wachtwoord resetten, certificaat verlengen, een nieuwe VM toevoegen).
4. **Incidentrapporten**: schrijf voor elke grote storing of foutconfiguratie een korte postmortem: wat er gebeurde, wat je deed, wat je leerde en wat je wijzigde.
5. **Wijzigingslogboek**: een doorlopend logboek van grote wijzigingen in de omgeving met datums en redenen.

**Zet dit alles in een publieke GitHub-repository.** Link ernaar vanaf je cv en je LinkedIn-profiel. Dit is je portfolio.

## Hardware om mee te beginnen

Je hebt geen dure hardware nodig voor een bruikbaar homelab. Een realistisch minimum:

| Optie | Kosten | Wat je krijgt |
|---|---|---|
| **Eén gebruikte Dell- of HP-SFF-workstation** | $100 tot $200 | 16 tot 32 GB RAM, genoeg voor 5 tot 8 VM's, Proxmox op één node |
| **Twee SFF-workstations** | $200 tot $400 | Mini Proxmox-cluster met oefening in live migratie |
| **Gebruikte bedrijfsserver (R730 of R720)** | $150 tot $400 | Volledig ECC-geheugen, RAID en IPMI, echte datacenterervaring |
| **Raspberry Pi-cluster** | $150 tot $300 | ARM-gebaseerd Kubernetes-lab met laag stroomverbruik |
| **Managed switch** | $30 tot $80 gebruikt | VLAN-oefening, trunkpoorten, STP en echte switchingervaring |

Gratis cloudtiers (AWS, Azure, GCP) vullen fysieke hardware aan. Gebruik de AWS Free Tier voor alles wat cloudspecifieke diensten vraagt. Houd het fysieke homelab voor netwerk, AD en opslag.

## Wat je vermijdt

- **Zet nooit ongeteste back-ups in een runbook.** Test elke herstelprocedure voordat je die opschrijft. Een runbook dat zegt "herstel uit back-up" terwijl de back-up niet is geverifieerd, is een risico.
- **Draai geen diensten op het netwerk van je provider die openstaan voor internet** zonder reverse proxy, goede firewallregels en fail2ban of gelijkwaardig. Veiligheidspraktijk begint in je eigen lab.
- **Documenteer niet alleen het gelukkige pad.** Interviewers zijn geïnteresseerd in de storingen en het herstel. Documenteer incidenten eerlijk.

## Volgende stappen

- [Is IT een goede carrière?](/it-career-playbook/getting-started-in-it/is-it-a-good-career/)
- [IT-trainingsbronnen online](/it-career-playbook/getting-started-in-it/it-training-resources-online/)
- [Startpagina IT Career Playbook](/it-career-playbook-start/)
