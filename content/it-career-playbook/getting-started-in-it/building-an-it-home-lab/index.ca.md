---
title: "Construir un laboratori domèstic d'IT el 2026"
draft: false
toc: true
date: 2026-07-22
lastmod: 2026-12-08
description: "El 2026, un laboratori domèstic d'IT ben documentat és el més important que pots construir per a la teva carrera. Les certificacions són caselles. El teu laboratori demostra que saps fer la feina de debò."
tags: ["laboratori domèstic d'IT 2026", "construir un laboratori domèstic d'IT", "carrera amb laboratori domèstic", "portafolis d'IT amb laboratori domèstic", "laboratori domèstic amb Proxmox", "laboratori domèstic per a cercadors de feina", "configuració de laboratori d'IT", "documentació del laboratori domèstic per a la carrera", "laboratori domèstic a GitHub", "prova de treball en la carrera d'IT"]
coverAlt: "Una configuració moderna de laboratori domèstic d'IT amb diversos servidors i una estació de treball, amb màquines virtuals a les pantalles i un monitor de paret que mostra quadres de comandament de monitoratge, tot sobre un fons fosc."
coverCaption: ""
cover: "/img/cover/it-home-lab-setup-2026-portfolio.webp"
---

[Fes clic aquí per tornar al manual de carrera d'IT](/it-career-playbook-start/)

**Un laboratori domèstic ben gestionat i documentat és la cosa més important que pots construir per a la teva carrera d'IT el 2026.** No una certificació. No un títol. No una recomanació de LinkedIn. Un entorn real, en funcionament i documentat que demostra que has desplegat sistemes, els has trencat, els has arreglat, els has automatitzat i has après de cada incident. *En l'era dels currículums generats per IA i la inflació de credencials, el laboratori domèstic és l'única cosa que no es pot falsificar.*

## Per què el laboratori domèstic importa més que mai el 2026

**La IA ha canviat com és algú «qualificat».** L'IA generativa pot escriure un currículum convincent per a qualsevol. Les eines de tutoria amb IA poden ajudar algú a aprovar un examen de CompTIA sense tocar mai maquinari real. Els responsables de contractació han vist el resultat: una allau de candidats que saben descriure com funciona una cosa però no saben resoldre-la quan falla en un sistema en directe.

El laboratori domèstic ho talla directament. Quan seu en una entrevista i descrius:

- «El meu clúster de Proxmox va tenir un esdeveniment de corrupció del pool d'emmagatzematge després d'un scrub ZFS fallit. Aquí explico com el vaig diagnosticar, com vaig restaurar des de la còpia de seguretat i com vaig escriure el postmortem.»
- «Vaig automatitzar el 90% del meu aprovisionament d'usuaris amb Ansible i Vault. Aquí tens el repositori.»
- «Vaig executar un SIEM Wazuh amb regles de detecció personalitzades i vaig documentar tres cicles d'ajust de falsos positius.»

...això és una cosa que cap IA va escriure per tu. Els entrevistadors ho saben. El laboratori domèstic és la teva prova de treball.

## El canvi de mentalitat: el laboratori com a pràctica contínua

No construeixis un laboratori domèstic una vegada per a una certificació i l'abandonis. Aquest és el model mental equivocat. Pensa en el laboratori com el teu entorn permanent de pràctica professional: una cosa a la qual afegeixes, trenques, reconstrueixes, documentes i evoluciones contínuament al llarg de la teva carrera.

Els millors laboratoris domèstics del 2026 s'assemblen a això:

- **Sempre en funcionament**: els serveis estan actius, monitorats i enviant alertes.
- **Documentat contínuament**: cada canvi important es documenta amb un runbook o un informe d'incident.
- **Amb control de versions**: les configuracions d'infraestructura i els scripts viuen en un repositori de git.
- **Referenciat públicament**: el teu GitHub o lloc de portafolis enllaça la documentació i els diagrames d'arquitectura.
- **Trencat i arreglat deliberadament**: introdueixes falles a propòsit per practicar la resposta a incidents.

## Què construir (segons l'objectiu de carrera)

### Via de suport d'IT / administració de sistemes

| Component | Què construir | Per què importa |
|---|---|---|
| **Hipervisor** | Clúster de Proxmox VE (2–3 nodes) | L'experiència amb diversos nodes és com s'assembla la producció |
| **Active Directory** | Domini de Windows Server 2022 amb GPO, estructura d'OU i polítiques de grup | AD és a totes les empreses, coneix-lo a fons |
| **Servidors Linux** | Màquines virtuals d'Ubuntu i Rocky Linux amb serveis reals (Nginx, Samba, SSH endurit) | Linux és a tot |
| **Monitoratge** | Pila Zabbix o Grafana + Prometheus que monitora totes les màquines virtuals | L'observabilitat és una habilitat necessària |
| **Còpia de seguretat** | Veeam o Proxmox Backup Server amb procediments de restauració provats | Les còpies no provades no són còpies |
| **Tiquets** | Freshdesk o osTicket en una màquina virtual | Practica el flux de treball en què viuràs a la feina |
| **Xarxa** | VLAN, tallafoc pfSense o OPNsense, commutador gestionat, IDS | Segmentació real de xarxa i anàlisi de trànsit |

### Via de núvol / DevOps

| Component | Què construir | Per què importa |
|---|---|---|
| **IaC** | Recursos d'AWS o Azure gestionats amb Terraform en un compte de nivell gratuït | IaC és ara la base, no saber-ho és un senyal d'alarma |
| **CI/CD** | Pipeline de GitHub Actions o GitLab CI per a almenys un servei desplegat | Els pipelines automatitzats són el mínim |
| **Contenidors** | Laboratori de Docker Compose que avança cap a k3s o K8s | L'orquestració de contenidors és necessària a la majoria d'empreses de núvol |
| **Monitoratge** | Nivell gratuït de Datadog o Prometheus/Grafana autoallotjat | No enviïs res que no puguis observar |
| **Gestió de secrets** | HashiCorp Vault | Les credencials incrustades als repositoris acabaran amb les entrevistes |

### Via de seguretat

| Component | Què construir | Per què importa |
|---|---|---|
| **SIEM** | Wazuh o Security Onion recollint de tots els actius del laboratori | La fatiga d'alertes i l'ajust és la feina real |
| **Escaneig de vulnerabilitats** | OpenVAS o Tenable Nessus Essentials | Fes escaneigs periòdics, documenta i corregeix les troballes |
| **Laboratori d'atac** | VLAN aïllada amb Metasploitable i DVWA per practicar atacs | La consciència ofensiva fa millors defensors |
| **Tallafoc/IDS** | Suricata a OPNsense amb regles personalitzades | Escriure regles és una habilitat diferenciadora |
| **Intel·ligència d'amenaces** | MISP o OpenCTI consumint fonts públiques d'amenaces | La integració d'intel·ligència d'amenaces és una habilitat sènior que a la majoria de júniors els falta |

## El sistema de documentació que et fa contractar

La documentació del teu laboratori domèstic és tan important com el laboratori mateix. Un error habitual: construir un entorn complex però no deixar res per escrit. La documentació és el que comparteixes a les entrevistes, el que referencies al currículum i el que publiques per construir credibilitat.

Estructura la documentació perquè inclogui:

1. **Diagrama d'arquitectura**: un diagrama de xarxa o sistema que mostra cada component, VLAN i connexió. Fes servir draw.io o Excalidraw, exporta com a PNG i fes commit a GitHub.
2. **Inventari de serveis**: una taula de cada servei en funcionament, la seva funció, el seu amfitrió i el seu estat actual.
3. **Runbooks**: procediments pas a pas per a tasques habituals (restauració de còpies, restabliment de contrasenyes, renovació de certificats, afegir una màquina virtual nova).
4. **Informes d'incident**: per a cada falla o mala configuració important, escriu un postmortem breu: què va passar, què vas fer, què vas aprendre i què vas canviar.
5. **Registre de canvis**: un registre continu dels canvis importants de l'entorn amb dates i justificació.

**Posa tot això en un repositori públic de GitHub.** Enllaça'l des del currículum i el perfil de LinkedIn. Aquest és el teu portafolis.

## Maquinari per començar

No necessites maquinari car per construir un laboratori domèstic útil. Un mínim realista:

| Opció | Cost | Què obtens |
|---|---|---|
| **Una estació de treball SFF Dell/HP usada** | 100–200 $ | 16–32 GB de RAM, prou per a 5–8 màquines virtuals, Proxmox d'un sol node |
| **Dues estacions de treball SFF** | 200–400 $ | Clúster mini de Proxmox amb pràctica de migració en directe |
| **Servidor empresarial usat (R730/R720)** | 150–400 $ | RAM ECC completa, RAID, IPMI, experiència real de centre de dades |
| **Clúster de Raspberry Pi** | 150–300 $ | Laboratori de Kubernetes basat en ARM, baix consum |
| **Commutador gestionat** | 30–80 $ usat | Pràctica de VLAN, ports trunk, STP, experiència real de commutació |

Els nivells gratuïts de núvol (AWS, Azure, GCP) complementen el maquinari físic. Fes servir el nivell gratuït d'AWS per a qualsevol cosa que requereixi serveis específics de núvol. Mantén el laboratori físic per a la feina de xarxa, AD i emmagatzematge.

## Què evitar

- **No posis mai còpies de seguretat no provades en un runbook.** Prova cada procediment de restauració abans d'escriure'l. Un runbook que diu «restaura des de la còpia de seguretat» quan la còpia no s'ha verificat és una responsabilitat.
- **No executis serveis a la xarxa del teu proveïdor d'Internet exposats a Internet** sense un proxy invers, regles de tallafoc adequades i fail2ban o equivalent. La pràctica de seguretat comença al teu propi laboratori.
- **No documentis només el camí feliç.** Als entrevistadors els interessen les falles i les recuperacions. Documenta els incidents amb honestedat.

## Propers passos

- [És una bona carrera la d'IT?](/it-career-playbook/getting-started-in-it/is-it-a-good-career/)
- [Recursos de formació en línia d'IT](/it-career-playbook/getting-started-in-it/it-training-resources-online/)
- [Inici del manual de carrera d'IT](/it-career-playbook-start/)
