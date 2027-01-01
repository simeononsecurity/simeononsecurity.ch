---
title: "Protegeix les aplicacions web amb OWASP ASVS"
date: 2023-04-03
lastmod: 2027-01-01
toc: true
draft: false
description: "Utilitza OWASP ASVS per organitzar els requisits de seguretat, les proves i les evidències de verificació de les aplicacions web."
tags: ["seguretat de les aplicacions web", "OWASP", "ASVS", "seguretat de les aplicacions", "estàndards de seguretat", "ciberseguretat", "gestió de vulnerabilitats", "programació segura", "proves de penetració", "modelatge d'amenaces", "controls de seguretat", "avaluació de seguretat", "proves de seguretat automatitzades", "proves de seguretat manuals", "cicle de desenvolupament segur", "bones pràctiques de seguretat", "seguretat de les dades", "gestió del risc", "compliment", "seguretat de la informació"]
cover: "/img/cover/An_armored_shield_featuring_the_letters_ASVS_in_bold.webp"
coverAlt: "Un escut blindat amb les lletres ASVS en negreta protegeix una aplicació web situada al darrere."
coverCaption: ""
---

**Com protegir les aplicacions web amb l'OWASP Application Security Verification Standard**

______

## Introducció

L'**OWASP Application Security Verification Standard (ASVS)** és un marc complet per protegir les aplicacions web. Defineix bones pràctiques i ofereix als desenvolupadors i als professionals de seguretat un full de ruta clar per crear i mantenir aplicacions web segures. Aquest article explica com implementar l'ASVS per reforçar la seguretat de les aplicacions.

______

## Entendre l'OWASP ASVS

OWASP ASVS és un projecte comunitari que defineix un estàndard de seguretat per a aplicacions web. L’estàndard fixa **tres nivells de verificació**. Trieu el nivell segons el risc de l’aplicació i fixeu la versió que fareu servir per avaluar-la. La [versió 5.0.0 d’OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) es va publicar el 30 de maig de 2025.

______

## Els tres nivells de verificació {#els-quatre-nivells-de-verificació}

### Nivell 1: Oportunista

Aquest nivell ofereix una base de seguretat per a aplicacions de risc baix. Feu servir **proves de seguretat automatitzades** per trobar vulnerabilitats habituals i verifiqueu els requisits aplicables que l’escàner no pugui avaluar.

### Nivell 2: Estàndard

El nivell 2 cobreix una base àmplia de requisits de seguretat d’aplicacions. Combineu les eines automàtiques amb **proves de seguretat manuals** si un requisit exigeix revisar el codi, el disseny o la configuració.

### Nivell 3: Avançat

El nivell 3 afegeix **requisits d’alta garantia** per a aplicacions amb necessitats de seguretat més elevades. Trieu les evidències adequades per a cada requisit, com ara revisió de codi, proves de penetració autoritzades o modelatge d’amenaces.

### Evidències en sistemes de risc alt {#nivell-4-màxim}

Si l’aplicació tracta dades molt sensibles o dona suport a infraestructures crítiques, documenteu com heu verificat els **requisits del nivell 3** aplicables. Anoteu per separat les comprovacions addicionals que indiqui l’avaluació de riscos. Incloeu la versió i l’identificador del requisit amb cada resultat, per exemple **`v5.0.0-1.2.5`**, perquè es pugui consultar l’edició correcta.

______

## Implementar OWASP ASVS a la vostra aplicació web

### Pas 1: Determineu el perfil de risc de l'aplicació

Identifiqueu les **amenaces i els riscos** associats amb l'aplicació per triar el nivell de verificació ASVS adequat. Tingueu en compte el tipus de dades que gestiona, l'impacte potencial d'una bretxa de seguretat i els requisits normatius.

### Pas 2: Reviseu els requisits d'ASVS

Familiaritzeu-vos amb els requisits ASVS del nivell de verificació escollit. El [repositori d'ASVS a GitHub](https://github.com/OWASP/ASVS) detalla cada requisit i els controls de seguretat associats.

### Pas 3: Integreu la seguretat en el procés de desenvolupament

Incorporeu bones pràctiques de seguretat durant tot el cicle de desenvolupament, des del disseny i la programació fins a les proves i el desplegament. Feu servir [OWASP ZAP](https://www.zaproxy.org/) per automatitzar les proves de seguretat i [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/) per detectar vulnerabilitats en biblioteques de tercers.

### Pas 4: Feu avaluacions de seguretat

Feu avaluacions manuals, com ara revisions del codi i proves de penetració, per validar els controls de seguretat de l'aplicació. Col·laboreu amb professionals de seguretat o contracteu una empresa externa per fer una avaluació exhaustiva.

#### Pas 5: Manteniu i milloreu la seguretat

Superviseu i actualitzeu contínuament la postura de seguretat de l'aplicació. Reviseu i actualitzeu els controls periòdicament per respondre a noves amenaces i vulnerabilitats.

______

## Conclusió

OWASP ASVS proporciona un marc sòlid per protegir les aplicacions web. La seva implementació ajuda a identificar i corregir vulnerabilitats aviat en el cicle de desenvolupament i a mantenir l'aplicació segura durant tota la seva vida útil. Seguiu aquests passos per reforçar la seguretat de les aplicacions web i protegir les dades dels usuaris.

### Referències

- [OWASP ASVS a GitHub](https://github.com/OWASP/ASVS)
- [OWASP ZAP](https://www.zaproxy.org/)
- [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/)
- [NIST Special Publication 800-53](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
