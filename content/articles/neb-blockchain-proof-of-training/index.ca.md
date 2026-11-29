---
title: "La prova d’entrenament de NEB produeix resultats científics útils?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Avalua la cadena de blocs de NEB a partir dels seus models de Kepler i TESS, d’una prova de control amb estrelles febles que va fallar i de les proves necessàries per a un ús científic sostingut."
genre: ["Cadena de blocs", "Aprenentatge automàtic", "Astronomia"]
tags: ["Neural Engine Byte", "prova d’entrenament de NEB", "Kepler", "TESS", "classificadors astronòmics", "prova de treball útil"]
cover: "/img/cover/neb-tess-eclipse-control.webp"
coverAlt: "Comparació de 56 deteccions de possibles eclipsis en corbes de llum reals amb 319 deteccions en el control amb inversió de signe."
coverCaption: ""
---

Neural Engine Byte (NEB) produeix **models disponibles per a una inspecció independent**. La prova més sòlida que ha publicat també mostra on el model deixa de ser útil. En senyals de telescopi reservats per a l’avaluació, el model de NEB per al Transiting Exoplanet Survey Satellite (TESS) va detectar 223 dels 250 eclipsis. En una mostra d’estrelles més febles, el mateix model va marcar més eclipsis en un control amb soroll que en les observacions reals. Per a un astrònom, aquests resultats justifiquen posar a prova un model gratuït. Per a un miner que valora el cost de l’electricitat durant anys, encara no demostren que hi hagi demanda dels resultats. [Experiment i control del projecte amb TESS](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

## Què deixa la prova d’entrenament de NEB després de cada bloc

La **prova d’entrenament** vincula el dret a optar a una recompensa de mineria a un càlcul sobre les dades d’entrenament. NEB fa servir aritmètica d’enters perquè els altres nodes reprodueixin el resultat exactament. Una funció de resum anomenada BLAKE3 converteix el resultat i la clau de l’intent en un bitllet numèric. Assolir el llindar menys exigent de la xarxa dona una participació vàlida. Assolir el llindar més exigent del bloc permet al miner proposar un bloc. [Regles de participació de NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md)

La xarxa principal de NEB es va posar en marxa el 18 de novembre de 2026 amb dos **classificadors**, xarxes neuronals petites entrenades per assignar etiquetes als senyals. El model de Kepler distingeix els possibles trànsits planetaris dels falsos positius. Un trànsit és una disminució de la brillantor d’una estrella quan un objecte hi passa per davant. El model de TESS distingeix els senyals que semblen eclipsis dels senyals espuris. Cada model té els seus propis pesos, els valors numèrics que aprèn durant l’entrenament. Els blocs alternen entre els dos conjunts de dades. [Especificació de la xarxa principal](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Arquitectura dels models](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/nebhash-v2.md)

| D’una GPU a un model reutilitzable | Què estableix el protocol |
|---|---|
| **Intent** | Una capçalera candidata selecciona 16 mostres. El seu gradient d’entrenament, que proposa un ajust dels pesos, contribueix a determinar un bitllet de sorteig. |
| **Participació a la cadena** | Un bitllet que compleix el llindar de participació de la xarxa es pot incloure a la cadena. Les participacions que un grup de mineria accepta amb un llindar més permissiu tenen una funció comptable diferent. |
| **Actualització del model** | Un bloc enumera les participacions vàlides de la ronda anterior. Els nodes en reprodueixen la contribució i actualitzen els pesos corresponents. Si la llista és buida, els pesos no canvien. |
| **Exportació** | Un node dona accés a les dades del model mitjançant la crida `getmodel`. Els investigadors fan servir instantànies del model per puntuar altres observacions i comparar mètodes. |

Aquesta distinció importa a l’hora de valorar el cost de l’electricitat. Mentre l’estat del model es manté fix, els miners desen a la memòria cau els resultats exactes dels càlculs per a cada mostra i els reutilitzen en intents posteriors. Més intents donen més probabilitats de guanyar. Això no implica un augment proporcional de l’aprenentatge. El consens verifica el càlcul. La **validació independent** mesura el valor científic. [Regles de participació i actualització](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md) · [Llibre blanc sobre la reutilització i els supòsits](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md) · [Interfície del node](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/node.md)

## En quines condicions se sosté el resultat astronòmic

El projecte va avaluar la instantània del model de TESS del **bloc 11 457** en 1860 senyals exclosos de l’entrenament. Una regla que classifica tots els senyals com a espuris n’encerta el 86.6% perquè aquests senyals predominen a la mostra. NEB va arribar al 95.0%. El recompte d’errors aporta més informació que la taxa d’encert global. [Avaluació de TESS i preparació de les dades](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

| En els senyals reservats per a l’avaluació | Resultat |
|---|---:|
| **Eclipsis coneguts detectats** | 223 de 250 |
| **Eclipsis coneguts no detectats** | 27 de 250 |
| **Senyals espuris marcats per a revisió** | 66 de 1610 |
| **Proporció de deteccions que corresponen a un eclipsi conegut** | 223 de 289, prop del 77% |

En una mostra de **1977 estrelles més febles**, processada amb un flux de treball diferent, una prova de control va revelar un punt feble. L’equip va invertir el signe de cada corba de llum. Així, una disminució real de brillantor es converteix en un pic. Tot i així, el model va classificar com a eclipsis 319 senyals de les corbes invertides i només 56 de les corbes reals. En aquesta mostra, enviar totes les deteccions del model a un astrònom malgastaria el poc temps disponible per revisar-les. [Control amb estrelles febles](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md#the-control)

Tot seguit, l’equip del projecte va examinar els píxels de les imatges originals per comprovar l’origen d’una disminució de brillantor. En dues execucions, l’equip va comunicar la detecció de **sis binàries eclipsants**, parelles d’estrelles que passen l’una per davant de l’altra. Cinc ja figuraven en catàlegs. La comprovació dels píxels va aportar les proves decisives. El programa de cerca `neb-sky` cerca senyals en més corbes de llum mitjançant fils d’execució de la CPU. Els programes de mineria del projecte també ofereixen aquesta cerca com a funció opcional. El fet d’haver minat un bloc no demostra per si sol que s’hagi participat en la cerca. [Resultats del projecte](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md) · [Versió del programa de cerca al cel](https://github.com/SilasEigen/neb/releases/tag/v1.0.11)

## Què faria viable NEB a llarg termini?

- **Ús científic.** Dona a un equip independent un model amb els pesos fixats, estrelles que el model encara no ha vist i un pressupost fix per a la revisió. Compara el nombre de candidats recuperats per hora amb el d’un classificador convencional o el d’una cerca que comenci pels píxels. Publica els casos no detectats i les falses alarmes juntament amb els encerts. Una prova anterior amb Kepler il·lustra el risc. En una comprovació a cegues amb el model anterior de la xarxa de proves, al bloc 1428, la cerca va recuperar 17 senyals de planetes coneguts i el classificador en va identificar nou com a planetes. [Recuperació a cegues amb Kepler](https://github.com/SilasEigen/neb/blob/v1.0.11/science/kbonus/README.md)
- **Valor de la cadena de blocs.** Compara NEB amb un entrenament convencional amb les mateixes dades públiques. Avalua tots dos amb la mateixa mètrica sobre les dades reservades i mesura l’energia consumida a la presa de corrent. Un historial reproduïble dels pesos permet a una persona externa auditar el resultat. Si un entrenament més barat obtingués resultats iguals o millors en el cribratge de senyals, es debilitaria la justificació econòmica de finançar el projecte amb la mineria. [Llibre blanc de NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)
- **Seguretat i finançament a llarg termini.** NEB té com a objectiu un bloc per minut. Va començar amb 20 NEB per bloc, destina el 5% del subsidi al projecte i redueix el subsidi a la meitat cada 450 000 blocs. Fes un seguiment dels miners independents, els ingressos per comissions i la continuïtat de l’ús dels models a mesura que baixi el subsidi. Que el testimoni digital es negociï i que hi hagi un programa de mineria operatiu no demostra ni que hi hagi clients recurrents ni que la xarxa resisteixi la concentració de la mineria. [Paràmetres de consens](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Supòsits de seguretat del projecte](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)

Els resultats de NEB justifiquen una **prova en un entorn de recerca**. Una inversió a llarg termini en mineria requereix proves més sòlides. El resultat que val la pena seguir és si un grup extern, amb una instantània publicada, recupera més senyals reals dins d’un pressupost fix. Si vols provar la xarxa, consulta la [guia de mineria en grup de NEB](/articles/how-to-mine-neb/). Per calcular el cost de l’experiment, consulta la [comparativa de NEB i Pearl amb una RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/).
