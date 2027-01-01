---
title: "Curs de col·laboració amb IA: revisió, publicació i recuperació"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Crea fluxos de treball amb IA sotmesos a revisió a GitHub, Confluence i Jira. Comprova els permisos i la publicació i recupera’t d’un lliurament parcial."
educationalLevel: "Principiant a avançat"
genre: ["Intel·ligència artificial", "Col·laboració d'equip", "Enginyeria del programari"]
tags: ["curs de col·laboració amb IA", "GitHub", "Confluence Cloud", "Jira Cloud", "autoritat de les fonts", "aprovació humana", "manifest de context", "traspàs d'agent", "laboratori sintètic", "RAG"]
course_landing: true
course_keywords: ["col·laboració amb IA", "Confluence Cloud", "Jira Cloud", "autoritat de les fonts", "aprovació humana", "traspàs d'agent", "laboratori sintètic"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "Il·lustració de professionals que revisen treball de projecte compartit en un espai de treball de ciberseguretat"
coverCaption: ""
---

**Construeix dos fluxos de treball complets de col·laboració amb IA** per a desenvolupadors, personal d'operacions i col·laboradors sense codi. Porta un canvi sintètic de retenció per una via amb GitHub primer i per una via amb GitHub i Confluence Cloud/Jira Cloud. Cada via produeix registres de fonts, proves de revisió, historial de publicació, registres de recuperació i un traspàs en sessió nova.

## Què construiràs

**El projecte fictici és `export-service-lab`.** La retenció aprovada comença en set dies. La teva proposta la canvia a trenta dies. No hi intervenen dades de producció ni cap tasca d'esborrat. L'exercici posa a prova l'autoritat i la coordinació, no els requisits de compliment.

| Via | Llars amb autoritat | Artefacte final |
|---|---|---|
| **GitHub primer** | Política del repositori, requisits, implementació, runbook | PR revisada, registre de consistència, Issue, traspàs |
| **Entorn de treball mixt** | Implementació a GitHub, requisit i runbook a Confluence, lliurament a Jira | Proposta corregida i llibre de traçabilitat entre sistemes |

**Aquest curs implementa el [marc de col·laboració amb IA](/articles/one-source-many-tools-ai-collaboration-framework/).** El marc explica la propietat. Aquestes lliçons aporten procediments exactes, polítiques copiables, exemples resolts, verificació, proves negatives, resolució de problemes, reversió i exercicis. Les decisions de política del curs no són valors per defecte del proveïdor.

## Abans de començar

**Qui:** col·laborador, propietari de producte, propietari d'operacions, mantenidor i publicador. Assigna les persones de manera privada. Fes servir persones diferents o identitats de prova aprovades per l'organització per a les proves de denegació. No crees comptes addicionals enganyosos per simular una revisió independent.

**Què i on:** un repositori de GitHub d'un sol ús, una eina de codi o xat aprovada si la vols, i entorns de proves dedicats de Confluence/Jira Cloud per a la via mixta. Python 3.10 o posterior executa el laboratori local sense paquets. Els col·laboradors que només fan servir el navegador demanen al mantenidor que executi les comprovacions.

**Quan i per què:** comença abans de connectar integracions amb permís d'escriptura. Reserva unes 10 a 14 hores més la revisió en un pilot d'una setmana. Acaba la via GitHub primer abans de repetir el canvi a la via mixta. L'objectiu és un lliurament revisat i reconstruïble, no un acord entre dos assistents.

**Límits del pla:** la protecció de GitHub depèn del pla i de la visibilitat. Confluence Free no té restriccions de contingut. Jira Free no té esquemes de permisos configurables. Les lliçons de configuració expliquen els límits i aporten referències oficials. No cal cap connector de xat de pagament concret, ni agent de codi allotjat, ni funció de Rovo, ni aplicació de mercat.

**Planifica el temps.** Les 10–14 hores corresponen al pilot d’una setmana. Les vuit lliçons duren entre 9 h 45 min i 11 h 30 min. El projecte final de retenció hi afegeix 8–12 h. En total, calcula unes 17 h 45 min a 23 h 30 min d’estudi i execució en seqüència, més la revisió. Si cal, programa el projecte a part.

**Comprovació de preparació:** obre un repositori de GitHub, identifica'n la branca per defecte, explica què canvia una PR i llegeix un registre JSON petit com ara `{"retention_days": 7}`. Per a les comprovacions locals, confirma que Python i Git funcionen al teu terminal. Per al treball només al navegador, completa les lliçons de fonaments, repositori i navegador amb un mantenidor. No cal executar la lliçó d'agent i Actions per enviar una Issue.

**Pont de configuració inicial:** crea un compte de GitHub segons la política de la teva organització i demana a un mantenidor que creï un repositori d'un sol ús. Instal·la Git des de [Instal·ladors de Git](https://git-scm.com/downloads) i Python 3.10 o posterior des de [Instal·ladors de Python](https://www.python.org/downloads/). Obre el Terminal a macOS o Linux, o PowerShell a Windows. Executa `git --version` i `python3 --version` a macOS o Linux, o `git --version` i `py -3 --version` a Windows. Cada ordre hauria de mostrar una versió. Si falta una ordre, instal·la l'eina abans de la via local. La [guia d'autenticació](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github) de GitHub explica les vies d'inici de sessió admeses. No posis contrasenyes ni testimonis en un repositori.

**Comprovació de l'entorn per a principiants:** fes servir un ordinador personal d'un sol ús o una estació de laboratori que aporti el curs, no un servidor de producció. Desa el ZIP en una carpeta teva i extreu-lo en una carpeta nova i buida amb el gestor de fitxers. Obre la carpeta extreta i confirma que `check.py`, `test_check.py` i `baseline/` apareixen junts. Al Terminal de macOS o Linux, canvia a aquesta carpeta amb `cd` i verifica `pwd` i `python3 --version`. A PowerShell de Windows, fes servir `Set-Location` per entrar a la carpeta i verifica `Get-Location` i `py -3 --version`. Copia la ruta de la carpeta des del gestor de fitxers quan escriure-la sigui propens a errors. Si falta Python, instal·la'l des de l'instal·lador oficial enllaçat i torna a obrir el terminal. Si falta Git, instal·la'l des de la descàrrega oficial enllaçada i torna a obrir el terminal. Si els fitxers extrets queden un nivell més avall del que esperaves, entra a la carpeta que conté `check.py` abans d'executar una ordre de la lliçó. No executis el laboratori des de la previsualització del ZIP ni des d'un directori de sistema protegit. Un alumne sense permís per instal·lar eines fa servir la via d'Issue al navegador amb un mantenidor i enregistra les comprovacions locals com a bloquejades.

**Assaig de Git sense risc:** crea una carpeta d'un sol ús al gestor de fitxers i obre-hi un terminal. Executa `git init`. Desa un `practice.txt` d'una línia amb un editor de text. Executa `git add practice.txt` i després `git commit -m "Practice commit"`. Si Git demana una identitat d'autor, executa `git config user.name "Your approved name"` i `git config user.email "your-approved-email@example.com"` dins d'aquest repositori d'assaig. Substitueix els dos exemples per les dades del teu compte aprovat i torna a provar el commit. Aquestes ordres fixen la identitat només per a aquest repositori. `git status` hauria d'indicar un arbre de treball net. Aquest assaig local no publica res. La lliçó del repositori cobreix la via remota i la seva verificació.

## Termes que necessites primer

| Terme | Significat en aquest curs |
|---|---|
| **Autoritat** | El registre anomenat el propietari del qual decideix un fet concret, com ara la retenció aprovada |
| **Branca protegida** | Una branca de GitHub amb regles sobre canvis directes i fusions |
| **Sol·licitud de canvi (PR)** | Un canvi de branca proposat per revisar-lo abans de fusionar-lo |
| **Còpia local** | Els fitxers del repositori al teu ordinador |
| **Remot** | La ubicació allotjada del repositori connectada a una còpia local |
| **Branca** | Una línia anomenada de commits que serveix per aïllar canvis proposats |
| **Commit** | Una instantània enregistrada dels canvis seleccionats amb un identificador |
| **Manifest** | Un fitxer que enregistra revisions i resums de fonts usats per a una comprovació |
| **Revisió vinculada a una revisió** | L'aprovació d'una versió concreta de la proposta i de les versions de font que la sostenen |
| **Rellegida** | Tornar a obrir registres publicats per confirmar-ne els valors finals |
| **Generació augmentada per recuperació (RAG)** | Proporcionar text de font seleccionat a una resposta d'IA en el moment de la sol·licitud |
| **Embedding i base de dades vectorial** | Una representació numèrica de text i un magatzem per trobar text similar. Tots dos són opcionals aquí |

**Fes servir la via GitHub primer quan no tinguis accés a l'entorn de treball.** Acabar els mòduls 1 a 4 i el projecte final de GitHub primer produeix un resultat parcial del curs. L'estàndard complet de les dues vies requereix els exercicis de l'entorn de treball mixt.

| Via | Accés que cal preparar abans de començar |
|---|---|
| **GitHub primer** | Un repositori d'un sol ús, un mantenidor, comptes separats de col·laborador i revisor, i protecció de branques disponible segons el pla i la visibilitat |
| **Entorn de treball mixt** | Accés de GitHub primer més entorns de proves de Confluence i Jira Cloud gestionats per l'empresa, drets d'administrador de configuració, comptes separats de col·laborador i propietari, i plans que admetin els controls de permisos dels mòduls 5 i 6 |

**Comprova els controls del pla a les lliçons de configuració abans de convidar alumnes.** Si un control no està disponible, etiqueta la seva prova en directe com a bloquejada i completa la via GitHub primer. Una denegació simulada no substitueix una denegació de la plataforma.

## Mòduls del curs

| # | Lliçó | Artefacte del lector |
|---|---|---|
| **1** | [Fonaments del pilot](/articles/ai-collaboration-pilot-foundation/) | Carta, registre d'autoritat, política, matriu de proves |
| **2** | [Configuració del repositori de GitHub](/articles/ai-collaboration-github-repository/) | Mapa de fonts, propietaris, límit protegit · [Identifica el propietari a partir de la branca base](/articles/ai-collaboration-github-repository/#find-code-owner-from-base-branch) |
| **3** | [Adaptadors d'agent i Actions](/articles/ai-collaboration-github-agents-actions/) | Adaptadors, manifest, comprovació de base de confiança · [Comprova quina revisió ha validat el CI](/articles/ai-collaboration-github-agents-actions/#match-ci-to-current-pr-revision) |
| **4** | [Contribucions des del navegador](/articles/ai-collaboration-github-browser-workflow/) | Issue, PR revisada, traspàs per a persones sense codi |
| **5** | [Configuració de Confluence i Jira](/articles/ai-collaboration-confluence-jira-setup/) | Pàgines d'autoritat i proves de permisos · [Localitza la restricció a la pàgina mare](/articles/ai-collaboration-confluence-jira-setup/#locate-parent-page-restriction) · [Comprova la superposició de permisos a Jira](/articles/ai-collaboration-confluence-jira-setup/#check-overlapping-jira-role-grants) |
| **6** | [Publicació entre sistemes](/articles/ai-collaboration-confluence-jira-publication/) | Proposta corregida i llibre de publicació · [Avalua un temps d’espera esgotat amb la pàgina intacta](/articles/ai-collaboration-confluence-jira-publication/#hold-an-unresolved-write) |
| **7** | [Recuperació basada en el mapa](/articles/ai-collaboration-map-first-retrieval/) | Procediment de consulta i avaluació opcional de RAG · [Associa la denegació amb el seu registre de recuperació](/articles/ai-collaboration-map-first-retrieval/#grade-retrieval-with-missing-context-evidence) |
| **8** | [Deriva, recuperació i traspassos](/articles/ai-collaboration-drift-recovery-handoffs/) | Decisió de recuperació i verificació nova · [Avalua un traspàs amb la recuperació aturada](/articles/ai-collaboration-drift-recovery-handoffs/#review-handoff-while-recovery-held) |
| **9** | [Projecte final de retenció](/articles/ai-collaboration-retention-capstone/) | Dues execucions i acceptació independent · [Avalua una denegació amb proves incompletes](/articles/ai-collaboration-retention-capstone/#grade-access-without-retrieval-evidence) · [Verifica quina revisió han aprovat els responsables](/articles/ai-collaboration-retention-capstone/#grade-approvals-after-scope-change) · [Verifica que els revisors siguin diferents](/articles/ai-collaboration-retention-capstone/#check-that-approvals-come-from-separate-reviewers) |

## Com fer-lo servir

1. **Aprova els fonaments** abans de connectar eines.
2. **Completa els mòduls 2 a 4** per a la contribució a GitHub amb agent de codi i amb navegador o xat.
3. **Completa els mòduls 5 i 6** per preservar l'autoritat de l'entorn de treball entre sistemes.
4. **Executa els mòduls 7 i 8** per a descoberta, deriva, denegació, recuperació i traspàs.
5. **Lliura el projecte final** a les dues vies i obtén una revisió independent.

**Guarda cada artefacte per al mòdul següent.** Les lliçons expliquen qui actua, què canvia, quan continuar, on viuen les proves, per què importa el control i com verificar-lo. Els exemples resolts són il·lustratius. Els resultats esperats es converteixen en observacions només quan el teu entorn de proves produeix proves.

## Descarrega el laboratori

**L'[arxiu del laboratori sintètic](/downloads/ai-collaboration-lab.zip)** conté registres de base, un validador de Python, un runbook i deu proves unitàries. Extreu-lo en un directori buit i segueix el mòdul 1. No fa cap crida de xarxa i no necessita credencials.

**El validador no és un servei d'aprovació.** Detecta deriva en els bytes de les fonts i registres incoherents de requisit, configuració, proposta i runbook. Els permisos en directe, la identitat, l'aprovació del propietari i la publicació externa requereixen proves separades del curs.

## Estàndard de finalització

| Cas | Demostració necessària |
|---|---|
| **Canvi aprovat** | Revisió i rellegida de publicació coherent |
| **Context obsolet** | Base canviada rebutjada |
| **Escriptura no autoritzada** | Col·laborador denegat pels controls de la plataforma |
| **Conflicte** | El propietari de l'autoritat reconcilia les fonts |
| **Publicació parcial** | Un lliurament incomplet continua visible |
| **Denegació d'accés** | Text protegit absent d'una tasca no autoritzada |
| **Recuperació** | Finalització o compensació revisada |
| **Traspàs** | Una sessió nova llegeix les fonts de manera independent |

**La finalització requereix proves observades.** Marca els controls que falten com a bloquejats. Un èxit sintètic sosté un altre pilot acotat, no una autorització automàtica de producció.

**Fila d'exemple de proves, només il·lustrativa:** prova d'escriptura no autoritzada en la via GitHub primer. Rol de l'actor: col·laborador. Revisió inicial de `main`: enregistra el commit de l'entorn de proves. Intent: empenta directa amb una edició sintètica sense risc. Esperat: rebuig del servidor. Observat: introdueix la resposta real del terminal o marca-ho com a no executat. Revisió final: torna a llegir `main` i enregistra'n el commit. Prova: `github-first/03-unauthorized-write.md`. Revisor: mantenidor independent. No etiquetis aquesta fila com a superada fins que l'entorn de proves aporti la resposta i la revisió sense canvis.

**Compara les verificacions després de publicar.** En l’itinerari combinat, suposa que el codi font de GitHub i la pàgina de Confluence mostren el canvi de retenció aprovat, però Jira encara apunta a la revisió anterior. Marca la publicació com a parcial i anota la revisió observada a cada destinació. Demana a la persona responsable que aprovi la finalització o una acció de compensació. Revisa les tres destinacions abans de canviar l’estat.

## Passos següents

**Comença pels [fonaments del pilot](/articles/ai-collaboration-pilot-foundation/)**. Després del projecte final, revisa el tractament del proveïdor, les proves d'execució, els secrets, el desplegament i l'accés de producció abans de triar un altre pilot. Torna a [Cursos i guies (en anglès)](https://simeononsecurity.com/courses-and-playbooks/) per a estudi relacionat.

{{< centerbutton href="/articles/ai-collaboration-pilot-foundation/" >}}
  Comença els fonaments del pilot
{{< /centerbutton >}}
