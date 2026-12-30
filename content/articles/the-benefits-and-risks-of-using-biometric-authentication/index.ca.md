---
title: "Avantatges i riscos de l'autenticació biomètrica per al control d'accés"
date: 2023-04-01
lastmod: 2026-12-29
toc: true
draft: false
description: "Avalua l'autenticació biomètrica segons la precisió, la privadesa, el risc de suplantació, l'accés alternatiu, l'emmagatzematge de dades i els controls pràctics d'implementació."
tags: ["autenticació biomètrica", "control d’accés", "seguretat", "privadesa", "protecció de dades", "RGPD", "HIPAA", "falsos positius", "falsos negatius", "autenticació multifactor", "proves del sistema", "polítiques de seguretat", "eficiència", "comoditat", "identitat única", "fluxos de treball simplificats", "vulnerabilitats", "mitigació de riscos", "experiència d’usuari", "ciberseguretat"]
cover: "/img/cover/Animated_illustration_of_a_persons_hand_using_a_fingerprint.webp"
coverAlt: "Il·lustració animada d'una mà que fa servir un lector d'empremtes per accedir a una zona protegida, amb una cara i un iris visibles al fons."
coverCaption: ""
---

**Avantatges i riscos de l'autenticació biomètrica per al control d'accés**

______

## Introducció a l'autenticació biomètrica

L'**autenticació biomètrica** és un procés de seguretat que utilitza les característiques biològiques úniques d'una persona per verificar-ne la identitat. Alguns exemples són **l'escaneig d'empremtes dactilars, el reconeixement facial, l'escaneig de l'iris i el reconeixement de veu**. Aquests mètodes s'han popularitzat en el control d'accés durant els darrers anys per la seguretat i la comoditat que se'ls atribueixen.

______

## Avantatges de l'autenticació biomètrica en la gestió dels accessos

### Més seguretat

L'**autenticació biomètrica** redueix la dependència de contrasenyes o PINs que els usuaris poden oblidar o revelar. La seguretat depèn del sensor, de les regles d'emparellament, de la resistència al frau i de la solidesa del procediment alternatiu.

### Millor experiència d'usuari

L'**autenticació biomètrica** simplifica l'accés rutinari quan les persones ho aconsegueixen al primer intent. Els usuaris dediquen menys temps a introduir contrasenyes o presentar una fitxa. Maintain one approved alternate method available for enrollment problems and lockouts.

### Fluxos de treball més senzills

Amb l'autenticació biomètrica, les empreses poden simplificar els processos de control d'accés, augmentar l'eficiència i reduir els costos administratius.

______

## Riscos i reptes de l'autenticació biomètrica en la gestió dels accessos

### Problemes de privadesa

Les dades biomètriques són molt sensibles i personals. Si no es protegeixen adequadament, es poden utilitzar indegudament o robar, cosa que pot provocar greus violacions de la privadesa.

### Emmagatzematge i seguretat de les dades

Les organitzacions han de garantir que les dades biomètriques s’emmagatzemin de manera segura i d’acord amb les **normatives de protecció de dades** aplicables, com ara el [RGPD](https://gdpr.eu/) i la [HIPAA](https://www.hhs.gov/hipaa/index.html). Això pot ser difícil i costós d’implementar.

### Falsos positius i falsos negatius

Cap sistema d'autenticació biomètrica no és perfecte. Sempre hi ha la possibilitat de **falsos positius** (donar accés a usuaris no autoritzats) i **falsos negatius** (denegar l'accés a usuaris autoritzats). Això pot provocar incidents de seguretat o molèsties als usuaris.

______

## Bones pràctiques per implementar l'autenticació biomètrica

### Autenticació multifactor

Per reduir els riscos, es recomana combinar l'autenticació biomètrica amb altres factors d'autenticació, com ara contrasenyes, PIN o tokens físics.

### Proves i actualitzacions regulars del sistema

Assegura't de provar i actualitzar regularment els sistemes d'autenticació biomètrica per corregir vulnerabilitats i millorar-ne la precisió.

### Polítiques de privadesa i seguretat

Elabora i aplica polítiques clares de privadesa i seguretat per a les dades biomètriques. Inclou-hi l'emmagatzematge segur, el control d'accés i la retenció de dades.

### Llista de comprovacions pilot per a una porta

Comenceu amb **una entrada amb personal** i un grup petit de voluntaris autoritzats. Maintain one existing badge access available. Registreu el model del lector, la versió de programari, el límit de reintentos i les dates del pilot. El responsable d'accés de la porta ha d'aprovar els límits d'acceptació abans de les proves.
| Comprovació pilot | Què verificar |
|---|---|
| **Registre fallit** | Registreu quants voluntaris no aconsegueixen registrar-se després dels reintents permesos. Compteu els registres fallits per separat dels intents d'entrada rebutjats. Oferiu immediatament el camí de fitxa aprovat i verifiqueu que la persona entra amb l'accés correcte. |
| **Rebuig fals** | Proveu els voluntaris registrats en condicions normals d'entrada. Registreu per separat els primers intents genuïns, els rebuigs i els reintents. Calculeu la taxa de rebuig al primer intent com a primers intents rebutjats dividit pels primers intents genuïns. Registreu els recomptes al costat de la taxa. |
| **Accés alternatiu** | Simuleu la indisponibilitat del lector durant un exercici amb personal. Mantén operatives les rutes d'evacuació d'emergència. Verifiqueu que un voluntari autoritzat entra amb la fitxa existent o una comprovació d'identitat aprovada amb personal. Utilitzeu una identitat de prova sense accés per verificar que el personal denega l'entrada. Registreu el temps des de l'intent fallit fins a la restauració de l'accés. |
| **Responsabilitat de recuperació** | Assigneu a Seguretat d'Instal·lacions la responsabilitat de l'accés a la porta i la verificació d'identitat. Assigneu a l'administrador del sistema la reparació del lector o el registre de l'usuari després de la verificació. Obriu un cas de recuperació en l'exercici i confirmeu que tots dos equips registren la comprovació d'identitat, el traspàs, la resolució i el tancament. Registreu el contacte fora d'horari. |

Utilitzeu **codis de participant** als registres del pilot. Maintain one raw biometric samples out of the results. Al final, elimineu les plantilles pilot segons la política de retenció acordada i registreu la destinació.

**Exemple de decisió.** Un pilot requereix com a mínim un **90% de registre** i com a màxim un **5% de rebuigs falsos en primers intents genuïns**. Si 18 de 20 voluntaris es registren i els voluntaris registrats reben 4 rebuigs falsos en 100 primers intents, registreu dos fracassos de registre i una taxa de rebuig fals del 4%. Les dues taxes compleixen els límits de l'exemple. Requeniu que la comprovació alternativa i l'exercici de recuperació passin abans d'ampliar. Un pilot petit no estableix una taxa d'error a tot el sistema.

Procediu només si els **resultats de registre i rebuig** compleixen els límits preestablerts, la comprovació alternativa aprovada funciona i els responsables de recuperació completen l'exercici. Si alguna porta falla, maintain one badge access as the default i repetiu les comprovacions afectades després de la correcció.

______

## Conclusió

L'autenticació biomètrica per al control d'accés ofereix molts avantatges, com ara més seguretat i una millor experiència d'usuari. També presenta riscos i reptes que les organitzacions han de resoldre per protegir la privadesa i la seguretat de les dades biomètriques dels usuaris. Si apliquen bones pràctiques, les empreses poden aprofitar l'autenticació biomètrica i reduir els riscos potencials.

______

## Referències

1. [RGPD, Reglament general de protecció de dades](https://gdpr.eu/)
2. [HIPAA, Llei de portabilitat i responsabilitat de les assegurances mèdiques](https://www.hhs.gov/hipaa/index.html)
