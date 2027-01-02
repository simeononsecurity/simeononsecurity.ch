---
title: "Curs pràctic de fluxos amb IA: programació, proves i traspàs"
date: 2026-10-10
lastmod: 2027-01-02
toc: true
draft: false
description: "Utilitza ChatGPT i agents de programació per delimitar una tasca, provar un canvi en un laboratori local i verificar el traspàs a una sessió nova amb el codi font i la sortida."
educationallevel: "Principiant"
genre: ["Intel·ligència artificial", "Enginyeria del programari", "Productivitat"]
tags: ["curs de flux de treball amb IA", "com fer servir la IA de manera eficaç", "curs de ChatGPT", "curs de Claude", "Codex CLI", "Claude Code", "OpenCode", "servidor MCP", "agents d'IA", "gestió de la finestra de context"]
course_landing: true
course_keywords: ["flux de treball amb IA", "ChatGPT", "Claude Code", "servidor MCP", "gestió de la finestra de context"]
cover: "/img/cover/effective-ai-course-start.webp"
coverAlt: "Un itinerari pràctic de curs d'IA que connecta un projecte de xat, un repositori de codi, una eina, una revisió i un resultat final"
coverCaption: ""
---

**Aprèn un flux de treball fiable per al treball assistit per IA.** Comença amb una tasca de xat sense risc. Després fes servir el mateix projecte fictici de taller per configurar el context, editar un programa petit, comprovar informació externa, delegar una revisió i verificar un resultat acabat.

## A qui serveix aquest curs

**Comença aquí si fas servir ChatGPT o Claude i vols treballar de manera més fiable.** Les lliçons 1 i 2 no necessiten codi ni terminal. Un agent de codi és un assistent d'IA amb accés als fitxers del projecte i a eines. La lliçó 0 prepara el laboratori local abans de les lliçons sobre el repositori. La [lliçó de configuració](/articles/effective-ai-course-setup/) aporta les ordres i una ruta de restabliment.

**Calcula de set a deu hores** per a totes les lliçons i la pràctica, més 90 a 120 minuts per al projecte final. Fes servir dades sintètiques. Un compte de xat i un agent de codi disponible sostenen la ruta pràctica. No necessites comptes a tots els productes que esmenta el curs.

**La ruta d'estudi** fa servir un compte de xat, Python i Git locals, fonts del navegador i xats separats en lloc de subagents natius. Marca com a no executats els passos MCP i d'agent de codi quan no hi ha accés. Aquesta ruta ensenya el mètode i les comprovacions locals sense afirmar un ús real d'eines que no consta al registre.

| Ruta | Per on començar | Registre de finalització |
|---|---|---|
| **Introducció al navegador** | Lliçons 1 i 2 | Només artefactes de xat, no la finalització completa del curs |
| **Curs d'estudi** | Lliçó 0, després lliçons 1 a 10 i 12 | Comprovacions manuals del laboratori, font del navegador, treballador simulat, eines no disponibles marcades com a no executades |
| **Curs connectat** | Lliçó 0, després lliçons 1 a 10 i 12 | Edició d'agent de codi observada, lectura MCP, sessió de treballador i comprovacions locals |

**La lliçó 11 és opcional a les dues rutes completes.** Acaba la lliçó 0 abans de la lliçó 3 encara que hagis començat al navegador. Un registre d'estudi i un registre connectat descriuen proves diferents, no puntuacions d'aprovació diferents.

## Què construiràs

**El projecte de pràctica compartit** és un taller fictici. Un projecte de xat conté el calendari aprovat. Un laboratori Python descarregable informa dels recomptes de tasques del taller. La lliçó 5 afegeix un filtre d'estat. El projecte final parteix d'un laboratori nou i afegeix un informe JSON que un altre programa pot llegir. Python 3.10 o posterior admet la solució de referència de la lliçó 5. L'[arxiu del laboratori inicial](/downloads/effective-ai-course-lab.zip) conté els fitxers font, les proves, dos requisits separats i les instruccions de restabliment.

| Etapa | Artefacte del lector |
|---|---|
| **Xat** | Calendari sintètic, instruccions del projecte, recordatori corregit |
| **Repositori** | `AGENTS.md` breu, punter `CLAUDE.md` opcional, paquet de tasca |
| **Eines** | Registre de lectura MCP o comprovació de font del navegador etiquetada |
| **Agents** | Informe breu del treballador i decisió d'integració |
| **Lliurament** | Diff de l'informe JSON, proves, registre d'ús, traspàs en sessió nova |

## Lliçons del curs

| # | Lliçó | Amb què acabes |
|---|---|---|
| **0** | [Configura el laboratori del curs](/articles/effective-ai-course-setup/) | Carpeta de pràctica segura i línia base superada |
| **1** | [Fes servir la IA amb un flux de treball fiable](/articles/effective-ai-workflow-foundations/) | Correu corregit i registre de revisió |
| **2** | [Projectes de ChatGPT i Claude: prova el context i l’accés](/articles/effective-ai-chat-projects/) | Fonts del projecte, prova en un xat nou i verificació de l’accés |
| **3** | [Escriu el context del repositori amb AGENTS.md](/articles/effective-ai-agents-md-context/) | Mapa del projecte i límit de fonts |
| **4** | [Redacta paquets de tasca](/articles/effective-ai-task-packets/) | Sol·licitud de tasca de codi acotada |
| **5** | [Executa la teva primera tasca d'agent de codi](/articles/effective-ai-coding-agent-first-task/) | Edició acotada, diff i resultat de les proves |
| **6** | [Controla les finestres de context](/articles/effective-ai-context-window-management/) | Traspàs compacte provat en una sessió nova |
| **7** | [Connecta i prova MCP](/articles/effective-ai-mcp-server-setup/) | Registre de lectura i retirada d'eina |
| **8** | [Verifica la sortida de la IA](/articles/effective-ai-output-verification/) | Registre de font, diff, proves, privacitat i cost |
| **9** | [Delega en agents](/articles/effective-ai-agent-delegation/) | Un informe de treballador independent i una nota d'integració |
| **10** | [Executa bucles d'objectiu acotats](/articles/effective-ai-bounded-agent-loops/) | Contracte de reintent i traspàs en cas de fallada · [Comprova quina ordre ha acabat correctament](/articles/effective-ai-bounded-agent-loops/#check-the-program-exit-status) |
| **11** | [Avalua agents especialitzats](/articles/effective-ai-specialized-agent-evaluation/) | Full de treball d'accés opcional i decisió de pilot |
| **12** | [Completa el projecte final](/articles/effective-ai-capstone/) | Informe JSON verificat i traspàs en sessió nova · [Prova un estat que no apareix a les dades inicials](/articles/effective-ai-capstone/#verify-unfamiliar-status-counts) · [Verifica els tipus dels recomptes JSON](/articles/effective-ai-capstone/#verify-json-count-types) |

**Segueix l'ordre en la primera passada.** La lliçó opcional sobre agents especialitzats t'ajuda a avaluar eines persistents com OpenClaw i Hermes Agent. No cal per fer el projecte final.

## Eines cobertes

**ChatGPT i Claude** apareixen a les lliçons sobre el projecte i les fonts. **Codex a l'aplicació d'escriptori de ChatGPT, Codex CLI, Claude Code CLI i OpenCode** apareixen a la primera tasca de codi. Les lliçons següents cobreixen `AGENTS.md`, `CLAUDE.md`, servidors MCP, agents treballadors, finestres de context, bucles d'objectiu i plataformes d'agents especialitzats.

| Superfície | Executa la tasca de pràctica | Millor ús en aquest curs |
|---|---|---|
| **Projecte de xat de ChatGPT o Claude** | Xat amb fonts del projecte pujades | Esborrany del taller i comprovacions de fonts |
| **Codex d'escriptori o CLI** | Tasca d'agent en un espai de treball local o allotjat triat | Edició del repositori, diff i proves |
| **Claude Code CLI** | Sessió d'agent oberta des de la carpeta del laboratori | Edició del repositori i revisió per un treballador |
| **OpenCode TUI** | Sessió d'agent amb un proveïdor triat i un projecte local | Edició del repositori amb elecció de proveïdor |
| **OpenClaw o Hermes Agent** | Entorn d'agent persistent separat, segons el seu amfitrió configurat | Avaluació opcional de desencadenant, memòria i accés |

**Tria una sola superfície de codi per al laboratori.** Comprova el seu espai de treball actiu, el proveïdor, els paràmetres de permisos i l'execució local o remota abans de compartir fitxers. La [primera tasca de codi](/articles/effective-ai-coding-agent-first-task/) dona la ruta de llançament. La [lliçó sobre agents especialitzats](/articles/effective-ai-specialized-agent-evaluation/) tracta els entorns persistents.

**La selecció detallada de productes ja té les seves pròpies guies.** Fes servir la [comparació d'agents de codi CLI](/articles/cli-coding-agents-comparison/) i la [comparació d'agents de codi GUI](/articles/gui-coding-agents-comparison/) del lloc si necessites una elecció de producte més llarga. Aquest curs manté la ruta principal centrada en un projecte petit.

## Estàndard de finalització

**Acaba l'artefacte de cada lliçó i comprova'l.** El projecte final demana set punts de control: resum del projecte, mapa del repositori, font externa, revisió per un treballador, edició acotada, proves independents i traspàs en sessió nova. Enregistra els resultats observats per separat dels exemples esperats. Marca un pas com a no executat quan segueixes una ruta alternativa.

**Un resultat connectat complet** inclou un diff de codi limitat als fitxers permesos, proves que passen, un recompte per defecte de 4, un JSON vàlid amb dues tasques obertes i dues de fetes, un error per a un format no vàlid i una sessió nova que anomena la font i el resultat. Una eina configurada o un missatge d'agent sol no supera un punt de control.

Quan passis la feina a una sessió nova, demana-li que identifiqui el fitxer del laboratori i el requisit abans d’obrir el canvi. Compara la resposta amb el requisit registrat i contrasta els tres resultats del projecte final amb la sortida desada de les ordres. Si faltava alguna funció, mostra les proves alternatives i indica quin punt del recorregut connectat encara cal verificar.

**Repeteix la comprovació del traspàs després d’un canvi.** El traspàs indica que la comprovació de JSON ha passat, però el registre d’ordres és anterior a l’edició final. Deixa pendent la comprovació. Repeteix-la sobre la revisió definitiva, anota l’ordre i el codi de sortida i actualitza el traspàs. Així, la sessió següent sabrà quina revisió ha superat la prova.

## Continua després d'aquest curs

**Aquest curs ensenya l'operació inicial en un repositori petit.** El [curs d'implementació de la col·laboració amb IA](/ai-collaboration-course-start/) cobreix l'autoritat d'equip i la publicació a GitHub, Confluence i Jira. El seu laboratori de retenció, els permisos i el treball de recuperació comencen després de conèixer el flux de treball d'aquí. El [marc de col·laboració amb IA](/articles/one-source-many-tools-ai-collaboration-framework/) explica la propietat de les fonts amb més amplitud.

**Comença per la [configuració del curs](/articles/effective-ai-course-setup/)**. Torna a [Cursos i guies (en anglès)](https://simeononsecurity.com/courses-and-playbooks/) per a altres itineraris d'estudi.

{{< centerbutton href="/articles/effective-ai-course-setup/" >}}
  Comença la configuració del curs
{{< /centerbutton >}}
