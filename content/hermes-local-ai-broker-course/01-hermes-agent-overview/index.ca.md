---
title: "Lliçó 1: Hermes Agent per a seguretat i automatització: perfils, skills i bots explicats"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "Enteneu Hermes Agent i les seves parts, perfils, skills, memòria, bots, la passarel·la i el tauler kanban, i apreneu quan el model persistent supera un agent de codi CLI per projecte."
genre: ["Intel·ligència artificial", "Automatització", "Autoallotjat", "Seguretat de la IA"]
tags: ["hermes agent", "perfils de Hermes", "bots de Hermes", "mode bot", "orquestració d'agents d'IA", "multiagent", "despatxador kanban", "skills d'agent", "divulgació progressiva", "memòria persistent", "agents d'IA locals", "punt final compatible amb OpenAI", "ollama", "vllm", "llama.cpp", "tailscale", "vora privada", "broker d'IA", "agent de codi CLI", "automatització de seguretat", "perfils d'agent", "passarel·la d'agents", "agents programats", "agents cron", "delegació de tasques", "agents delegats", "IA autoallotjada", "agentskills.io", "model context protocol", "IA de laboratori domèstic"]
cover: "/img/cover/hermes-agent-overview-security-automation.webp"
coverAlt: "Il·lustració de diversos perfils d'agent etiquetats enllaçats a un tauler de coordinació compartit i a un punt final de model local sobre un fons fosc"
coverCaption: ""
archive-tags: ["subagents"]
---
[Torneu al curs Hermes Agent i IA local (en anglès)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Hermes Agent és una plataforma d'agents persistent, no una sola finestra de xat.** Doneu a cada assistent el seu propi directori d'inici amb configuració, memòria, skills, credencials i treball programat separats. Una sola instal·lació executa diversos agents amb nom alhora i els coordina mitjançant un tauler compartit.

**Un agent de codi CLI per projecte viu dins d'un repositori durant una sessió.** Hermes manté l'estat entre sessions i entre projectes, lliura missatges a plataformes de xat i executa tasques programades pel seu compte. Aquesta pàgina defineix les parts, mapeja els termes i mostra quan el model persistent justifica la configuració addicional. Les afirmacions provenen de la documentació de Hermes revisada el **21 d'octubre de 2026**.

<!--more-->

## Punts clau

- **Un perfil és una llar d'agent separada**, amb la seva pròpia configuració, claus, memòria, skills, tasques cron i base de dades.
- **Les skills es carreguen sota demanda**, així que el coneixement procedimental entra al prompt només quan el treball ho necessita.
- **La memòria és petita i sempre present**, mentre que la cerca de sessions gestiona un record il·limitat.
- **La passarel·la allotja un despatxador**, que encamina les targetes del tauler al perfil indicat a cada targeta.
- **Trieu Hermes en lloc d'un agent CLI per projecte** quan el treball abasta sessions, projectes, calendaris o diversos agents coordinats.

## Abans de començar

**Requisits previs:** una instal·lació de Hermes funcional i soltesa amb la línia de comandes. Necessiteu un proveïdor de models, local o allotjat, accessible per un punt final compatible amb OpenAI. No cal experiència amb kanban ni amb multiagent.

**Temps estimat:** uns 15 minuts de lectura i aproximadament una hora per posar en marxa un segon perfil i una primera targeta de tauler. **Dificultat:** de principiant a intermedi.

**Abast:** aquesta és la primera pàgina de la sèrie **Hermes Agent i IA local: un flux de treball amb broker**. Cobreix la capa d'agents. Les pàgines posteriors cobreixen la vora privada, el broker i els backends.

## Què és Hermes Agent?

**Hermes Agent** és el producte. **L'agent** és l'assistent en execució que us respon. **Un perfil** és la llar persistent on l'agent llegeix i escriu. Mantenir aquests tres termes separats elimina la major part de la confusió al voltant de les configuracions multiagent.

Un perfil és un directori d'inici de Hermes separat a **`~/.hermes/profiles/<name>/`**. Cadascun conté el seu propi **`config.yaml`**, **`.env`**, **`SOUL.md`**, memòries, sessions, skills, tasques cron i base de dades d'estat. Hermes tracta un directori com a perfil només quan conté un fitxer d'identitat com `config.yaml`, `.env`, `SOUL.md`, `profile.yaml`, `auth.json` o `state.db`. Una carpeta buida que deixa el registre s'ignora.

Els termes al voltant dels perfils tenen significats precisos. Feu servir la taula següent com a glossari per a la resta de la pàgina.

| Terme | Significat |
|---|---|
| **perfil** | Una llar persistent de Hermes amb la seva configuració, claus, memòria, sessions, skills, cron i estat |
| **agent** | L'assistent en directe que fa servir un perfil. El nom del producte és Hermes Agent |
| **Bot** | Un perfil mostrat al llistat del mode bot amb un avatar i un xat fixat |
| **bot de missatgeria** | Un compte de Telegram, Discord o Slack connectat a la passarel·la pel seu testimoni de bot |
| **subagent** | Un fill de `delegate_task` amb una conversa nova, creat per a una subtasca de raonament |

*Cada Bot és un perfil. No cada perfil és un Bot.* La [documentació oficial de perfils](https://hermes-agent.nousresearch.com/docs/user-guide/profiles) exposa directament cadascuna d'aquestes definicions.

## Perfils: una llar per agent

**Creeu un perfil i es converteix en el seu propi àlies de comanda.** Un perfil anomenat `coder` us dona `coder chat`, `coder setup` i `coder gateway start` de seguida. L'àlies manté agents separats fora de l'estat dels altres.

Les comandes següents posen en marxa un segon perfil. No s'han provat, són exemples il·lustratius extrets de la guia ràpida documentada.

```bash
hermes profile create researcher
researcher setup
researcher chat
```

**Mantingueu un agent per llar.** Apuntar dos processos d'agent al mateix perfil fa que tots dos escriguin memòria automàticament, i cadascun carrega les escriptures de l'altre al seu prompt de sistema a l'inici de la sessió. Dos escriptors en una llar combinen les entrades de l'altre en un estat que ningú ha escrit. La solució és un perfil per agent, amb un proveïdor de memòria extern quan els agents necessiten compartir.

**Per què un lector de seguretat o automatització se'n preocupa:** perfils separats donen credencials separades i rastres d'auditoria separats. Un agent de recerca amb claus de només lectura i un agent de desplegament amb claus d'escriptura no comparteixen mai un `.env`, així que un error en un no arriba a l'altre.

## Procediments que es carreguen quan calen {#skills-coneixement-a-demanda}

**Les skills són documents de coneixement sota demanda que es carreguen amb divulgació progressiva.** L'agent llista primer les skills, n'obre una quan una tasca coincideix i llegeix un fitxer enllaçat només quan necessita el detall. El contingut complet entra al prompt només a l'últim pas, cosa que manté baix el consum de tokens.

El patró de càrrega té tres nivells:

- **`skills_list()`** retorna el catàleg de noms i desencadenants d'una línia, uns 3.000 tokens.
- **`skill_view(name)`** carrega el cos complet d'un `SKILL.md` d'una skill quan el treball ho requereix.
- **`skill_view(name, path)`** obre una referència, plantilla o script enllaçat dins de la skill.

Les skills viuen a **`~/.hermes/skills/`**, la font de veritat. Les skills incloses es sembren en la instal·lació i a cada `hermes update`. Les skills instal·lades des del hub i les creades per agents arriben al mateix lloc, i un perfil les pot desactivar amb un marcador `.no-bundled-skills`. El format segueix l'[estàndard obert agentskills.io](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), així que una skill escrita per a un amfitrió es llegeix en un altre.

> **Punt clau:** les skills escalen el coneixement sense inflar cada prompt. L'agent paga el cost en tokens d'un procediment només quan executa el procediment.

## Què es desa a la memòria i què es carrega a demanda {#memòria-versus-skills}

**La memòria és un magatzem de fets petit i sempre present. Les skills són procediments sota demanda.** Barrejar les dues és un error habitual, així que la separació següent importa. La memòria viatja al prompt de sistema a cada torn, així que es manté minúscula. Les skills es carreguen només quan són rellevants, així que contenen el material llarg.

| Magatzem | Què conté | Mida i càrrega |
|---|---|---|
| **`MEMORY.md`** | Fets de l'entorn, convencions, lliçons | 2.200 caràcters (~800 tokens), sempre al prompt |
| **`USER.md`** | Identitat i preferències de l'usuari | 1.375 caràcters (~500 tokens), sempre al prompt |
| **skills** | Coneixement procedimental | Es carreguen sota demanda, sense cost de prompt fins que s'obren |
| **cerca de sessions** | Record "vam parlar de X?" | Il·limitat, cerca de text complet sobre sessions passades |

Els dos fitxers de memòria són a **`~/.hermes/memories/`** i s'injecten com una instantània congelada a l'inici de la sessió. **La memòria no es compacta automàticament.** Una escriptura per sobre del límit de caràcters retorna un error en lloc d'eliminar entrades en silenci, així que l'agent consolida o elimina entrades al mateix torn i torna a provar. La cerca de sessions, basada en cerca de text complet sobre la base de dades d'estat, és l'eina separada per a un record sense límits. La [documentació de memòria persistent](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory) descriu tots dos comportaments.

## Perfils de Hermes Agent i comptes de missatgeria {#bots-i-bots-de-missatgeria}

**Un Bot és un perfil, sense cap primitiva nova per aprendre.** El mode bot és una interfície d'escriptori sobre el perfil, així que un Bot té el seu propi rol, model, memòria, skills i avatar, tots emmagatzemats a `~/.hermes/profiles/<name>/`. La CLI arriba al mateix agent amb `hermes -p <bot> chat`, i les rutines d'un Bot apareixen a `hermes cron list`.

La paraula "bot" té dos significats, així que manteniu-los separats:

- Un **Bot** és un perfil mostrat al llistat del mode bot. Construïu un especialista una vegada i es manté disponible.
- Un **bot de missatgeria** és un compte de plataforma, com un compte de Telegram o Discord, connectat a través de la passarel·la i identificat pel seu testimoni de bot.

Un **subagent** no és cap d'aquestes coses. És un fill de `delegate_task` amb una conversa nova, creat per a una subtasca de raonament, que desapareix quan la subtasca acaba. La [documentació del mode bot](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode) confirma l'equivalència entre un Bot i el perfil que hi ha darrere.

## La passarel·la i el despatxador

**La passarel·la és el procés amfitrió de llarga durada.** Lliura missatges de plataforma, executa cron i rutines i allotja el **despatxador** de kanban per defecte. Només una passarel·la posseeix el despatxador, així que les passarel·les no competeixen per generar el mateix treball. Les altres passarel·les per perfil desactiven el despatxador i mantenen el lliurament de missatges en mans del perfil.

El despatxador és un bucle, per defecte cada 60 segons, amb un conjunt estable de tasques:

- **Promou** tasques a punt i recupera reclamacions obsoletes o caigudes.
- **Reclama** una tasca de manera atòmica perquè dos treballadors no agafin mai la mateixa targeta.
- **Genera** el perfil indicat a la targeta com el seu propi procés del sistema operatiu.

**Un assignat desconegut equival a una caiguda silenciosa.** Una targeta amb un assignat que no és un nom de perfil real no es despatxa mai i queda esperant sense cap error. Baseu cada targeta en un perfil de `hermes profile list` abans de crear-la. Aquest sol mode de fallada causa més taulers encallats que cap altre.

## Coordina les tasques amb un tauler Kanban {#el-tauler-kanban-treball-coordinat}

**El tauler converteix diversos perfils en una canonada de treball.** Cada unitat de treball és una **targeta**, amb un assignat, un estat, pares, fills, comentaris i un traspàs. El despatxador aparella l'assignat d'una targeta amb un perfil i executa el perfil aparellat a l'espai de treball fixat de la targeta, amb la identitat de la tasca definida al seu entorn i un bloc d'orientació afegit al seu prompt de sistema.

Les dependències controlen el flux. Una targeta filla espera a la cua fins que tots els pares arriben a **fet**, i llavors passa a **a punt**. La tasca descomposta original es manté viva com a pare perquè el seu orquestrador es desperti per jutjar el resultat quan els fills acaben.

El cicle de vida documentat mou una reclamació per un conjunt fix d'estats:

| Etapa | Significat |
|---|---|
| **a punt** | Promoguda i esperant un treballador lliure |
| **en execució** | Reclamada, un procés treballador està actiu |
| **revisió** | Traspassada per a una segona comprovació abans de fet |
| **bloquejada** | Esperant entrada humana o una dependència externa |
| **fet / arxivat** | Final, resultat registrat |

Els treballadors mouen el tauler amb un **conjunt d'eines `kanban_*`** dedicat, no cridant `hermes kanban` per shell. El resum de finalització d'un treballador és una autodeclaració, no un fet verificat. Per a qualsevol cosa amb efectes secundaris, com fitxers escrits o càrregues, l'orquestrador o un carril revisor torna a comprovar la sortida de manera independent abans que el treball sigui definitiu. La [referència de Kanban](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban) documenta el tauler, el cicle de vida i el conjunt d'eines.

## Quan Hermes Agent supera un agent CLI per projecte {#quan-hermes-supera-un-agent-cli-per-projecte}

**Un agent de codi CLI per projecte està limitat a un repositori durant una sessió.** És l'eina adequada per a edicions concretes dins d'una còpia de treball. Hermes afegeix persistència, planificació, missatgeria i coordinació multiagent, a canvi de més configuració. Trieu per la forma del treball, no per la marca.

| Càrrega de treball | Encaixa millor | Per què |
|---|---|---|
| **Edicions puntuals en un sol repositori** | Agent CLI per projecte | Limitat a la sessió, sense infraestructura permanent |
| **Treball reprès entre sessions** | Perfil de Hermes | La memòria i les skills persisteixen a la llar del perfil |
| **Diversos agents en una tasca compartida** | Tauler kanban de Hermes | Targetes duradores, pares i despatxament d'un sol propietari |
| **Tasques programades o recurrents** | Cron i rutines de Hermes | Les tasques s'executen sota la passarel·la sense cap persona present |
| **Lliurament per plataformes de xat** | Bot de missatgeria de Hermes | La passarel·la encamina Telegram, Discord o Slack |
| **Credencials separades per rol** | Perfils de Hermes | Cada llar té el seu propi `.env` i rastre d'auditoria |

*Per a una visió centrada en el model del programari al voltant d'una crida al model, vegeu la guia complementària sobre arnesos d'agents a [Passos següents](#passos-següents).* La regla curta: trieu Hermes quan l'estat, el calendari, l'aïllament o la coordinació duren més que una sola sessió. Mantingueu un agent CLI per projecte per a tasques limitades dins del repositori.

## On encaixen els models locals

**Un perfil resol el seu model a `config.yaml`, així que el punt final és configuració, no codi.** Hermes parla amb qualsevol punt final compatible amb OpenAI mitjançant `provider: "custom"`, i els àlies `ollama`, `vllm` i `llamacpp` apunten al mateix camí personalitzat amb una `base_url`. Una sola URL base serveix cada model que llista el punt final.

La sèrie apila quatre capes. L'agent se situa a dalt, i cada capa inferior amaga una preocupació a la capa superior:

- **Els agents** són els perfils i Bots de Hermes descrits en aquesta pàgina.
- **La vora privada** és **Tailscale Aperture**, una passarel·la d'identitat de tailnet sense ports públics, així que només els dispositius del vostre tailnet hi arriben.
- **El broker** és un punt final únic, independent del backend i compatible amb OpenAI, davant de diversos servidors de models.
- **Els backends** són els processos de servidor, com Ollama, vLLM, llama.cpp o Strata, un punt final cadascun.

Una vora pública com LiteLLM queda fora de l'abast d'aquesta sèrie, que fa servir el camí privat, només de tailnet. El fragment de perfil següent apunta un agent a una vora privada. És un exemple no provat i il·lustratiu, i cada valor entre claudàtors angulars és un marcador de posició.

```yaml
model:
  default: "<MODEL_ID>"
  provider: "custom"
  base_url: "https://<APERTURE_HOST>/v1"
  api_mode: chat_completions

model_overrides:
  custom:
    "<MODEL_ID>":
      context_window: 131072
```

**Fixeu els valors reals quan el punt final els infrainforma.** Una vora compatible amb OpenAI de vegades anuncia una finestra de context incorrecta o espera `/v1/chat/completions` mentre un perfil per defecte fa servir una API de missatges. Definiu `model_overrides.<provider>.<model>.context_window` i `model.api_mode: chat_completions` per eliminar les conjectures. Una targeta kanban que passa `model=` o `provider=` substitueix el perfil només per a aquella targeta.

## Exemple pràctic: repartir treball entre dos perfils

**El patró és una targeta pare i un fill amb porta.** Un perfil de recerca reuneix fonts, i després un perfil d'escriptor redacta a partir de la recerca acabada. El fill es queda a la cua fins que el pare arriba a fet.

Aquestes comandes no s'han provat, són exemples il·lustratius. Substituïu cada marcador de posició i no enganxeu mai un amfitrió, una clau o un camí d'usuari reals en una targeta.

```bash
hermes kanban create "Recerca: fonts del corpus de recuperació" \
  --assignee researcher

hermes kanban create "Esbós: guia d'ingesta del corpus" \
  --assignee writer \
  --parents <PARENT_TASK_ID>
```

Dins d'un agent orquestrador, el mateix flux s'executa com a crides d'eines en lloc de verbs CLI. L'agent crida `kanban_create` per al pare, captura l'identificador retornat i després crida `kanban_create` per al fill amb l'identificador capturat a `parents`. L'escriptor llegeix la recerca amb el seu propi `kanban_show`, que retorna el traspàs del pare per tractar-lo com a veritat de referència.

Engegueu l'amfitrió que executa el tauler amb les comandes següents. No s'han provat, són exemples il·lustratius.

```bash
hermes kanban init
hermes gateway start
hermes kanban watch
```

> **Resultat esperat:** la targeta de l'escriptor es queda a la cua, després passa a a punt en el moment que la targeta de l'investigador arriba a fet, i el despatxador genera el perfil d'escriptor a l'espai de treball de la targeta.

### Comprova el primer lliurament

Les targetes de recerca i redacció anteriors formen una **seqüència**. Al principi, només una targeta té feina a punt. Per representar la distribució en paral·lel sobre paper, dibuixa una segona targeta de recerca independent per comprovar les condicions de la llicència, al costat de la revisió de la font. Fes que el redactor esperi totes dues. Si la revisió de la font acaba primer, encara li faltaran els detalls dels permisos.

Abans de redactar, relaciona cada lliurament amb un passatge de la font. Si la targeta consta com a completada però el document és inaccessible, l’afirmació corresponent queda sense verificar.

## Resolució de problemes

Models de fallada habituals, cadascun redactat perquè el reconegueu abans que us costi una hora.

- **Assignat desconegut, targeta encallada.** Una targeta amb un assignat que no és un perfil real no es despatxa mai i no mostra cap error. Comproveu el nom amb `hermes profile list` abans de crear la targeta.
- **La línia d'estat va per darrere de la realitat.** Una passarel·la informa d'inactivitat mentre un treballador acaba el seu darrer torn, i el despatxador recull un treballador acabat només després d'un breu retard. Llegiu l'esdeveniment terminal de la tasca, no la línia d'estat, per confirmar que una execució ha acabat.
- **La finalització autodeclarada no és verificació.** Un resum de `kanban_complete` és una afirmació. Per als efectes secundaris externs, exigiu un camí, una URL o un identificador i inspecteu-lo abans de donar el treball per fet.
- **Sol·licituds d'aprovació en fitxers protegits.** Escriure a `.env` o a la configuració del proveïdor provoca una sol·licitud d'aprovació de comanda, i un treballador sense cap s'hi encalla. Mantingueu els treballadors allunyats dels fitxers protegits tret que la tasca els requereixi, i no deixeu mai que un treballador escrigui un secret.
- **Dos agents, una llar.** Compartir un perfil entre processos combina la memòria escrita automàticament en un estat que ningú ha escrit. Doneu a cada agent el seu propi perfil.
- **El punt final infrainforma el context o el mode d'API equivocat.** Una vora compatible amb OpenAI anuncia una finestra incorrecta o espera una ruta diferent, cosa que produeix una caiguda silenciosa o errors 404. Fixeu `context_window` i `api_mode` explícitament.
- **Escriptura de memòria rebutjada.** Una escriptura de memòria per sobre del límit retorna un error en lloc d'eliminar entrades. Consolideu o elimineu entrades al mateix torn i torneu a provar.

## Passos següents

Ja coneixeu les parts de Hermes Agent i el punt en què el model persistent justifica la seva configuració. Continueu amb la resta de la sèrie i les guies relacionades següents.

- Creeu un llistat i repartiu treball a [Bots i perfils de Hermes: un flux de treball de repartiment (en anglès)](https://simeononsecurity.com/hermes-local-ai-broker-course/07-bot-profiles-fan-out/).
- Poseu un punt final davant de diversos servidors de models a [El broker d'IA compatible amb OpenAI (en anglès)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
- Afegiu la vora privada només de tailnet a [Tailscale Aperture com a passarel·la d'IA local (en anglès)](https://simeononsecurity.com/hermes-local-ai-broker-course/05-tailscale-aperture-private-edge/).
- Llegiu l'arquitectura completa a [Hermes Agent i IA local: un flux de treball amb broker (en anglès)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/).
- Compareu el programari al voltant d'una crida al model a [Els millors arnesos d'agents d'IA](/articles/best-ai-agent-harnesses/).
- Escriviu les regles del repositori que llegeixen els vostres agents a [Escriure AGENTS.md i CLAUDE.md per a agents de codi](/articles/effective-ai-agents-md-context/).
- Comenceu pels fonaments al [Curs pràctic de fluxos de treball d'IA](/effective-ai-course-start/).

Continueu amb [Lliçó 2: triar un backend](/hermes-local-ai-broker-course/02-choose-a-backend/).
