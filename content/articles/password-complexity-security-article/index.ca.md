---
title: "Per què les regles de complexitat de les contrasenyes han quedat obsoletes"
date: 2023-12-18
lastmod: 2026-12-30
toc: true
draft: false
description: "Descobreix per què les regles de complexitat de les contrasenyes perden eficàcia i quines mesures pràctiques milloren la seguretat en línia."
genre: ["Ciberseguretat", "Seguretat de contrasenyes", "Mètodes d'autenticació", "Amenaces en línia", "Educació dels usuaris", "Directrius NIST", "Autenticació moderna", "Consciència sobre el phishing", "Seguretat digital", "Seguretat en línia"]
tags: ["Regles de complexitat de contrasenyes", "Seguretat en línia", "Mètodes d'autenticació", "Directrius NIST", "Ciberseguretat", "Educació dels usuaris", "Consciència sobre el phishing", "Higiene de contrasenyes", "Autenticació de dos factors", "Autenticació biomètrica", "Autenticació sense contrasenya", "Seguretat de contrasenyes", "Seguretat digital", "Consciència dels usuaris", "Amenaces cibernètiques", "Bones pràctiques de contrasenyes", "Autenticació moderna", "Accés segur en línia", "Mesures de seguretat reforçades", "Defensa cibernètica", "Privacitat en línia", "Seguretat d'autenticació", "Vulnerabilitats en línia", "Estratègies de ciberseguretat", "Panorama d'amenaces en línia", "Recomanacions NIST", "Seguretat fàcil d'utilitzar", "Consciència de seguretat", "Seguretat en línia senzilla", "Evolució de la ciberseguretat"]
cover: "/img/cover/password-complexity-security.webp"
coverAlt: "Un cadenat que simbolitza la seguretat moderna."
coverCaption: "Cap a una seguretat moderna"
---

**Les regles de complexitat de les contrasenyes han quedat obsoletes**

Una pregunta recurrent en ciberseguretat és si les regles de complexitat de les contrasenyes encara funcionen. La tecnologia i les amenaces han canviat, així que cal revisar els requisits tradicionals. Aquest article explica per què aquestes regles perden eficàcia i quines alternatives reforcen la seguretat en línia.

______

## Evolució de les regles de complexitat de les contrasenyes

Durant anys, la seguretat en línia ha exigit barrejar majúscules, minúscules, números i símbols. L'objectiu era dificultar que un atacant endevinés la contrasenya. Però el panorama de les amenaces ha canviat molt.

### **El problema de les regles tradicionals de complexitat**

Les regles tradicionals es van crear contra atacs simples. Ara tenen mancances que en redueixen l'eficàcia:

1. **Frustració dels usuaris**: costa recordar contrasenyes complexes. Els usuaris les poden apuntar o triar patrons previsibles, cosa que anul·la l'objectiu de les regles.

2. **Eficàcia limitada**: els atacants fan servir mètodes avançats, com ara la força bruta i la polvorització de contrasenyes, per eludir-les.

3. **Reutilització de contrasenyes**: els usuaris repeteixen contrasenyes en diversos comptes i s'exposen a atacs d'emplenament de credencials.

### **Normes governamentals i complexitat de les contrasenyes**

Les normes governamentals, com les directrius del National Institute of Standards and Technology (NIST), han influït en les polítiques i les bones pràctiques sobre contrasenyes.

La publicació especial NIST SP 800-63-3 recomana polítiques fàcils d'utilitzar i evita la complexitat excessiva. També reconeix que les regles massa estrictes poden crear riscos de seguretat.

[Llegeix la publicació especial NIST SP 800-63-3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-63-3.pdf)

______

## Mètodes d'autenticació moderns

Davant les crítiques a les regles tradicionals, les organitzacions adopten mètodes que combinen més seguretat i comoditat.

### **Autenticació biomètrica**

La **biometria**, com ara les empremtes i el reconeixement facial, ajuda a desbloquejar un dispositiu o un autenticador. El model d'autenticació del NIST exigeix un autenticador físic junt amb la biometria.

### **Autenticació de dos factors (2FA) i multifactor (MFA)**

La 2FA i la MFA afegeixen una capa de protecció. Demanen una cosa que saps, com una contrasenya, i una cosa que tens, com un mòbil o un testimoni de seguretat. Això redueix el risc d'accés no autoritzat.

### **Autenticació sense contrasenya**

**Tria una clau d'accés o de seguretat** per iniciar sessió amb resistència a la pesca de credencials, si el servei ho admet. Els enllaços per correu i els codis SMS també permeten iniciar sessió sense contrasenya, però cap dels dos mètodes resisteix aquests atacs. La [guia del NIST sobre autenticació fora de banda](https://pages.nist.gov/800-63-4/sp800-63b.html#out-of-band) exclou el correu i restringeix els codis de la xarxa telefònica. Prova la recuperació del compte abans de retirar les contrasenyes.

______

## El paper de l'educació i la conscienciació

Els mètodes moderns milloren la seguretat, però l'educació i la conscienciació dels usuaris també són essencials per combatre les amenaces.

### **Formació sobre higiene de contrasenyes**

Les organitzacions han d'ensenyar la importància de les contrasenyes robustes i de no reutilitzar-les. La formació periòdica ajuda a prendre decisions informades.

### **Consciència sobre el phishing**

El phishing continua sent una amenaça habitual. Els usuaris han de reconèixer les tàctiques d'enginyeria social que enganyen les persones perquè revelin informació sensible.

## Directrius actuals per a les polítiques de contrasenyes

**NIST SP 800-63B-4 substitueix l'enllaç antic a SP 800-63-3 que apareix més amunt.** La revisió de 2025 exigeix almenys 15 caràcters per a una contrasenya d'un sol factor. Si forma part de l'autenticació multifactor, el mínim és de vuit caràcters. Els verificadors han d'acceptar almenys 64 caràcters i els espais, bloquejar valors habituals o compromesos i evitar regles de composició. [Llegeix la publicació NIST actual](https://pages.nist.gov/800-63-4/sp800-63b.html).

| Amenaça | Control robust | Per què importa |
|---|---|---|
| **Endevinació en línia** | Límits de freqüència, MFA i bloqueig de contrasenyes filtrades | El servei limita els intents repetits |
| **Emplenament de credencials** | Una contrasenya única per compte | Una filtració no obre altres comptes |
| **Cracking de hashes fora de línia** | Contrasenyes aleatòries llargues i un hash resistent a la memòria | L'atacant treballa sense el límit de freqüència del servei |
| **Phishing** | Claus d'accés o claus de seguretat resistents al phishing | Una contrasenya copiada no supera el segon control |
| **Robatori del dispositiu** | Emmagatzematge xifrat, bloqueig de pantalla i pla de recuperació del compte | L'accés local i la recuperació formen part del model d'amenaces |

**La longitud de la contrasenya no evita el phishing.** NIST afirma que les contrasenyes no són resistents al phishing. Fes servir un gestor per generar una contrasenya aleatòria i única per a cada lloc. Tria una clau d'accés o una clau física de seguretat quan el servei ho permeti. Desa els codis de recuperació en un lloc fora de línia i protegit.

Segueix aquesta llista pràctica:

- Permet contrasenyes i frases de pas llargues. No exigeixis símbols, números o patrons de majúscules si una llista de bloqueig i una política de longitud redueixen millor el risc.
- Rebutja contrasenyes habituals o compromeses. Explica per què s'ha rebutjat un valor sense revelar la llista de bloqueig.
- Exigeix un canvi quan hi hagi proves de compromís. No imposis canvis periòdics segons el calendari.
- Permet enganxar i emplenar automàticament des d'un gestor de contrasenyes.
- Afegeix MFA resistent al phishing als comptes d'administració, finances, correu i recuperació.
- Inclou la recuperació del compte en el disseny de l'autenticació.

L'enllaç antic de NIST de la secció de referències continua sent útil com a context històric. Fes servir SP 800-63B-4 per a les decisions actuals.

## Conclusió

Les regles de complexitat, abans considerades el patró d'or, han quedat antiquades. L'evolució de les amenaces i la necessitat de mesures fàcils d'utilitzar han impulsat mètodes d'autenticació moderns. També tenen reptes, però equilibren millor la seguretat i la comoditat.

Per mantenir la seguretat en línia, les organitzacions han d'adoptar autenticació moderna, formar els usuaris i conscienciar-los sobre els ciberatacs persistents. Protegir els actius digitals i la informació personal exigeix adaptació i vigilància.

______

## Referències

1. [Publicació especial NIST 800-63-3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-63-3.pdf)

Quan la tecnologia avança, també ha d'evolucionar la seguretat en línia. Ja no n'hi ha prou amb confiar només en contrasenyes complexes. Adoptar mètodes d'autenticació moderns i educar els usuaris és el camí cap a un món digital més segur.
