---
title: "Sobreescriptura DoD 5220.22-M i sanejament actual de suports"
date: 2023-02-12
lastmod: 2026-12-31
toc: true
draft: false
description: "Què era el perfil de sobreescriptura DoD 5220.22-M i com triar i verificar un sanejament de suports actual."
tags: ["DoD 5220.22-M", "Sanejament de suports", "NISPOM", "NIST SP 800-88", "Sobreescriptura de dades", "Seguretat de les dades"]
cover: "/img/cover/An_image_of_a_hard_drive_being_securely_erased_using_data.webp"
coverAlt: "Un disc dur amb un símbol d’esborrament segur de dades"
coverCaption: ""
---

La teva eina d’esborrament de discs ofereix un perfil **DoD 5220.22-M**. Convé fer-lo servir abans de donar sortida a una unitat retirada? L’etiqueta identifica un perfil històric de sobreescriptura. Tria la tècnica segons el dispositiu, la sensibilitat de les dades, la destinació de la unitat i les normes aplicables al suport. La [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) defineix el marc actual de sanejament de suports.

{{< section-alias "què-és-lespecificació-dod-522022-m" "per-què-és-important-lespecificació-dod-522022-m" >}}

## Què significava l’etiqueta històrica

DoD 5220.22-M era el **manual operatiu del programa nacional de seguretat industrial dels Estats Units (NISPOM)**. Una antiga matriu de neteja i sanejament recollia una seqüència de sobreescriptura per als discs magnètics als quals s’aplicava. La seqüència escrivia un caràcter, el seu complement i un caràcter aleatori, i després en verificava el resultat. La matriu prohibia el mètode per sanejar suports amb informació classificada com a Alt Secret. Consulta [la matriu històrica del NISPOM, mètode d](https://allegrosupport.com/products/d522022m.pdf).

El Departament de Defensa dels Estats Units va retirar les especificacions de sobreescriptura del manual el 2006. La [norma NISPOM, 32 CFR part 117](https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-D/part-117) actual regula la protecció d’informació classificada en el programa nacional de seguretat industrial. Per als suports classificats sotmesos a la norma, segueix els requisits contractuals aplicables i les instruccions de l’organisme de seguretat competent. Consulta les seccions 117.15(g) i 117.18 i [NIST Rev. 2, secció 3.1.1, nota al peu 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "implementació-de-lespecificació-dod-522022-m" "com-sutilitza-lespecificació-dod-522022-m" "exemples-de-programari-de-sanejament-de-dades-compatible-amb-dod-522022-m" >}}

## Tria un mètode i una eina actuals

- **Disc dur magnètic (HDD).** Una sobreescriptura aprovada de tot l’espai que l’usuari pot adreçar compleix el mètode Clear (neteja) quan la política accepta aquest nivell. Si exigeix Purge (purga), tria una tècnica aprovada que cobreixi les àrees requerides del dispositiu.
- **SSD, unitat flaix USB o targeta de memòria.** Les passades de sobreescriptura ordinàries no arriben a les zones que el sistema amfitrió no pot adreçar. Si cal aplicar Purge, fes servir una tècnica aprovada que el dispositiu admeti. Si no hi ha cap tècnica Purge aprovada i disponible que es pugui verificar, fes servir un mètode de destrucció aprovat.
- **Evidències de l’eina.** Comprova el model exacte i la interfície, les àrees cobertes, els errors notificats i els registres que produeix l’eina. Un perfil del fabricant o el nombre de passades, per si sols, no demostren el compliment ni l’eficàcia del sanejament.

La [guia NIST Rev. 2 de sanejament de suports](/articles/nist-800-88-ways-of-sanitizing-removable-media/) explica com triar entre Clear (neteja), Purge (purga) i Destroy (destrucció), els requisits de l’esborrament criptogràfic i les normes per a dispositius a què remet la revisió 2.

{{< section-alias "compliment-de-lespecificació-dod-522022-m" "conclusió" >}}

## Verifica el resultat abans de donar sortida al suport

Comprova l’estat de finalització i els errors o, en cas de destrucció, inspecciona’n les restes. Valida el resultat d’acord amb la teva política i les dades que calia sanejar. Registra el dispositiu, el mètode, la tècnica i l’eina, l’operador, la data, les proves de verificació, la decisió de validació i la destinació del suport. Mantén en custòdia controlada els dispositius en què el sanejament ha fallat mentre tries una altra tècnica aprovada o eleves el cas. Consulta [NIST Rev. 2, seccions 4.5–4.6 i apèndix C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Per exemple, si la política exigeix Purge abans que una unitat flaix USB surti de l’organització, un informe que confirmi tres passades d’escriptura ordinària des de l’amfitrió no compleix el requisit. Si no tens cap tècnica Purge aprovada per a la unitat, documenta el rebuig i aplica una destrucció aprovada abans de retirar-la de custòdia.
