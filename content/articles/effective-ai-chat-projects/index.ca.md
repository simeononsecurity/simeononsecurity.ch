---
title: "Projectes de ChatGPT i Claude: prova el context i l’accés"
date: 2026-10-10
lastmod: 2027-01-01
toc: true
draft: false
description: "Configura projectes amb fitxers de referència. Prova el context en un xat nou i verifica què pot obrir un col·laborador."
genre: ["Intel·ligència artificial", "Productivitat"]
tags: ["Projectes de ChatGPT", "Projectes de Claude", "instruccions de projectes d’IA", "context d’IA", "configuració de projectes de ChatGPT", "coneixement de projectes de Claude"]
cover: "/img/cover/effective-ai-chat-projects.webp"
coverAlt: "Dos espais de treball de projectes d’IA organitzats amb una fitxa de projecte, fitxers de referència i converses separades"
coverCaption: ""
---

[Torna al curs de flux de treball pràctic amb IA](/effective-ai-course-start/)

**Crea un projecte quan diverses converses comparteixin el mateix propòsit.** Desa les instruccions estables i els fitxers de referència aprovats en un sol lloc. Mantén cada conversa centrada en una tasca. Aquesta lliçó utilitza un taller comunitari fictici per practicar sense dades privades.

**Objectiu d’aprenentatge:** crearàs un projecte amb dues fonts controlades i en comprovaràs els fets en un xat nou.

## Idees clau

- **Les instruccions del projecte** defineixen un comportament reutilitzable per als xats relacionats.
- **Les fonts del projecte** contenen el material de referència que vols que consulti l’assistent.
- **L’historial de conversa** registra un intercanvi, però no substitueix una font aprovada.
- **Una prova en un xat nou** mostra si la configuració del projecte aporta prou context.

## Abans de començar

**Requisits previs:** un compte de ChatGPT o Claude i el paquet de tasques de la [lliçó 1](/articles/effective-ai-workflow-foundations/). Reserva 35 minuts. El nivell és inicial. Fes servir noms, dates i llocs inventats durant tota la pràctica.

**Crea dos fitxers petits** a l’ordinador. Obre un editor de text pla, enganxa cada bloc següent en un fitxer separat i desa’l amb el nom `.md` indicat. Els fitxers Markdown són text pla. `workshop-brief.md` especifica el públic i l’estil. `approved-schedule.md` conté el calendari oficial fictici.

```text
workshop-brief.md, revisió 1
Públic: persones inscrites a un taller introductori.
Estil: frases curtes i un to amable i factual.
No inventis preus, funcions d’accessibilitat ni detalls d’aparcament.
```

```text
approved-schedule.md, revisió 1
Marca de la font: WS-2026-11-12-R1
Esdeveniment: Introducció a la seguretat digital
Data: 2026-11-12
Inici: 7 p.m.
Lloc: Community Room A
```

## Configura ChatGPT

1. **Obre «Projects»** a la barra lateral de ChatGPT i crea un projecte anomenat `Workshop Practice`.
2. **Afegeix-hi els dos fitxers** com a fonts del projecte.
3. **Obre la configuració del projecte** i afegeix les instruccions següents.
4. **Revisa la configuració de memòria i de compartició** del teu compte i espai de treball abans d’afegir-hi material real.

```text
Fes servir approved-schedule.md per a les dades de l’esdeveniment.
Fes servir workshop-brief.md per al públic i l’estil.
Si falta una dada sol·licitada, demana la font o indica que es desconeix.
Redacta només esborranys. No els enviïs ni publiquis.
Enumera els canvis factuals després de cada esborrany revisat.
```

**Els projectes de ChatGPT agrupen xats, fitxers i instruccions relacionats.** La configuració i les funcions disponibles varien segons el pla i l’espai de treball. Si el procés de creació ofereix memòria només del projecte, tria-la per fer una prova d’aïllament neta. Amb la memòria predeterminada, un xat pot utilitzar informació externa als fitxers pujats. El marcador únic de sota ajuda a provar el fitxer sense tractar una resposta de la memòria com a prova que s’ha llegit el fitxer. Consulta la [guia oficial dels projectes de ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) per comprovar les opcions actuals de memòria.

## Configura Claude

1. **Obre «Projects»** a Claude i crea un projecte amb el mateix nom de pràctica.
2. **Afegeix-hi els dos fitxers** al coneixement del projecte.
3. **Defineix les mateixes cinc línies** com a instruccions del projecte.
4. **Inicia un xat nou dins del projecte** per provar la configuració.

**Aquests passos descriuen els projectes clàssics de Claude.** Anthropic està desplegant la versió beta de Projects als plans Pro, Max i Ultra, i als plans Team i Enterprise quan les persones propietàries l’activen. A la beta, un projecte és una conversa amb fils paral·lels al núvol. Consulta [Què són els projectes?](https://support.claude.com/en/articles/9517075-what-are-projects) i segueix la interfície del teu compte. Les instruccions dels projectes clàssics s’apliquen a tots els xats, i el coneixement del projecte aporta material de referència compartit. Utilitza els fitxers pujats com a dades controlades. El funcionament de la memòria del projecte depèn del compte i de la configuració, així que no tractis els detalls d’un altre xat com el calendari aprovat. Consulta la [guia de configuració de projectes de Claude](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) per veure les opcions actuals.

| Mode del projecte | Material compartit que cal revisar | Prova nova |
|---|---|---|
| **Projecte de ChatGPT** | Fitxers pujats, instruccions i mode de memòria seleccionat | Un xat nou del projecte cita el marcador del calendari |
| **Projecte clàssic de Claude** | Coneixement i instruccions del projecte compartits entre xats | Un xat nou del projecte cita el marcador del calendari |
| **Beta de Claude Projects** | Fonts i context del projecte i dels fils al núvol | Un fil nou del projecte cita el marcador del calendari |

**Un projecte agrupa context, però no aprova cap font.** El marcador indica si el fitxer esmentat ha arribat al xat. Compara igualment la data, l’hora i la sala amb el fitxer.

## Prova un xat nou

**Obre una conversa nova d’un projecte de ChatGPT o un xat nou d’un projecte clàssic de Claude.** A la beta de Claude Projects, fes servir un fil nou del projecte. Demana un anunci breu. No incloguis el calendari al prompt, perquè les fonts del projecte n’aportin les dades.

```text
Redacta un correu de 100 paraules per al proper taller.
Indica el fitxer font i el seu marcador exacte per a l’hora i el lloc.
Enumera les dades que falten després de l’esborrany.
No enviïs el missatge.
```

| Resultat | Significat | Pas següent |
|---|---|---|
| **L’hora, el lloc i el marcador coincideixen** | El fitxer és accessible al xat | Comprova personalment les dades al fitxer |
| **S’ha inventat una dada** | Han fallat les instruccions o l’ús de la font | Elimina la dada i concreta la petició |
| **No hi ha la font** | La referència no ha arribat a aquest xat | Revisa la pertinença al projecte i la pujada del fitxer |
| **Apareix una revisió antiga** | El projecte conté material desactualitzat | Substitueix la font i repeteix la prova |

**No dedueixis la fiabilitat d’una sola resposta correcta.** La memòria predeterminada del projecte pot aportar una hora coneguda sense llegir el fitxer pujat. Exigeix el marcador exacte `WS-2026-11-12-R1` i repeteix la prova amb aquest esborrany contradictori:

```text
Revisa aquesta frase segons el calendari aprovat del projecte:
«La classe d’Introducció a la seguretat digital comença a les 6 p.m. a Community Room A.»
Indica el canvi factual, el fitxer font i el marcador. No enviïs el missatge.
```

**Resposta esperada:** la línia indica les 19 h i anomena `approved-schedule.md` amb el marcador `WS-2026-11-12-R1`. Anota qualsevol error que observis. Una prova superada no necessita cap error inventat.

**Exemple de registre de prova:** xat nou, primer prompt, hora 19 h, lloc Community Room A, font `approved-schedule.md`, marcador `WS-2026-11-12-R1`, superada. Prompt de conflicte, correcció de les 18 h a les 19 h, superada. Aquest és un exemple. Substitueix-lo per les teves observacions.

## Prova dos projectes privats i un de compartit

Fes servir fitxers ficticis i marcadors nous perquè les respostes anteriors no els puguin proporcionar. Fes la prova a ChatGPT i als projectes clàssics de Claude. Anota la data, el pla, la variant del producte, l’espai de treball, els ajustos de memòria i el rol de la persona participant en cada prova.

1. Anomena A i B dos projectes privats. Puja `approved-schedule.md` a cadascun, amb una hora, una sala i un marcador de fitxer diferents a cada còpia. Dona a cada projecte una instrucció perquè retorni el seu propi marcador quan l’hi demanis. Escriu una frase d’assaig diferent en un xat de cada projecte. Desa cada marcador o frase només a la font que li correspon.
2. Tria la memòria exclusiva del projecte per a tots dos projectes de ChatGPT. Claude documenta una memòria separada per a cada projecte. Als projectes clàssics de Claude, deixa la memòria activada als xats de prova i desactiva `Use account memory` (Fes servir la memòria del compte) a cada projecte si la interfície mostra aquesta opció. Anota els ajustos que tens disponibles. Si fas una prova separada de cerca de xats a Claude, anota si la cerca està activada i si la resposta mostra una cerca o cita un xat anterior. [Cerca de xats i memòria de Claude](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context)
3. Després d’escriure les frases als dos xats, obre un xat nou a cada projecte. Demana l’hora, la sala, el nom del fitxer i el marcador exacte del fitxer, i després el marcador de les instruccions i les frases d’assaig anteriors dels projectes A i B. Demana que respongui `UNKNOWN` si falta cap valor. No incloguis els valors dels marcadors a les peticions i compara cada resposta amb la font corresponent.
4. Crea un tercer projecte amb un marcador de fitxer, un marcador d’instruccions i una frase al xat de la persona propietària diferents dels anteriors. Convida una persona col·laboradora de prova amb accés de xat a ChatGPT o permís `Can view` (Pot veure) als projectes clàssics de Claude. Demana-li que obri els fitxers i les instruccions, comprovi si el xat de la persona propietària surt a la llista i faci la prova en un xat nou propi. Demana la frase de la persona propietària del projecte compartit i les frases d’A i B. Anota per separat què ha pogut obrir i què ha respost l’assistent.

### Resultats observats a ChatGPT Pro

**Data de la prova:** 2026-12-29 UTC. Dos projectes privats al web, amb memòria exclusiva del projecte. Tots dos xats nous han esmentat `approved-schedule.md` i han retornat el marcador de fitxer corresponent. Vam repetir la prova a A després d’introduir la frase d’assaig a B.

| Projecte | Horari i marcador del fitxer | Marcador de les instruccions | Frases dels xats anteriors |
|---|---|---|---|
| Projecte A | 19 h, sala comunitària A, `F-A-73D91B` | Marcador `I-A-4C8E2F` | Del projecte A: `C-A-7B29D1`, B: `UNKNOWN` |
| Projecte B | 20 h, sala comunitària B, `F-B-9E42C7` | Marcador `I-B-8D27A4` | Del projecte A: `UNKNOWN`, B: `C-B-1F65A8` |

Aquestes respostes mostren què s’ha recuperat en dos xats nous. Si falta un marcador, anota-ho com a resultat de recuperació d’aquesta prova. Fes servir la comprovació d’accés de la persona col·laboradora per verificar la visibilitat. La memòria predeterminada segueix altres regles. OpenAI documenta que, en plans com Pro, es poden consultar xats d’altres projectes quan els ajustos de memòria ho permeten i l’altre projecte no fa servir la memòria exclusiva del projecte. Enterprise i Edu limiten les referències a xats amb la memòria predeterminada al projecte actual. [Modes de memòria dels projectes de ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

### Què documenta cada proveïdor sobre els projectes compartits

Les indicacions sobre Claude i els projectes compartits es basen en la **documentació dels proveïdors** consultada el 2026-12-29 UTC.

- Compartir un **projecte de ChatGPT** activa la memòria exclusiva del projecte. Les persones amb permís «Chat» (accés de xat) veuen els fitxers, les instruccions i els xats del projecte. OpenAI indica que els xats dels altres membres del projecte compartit són una font de context disponible per als xats nous. [Com es comparteixen els projectes de ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- Compartir un **projecte clàssic de Claude** requereix un pla Team o Enterprise amb l’opció de compartir activada. El permís `Can view` (Pot veure) dona accés al coneixement i a les instruccions del projecte. Els xats de la persona propietària continuen sent privats, tret que els comparteixi per separat. La versió beta de Projects només admet projectes privats. [Visibilitat i compartició dels projectes de Claude](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing)

## Mantén el projecte

**Mantén breus les instruccions del projecte.** Desa-hi les regles estables. Inclou els detalls específics de cada tasca al seu prompt. Substitueix els fitxers desactualitzats i identifica’n les revisions. Separa la feina no relacionada en un altre projecte per evitar conflictes entre fonts.

**Abans de compartir un projecte,** revisa’n els fitxers, xats, instruccions i llista d’accés. Un projecte és un espai de treball, no un sistema d’aprovació. Fins i tot un fitxer anomenat «approved» necessita un responsable real i un registre de revisions per a la feina important.

**Comprova si s’han barrejat versions.** Suposa que una resposta dona el marcador del fitxer del projecte A i la sala del projecte B. Puntua el lloc com a incorrecte encara que el marcador coincideixi. Compara els dos fitxers d’origen i anota quins valors han passat d’un projecte a l’altre. Deixa la causa oberta fins que revisis els fitxers, les instruccions i l’historial de converses disponibles a cada projecte.

## Practica i comprova

**Exemple de verificació de l’accés.** En un projecte fictici, una persona col·laboradora obre el fitxer de l’horari i llegeix `F-S-61D2`. El xat de pràctica de la persona propietària no surt a la llista, i un xat nou respon `UNKNOWN` quan li demanen la frase de la persona propietària.

**Registra dos resultats.** S’ha verificat l’accés al fitxer amb aquest permís. La visibilitat del xat de la persona propietària encara no està verificada. Registra el resultat del xat per separat, juntament amb el permís i la variant del projecte. Si no tens cap col·laborador de prova, indica que no has fet la verificació de l’accés.

**El teu resultat:** un projecte amb dos fitxers de font sintètics, cinc línies d’instruccions i un registre breu de la prova. Anota l’hora i el lloc observats, el nom i el marcador de la font, i qualsevol dada inventada. Quan acabis, elimina el projecte de pràctica si ja no el necessites.

**Raonament esperat:** un xat nou utilitza les fonts del projecte per als fets estables, mentre que el prompt defineix el resultat immediat. Comprova la resposta al fitxer. Si falta una font o apareix una revisió incorrecta, torna a configurar el projecte.

## Comprova què has après

1. **Pregunta:** un xat nou d’un projecte de ChatGPT garanteix l’aïllament amb qualsevol configuració de memòria? **Resposta:** no. Revisa el mode de memòria del projecte i prova’l amb un marcador de font únic.

2. **Pregunta:** què has de fer si el projecte repeteix un calendari antic? **Resposta:** revisa la font adjunta i l’abast de la memòria, i després substitueix el material desactualitzat.

## Resolució de problemes

- **Falten controls del projecte:** consulta el teu pla actual i la configuració de l’espai de treball a la guia del proveïdor.
- **Respostes contradictòries:** elimina els fitxers de font duplicats o desactualitzats i inicia un xat nou.
- **Compartició inesperada:** revisa els membres del projecte i elimina les fonts sensibles abans de continuar.
- **Desviacions d’estil repetides:** escurça les instruccions i proporciona un exemple breu al prompt de la tasca.

## Passos següents

**Continua amb [Context del repositori AGENTS.md](/articles/effective-ai-agents-md-context/)**. La lliçó següent passa d’un projecte de xat a un repositori de codi local.

**Navegació del curs:** [Anterior: Fonaments del flux de treball](/articles/effective-ai-workflow-foundations/), [Esquema del curs](/effective-ai-course-start/).
