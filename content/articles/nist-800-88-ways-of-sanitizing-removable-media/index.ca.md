---
title: "NIST SP 800-88 Rev. 2: guia de sanejament de suports"
date: 2023-02-11
lastmod: 2026-12-31
toc: true
draft: false
description: "Tria Clear, Purge o Destroy per a discs durs, SSD i memòries flaix extraïbles. Verifica i documenta el resultat."
tags: ["Sanejament de suports", "NIST SP 800-88", "Discs durs", "SSD", "Memòries USB", "Discs òptics", "Seguretat de les dades"]
cover: "/img/cover/An_image_of_a_person_holding_a_USB_flash_drive_with_a_shreder.webp"
coverAlt: "Una persona sosté una memòria USB prop d’una trituradora"
coverCaption: ""
---

Després d’esborrar fitxers o fer una formatació ràpida, encara es poden recuperar dades sensibles en alguns discs durs, SSD i memòries USB retirats. Com has de sanejar el dispositiu abans de reutilitzar-lo o descartar-lo? Tria **Clear, Purge o Destroy** segons la tecnologia, la sensibilitat de les dades, la destinació i la política de l’organització. La publicació [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) va substituir la revisió 1 el setembre de 2025.

{{< section-alias "per-què-cal-sanejar-els-suports-extraïbles" "tipus-de-destrucció-de-nist-800-88-revision-1" "destrucció-física" "clear" "purge" >}}

## Neteja, purga i destrucció

- **Neteja (Clear).** Aplica tècniques lògiques a totes les ubicacions d’emmagatzematge adreçables per l’usuari. Protegeix contra la recuperació amb tècniques senzilles i no invasives a través de la interfície d’usuari.
- **Purga (Purge).** Fa inviable la recuperació amb tècniques de laboratori d’última generació i deixa el suport potencialment reutilitzable. Dona prioritat a la purga quan sigui possible. Segons el dispositiu, una tècnica aprovada pot emprar una ordre específica de sobreescriptura, l’esborrament de blocs o l’esborrament criptogràfic. Repetir la sobreescriptura des de l’equip amfitrió no converteix la neteja en purga.
- **Destrucció (Destroy).** Fa inviable la recuperació amb tècniques de laboratori d’última generació i impedeix reutilitzar el suport per emmagatzemar dades. Fes servir equips aprovats i un procés adequat per al suport.

La Rev. 2 estableix el marc de decisió i d’avaluació. Per a les tècniques específiques de cada dispositiu, consulta [IEEE 2883](https://standards.ieee.org/ieee/2883/10277/) o una altra norma acceptada per l’organització. Comprova el model exacte i la interfície respecte del procediment aprovat.

## Tria una tècnica segons el suport

- **Disc dur magnètic (HDD).** Si la política accepta la neteja, aplica una sobreescriptura aprovada a totes les ubicacions adreçables per l’usuari. Per a la purga, aplica una tècnica aprovada pròpia del dispositiu amb cobertura documentada de les zones on no arriben les escriptures normals, com els sectors reassignats. La desmagnetització aprovada és una opció per a discs magnètics compatibles si no cal reutilitzar-los.
- **SSD.** L’anivellament del desgast, l’espai de reserva i els blocs reassignats limiten l’abast de les escriptures de l’equip amfitrió. Per a la purga, aplica una tècnica aprovada que admeti el dispositiu, com l’esborrament de blocs o l’esborrament criptogràfic si compleix els requisits. La desmagnetització és ineficaç en els SSD.
- **Memòria USB o targeta de memòria.** Si la política accepta la neteja, fes servir una tècnica aprovada que cobreixi tot l’espai adreçable per l’usuari. Comprova si el dispositiu i la connexió concrets donen accés a una tècnica de purga aprovada. Si la purga és obligatòria i no hi ha cap tècnica aprovada que sigui alhora disponible i verificable, fes servir un procés de destrucció aprovat.
- **Disc òptic.** Si cap tècnica lògica aprovada ofereix la protecció requerida, com en un CD, un DVD o un disc Blu-ray enregistrable una sola vegada, fes servir un procés de destrucció aprovat per a suports òptics.

Aplica l’**esborrament criptogràfic** només si un xifratge adequat ha protegit totes les dades objectiu des del principi o des del darrer sanejament eficaç, i el procés saneja totes les còpies de les claus pertinents, incloses les còpies de seguretat recuperables i les dipositades en custòdia. Comprova les garanties de la implementació i quines claus cobreix. Consulta la [Rev. 2, secció 3.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "conclusió" >}}

## Verifica, valida i documenta

1. **Verifica l’execució.** Comprova l’estat de finalització, els errors, les anomalies i l’estat del dispositiu. Si el destrueixes, inspecciona’n les restes i confirma l’equip emprat.
2. **Valida el resultat.** Decideix si la tècnica i les proves compleixen la protecció requerida. Si la validació falla, mantén el suport sota custòdia controlada i aplica una altra tècnica aprovada o un mètode més rigorós.
3. **Registra la destinació.** Anota l’identificador del dispositiu, el tipus de suport, el mètode, la tècnica, l’operador, la data, les proves de verificació, la decisió de validació i la destinació. Consulta la [Rev. 2, seccions 4.5–4.6 i annex C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Suposa que un SSD amb dades sensibles ha de sortir de la teva organització. Si la política exigeix la purga i el model admet un esborrament de blocs aprovat, registra el resultat de l’ordre i valida la cobertura abans de lliurar el dispositiu. Si el dispositiu indica un error i no queda cap tècnica de purga aprovada, mantén-lo sota custòdia fins a la destrucció aprovada i registra’n la destinació final.

Si una eina ofereix un perfil de sobreescriptura antic, comprova’n la cobertura real i l’aprovació abans de triar un mètode. Consulta la [història dels perfils de sobreescriptura DoD 5220.22-M](/articles/dod-5220.22-m-data-sanitization-summarized/).
