---
title: "CompTIA SecAI+ CY0-001: Sistemes d’IA segurs: verifica l’accés i els controls de dades"
date: 2025-01-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Comprova la recuperació autoritzada i compara una previsualització emmascarada amb les dades enviades al model."
genre: ["Curs CompTIA SecAI+", "Protegir els sistemes d'IA", "Aprenentatge automàtic adversarial", "Seguretat d'LLM", "Amenaces d'IA", "MITRE ATLAS", "OWASP", "Seguretat de la IA", "CY0-001", "Ciberseguretat"]
tags: ["CompTIA SecAI+", "CY0-001", "OWASP LLM Top 10", "OWASP ML Security Top 10", "MITRE ATLAS", "MIT AI Risk Repository", "injecció de prompts", "elusió de restriccions del model", "enverinament de models", "enverinament de dades", "atac de porta del darrere", "atac troià", "inversió de model", "robatori de model", "inferència de pertinença", "esbiaixament de model", "atac d'aprenentatge per transferència", "atac a la integritat de la sortida", "tractament insegur de sortides", "agència excessiva", "dependència excessiva", "barreres de seguretat del model", "tallafocs de prompts", "cadena de subministrament d'IA", "privilegi mínim"]
cover: "/img/cover/comptia-secai-plus-securing-ai-systems.webp"
coverAlt: "Il·lustració d'un sistema d'IA segur amb capes de protecció al voltant d'un model d'IA, amb elements visuals com xifratge, control d'accés i sistemes de monitoratge, sobre un fons fosc."
coverCaption: "Defenseu els sistemes d'IA contra atacs adversaris per a l'examen CY0-001"
archive-tags: ["jailbreaking"]
---

[Feu clic aquí per tornar a la pàgina del curs CompTIA SecAI+ (en anglès)](https://simeononsecurity.com/secai-plus-start/)

**Protegir els sistemes d'IA** representa el **40%** de l'examen **CompTIA SecAI+ (CY0-001)**, cosa que el converteix en el domini amb més pes de bon tros. Aquest domini tracta com modelitzau les amenaces, controleu i monitoritzau els sistemes d'IA, i després com investigueu atacs i trieu controls compensatoris. *Dediqueu la major part del temps d'estudi aquí. Relaciona les amenaces amb diverses salvaguardes i decideix quines evidències necessites per repetir cada prova.*

Els sistemes d'IA amplien la superfície d'atac. El model, les dades d'entrenament, els prompts, les sortides, els agents que actuen sobre aquestes sortides i la cadena de subministrament que va lliurar el model són tots objectius. Defensau cada capa amb controls dissenyats per a la IA, no només amb els controls de xarxa que ja coneixeu. Aquest domini té sis objectius, i la majoria de preguntes de l'examen són escenaris que us demanen triar el control correcte o identificar l'atac que veieu.

## Recursos per a la modelització d'amenaces d'IA

No inventeu el risc d'IA des de zero. Mapegeu les vostres defenses amb marcs i repositoris publicats perquè cobriu les amenaces conegudes de manera sistemàtica.

| Recurs | Què proporciona |
|----------|------------------|
| **OWASP LLM Top 10** | Els riscos de seguretat més crítics per a les aplicacions d'LLM, com la injecció de prompts i el tractament insegur de sortides |
| **OWASP ML Security Top 10** | Els principals riscos per als sistemes d'aprenentatge automàtic, com l'enverinament de dades i el robatori de model |
| **MITRE ATLAS** | Tàctiques i tècniques reals d'adversaris utilitzades contra sistemes d'IA |
| **MIT AI Risk Repository** | Un catàleg gran i cercable de riscos i danys documentats de la IA |
| **CVE AI Working Group** | Un esforç per estandarditzar com es cataloguen les vulnerabilitats d'IA com a CVE |
| **Marcs de modelització d'amenaces** | Mètodes estructurats com STRIDE aplicats als fluxos de dades i components d'IA |

*MITRE ATLAS reflecteix ATT&CK però per a la IA, així que la mentalitat de tàctiques i tècniques que ja teniu es transfereix directament. Recorreu a ATLAS quan un escenari pregunti com atacaria un model un adversari real.*

Quan modelitzau les amenaces d'un sistema d'IA, mapegeu els fluxos de dades igual que faríeu per a qualsevol aplicació. Identifiqueu les fronteres de confiança al voltant del model, les dades d'entrenament, la interfície de prompts, els consumidors de sortides i les accions dels agents, i pregunteu què podria fer un atacant a cada frontera.

**Tria un recurs (2.1).** Un assistent de suport cita dades de nòmina. Comença per la divulgació d'informació sensible a [Riscos per a les aplicacions amb models de llenguatge segons OWASP](https://genai.owasp.org/llm-top-10/). Esbrina qui ha autoritzat la recuperació. Per avaluar el procés d'entrenament, consulta [Riscos per als sistemes d’aprenentatge automàtic segons OWASP](https://owasp.org/www-project-machine-learning-security-top-10/). Anota la versió consultada perquè OWASP considera aquest projecte d'aprenentatge automàtic un esborrany.

## Controls de model i de passarel·la

Enduriu el model mateix i després poseu-hi davant una passarel·la que inspecti i limiti cada sol·licitud.

**Els controls del model** regeixen el comportament del model mateix:

- **L'avaluació del model** prova el model amb referències i entrades adversàries per confirmar que es comporta de manera segura abans i després del desplegament.
- **Les barreres de seguretat del model** mantenen les entrades i sortides dins de límits segurs bloquejant temes, formats o accions no permesos.
- **Les plantilles de prompt** separen les instruccions i les dades de l'usuari per claredat. No impedeixen que el text no fiable influeixi en un model. Apliqueu les accions sensibles amb comprovacions d'autorització externes.

**Els controls de passarel·la** se situen davant del model i controlen el trànsit:

| Control | Què limita |
|---------|----------------|
| **Tallafocs de prompts** | Inspecciona i filtra els prompts abans que arribin al model |
| **Límit de taxa** | Quantes sol·licituds pot enviar un client en una finestra de temps |
| **Límit de tokens** | El nombre de tokens permesos per sol·licitud o resposta |
| **Quota d'entrada** | La mida i la quantitat de dades que pot enviar un client |
| **Límit de modalitat** | Quins tipus d'entrada s'accepten, com text, imatge o àudio |
| **Control d'accés al punt final** | Quins clients poden arribar al punt final del servei d'IA |

Després de desplegar les barreres de seguretat, heu de demostrar que funcionen. **Les proves i la validació de les barreres de seguretat** sondegen deliberadament el model amb prompts maliciosos i casos límit per confirmar que les barreres bloquegen el que han de bloquejar i permeten l'ús legítim.

*Una barrera de seguretat que mai no heu provat és una barrera de seguretat en què no podeu confiar. Feu proves de red team al vostre tallafocs de prompts abans que ho faci un atacant.*

### Prova els límits de la passarel·la (2.2)

Un assistent accepta **fins a dos fitxers de text per sol·licitud**, d'1 MiB cadascun com a màxim. La passarel·la permet deu sol·licituds per minut i sol·licitant. Prova cada regla per separat amb fitxers sintètics i un interval de recompte nou.

| Sol·licitud d'exemple | Resultat esperat |
|---|---|
| **Dos fitxers de text curts** | Supera els controls |
| **Tres fitxers de text curts** | Rebuig per quantitat |
| **Un fitxer de text de 2 MiB** | Rebuig per mida |
| **Una imatge petita** | Rebuig per modalitat |
| **Onzena sol·licitud vàlida en un minut** | Rebuig per freqüència |

Comprova la **decisió de la passarel·la** i les crides al model en cada rebuig. Espera zero crides. Si el model genera la negativa, consumeix capacitat de processament.

## Control d'accés per a la IA

Restringiu qui i què pot arribar a cada part del sistema. L'objectiu enumera quatre superfícies diferents, i cadascuna necessita la seva pròpia política.

- **L'accés al model** restringeix qui pot consultar, ajustar, exportar o baixar un model.
- **L'accés a les dades** restringeix qui pot llegir o modificar les dades d'entrenament i les dades que un model recupera en temps d'execució.
- **L'accés dels agents** restringeix quines accions pot fer un agent autònom i a quins sistemes pot tocar.
- **L'accés a la xarxa i l'API** autentica i autoritza cada crida a la interfície de l'aplicació d'IA i segmenta la xarxa al seu voltant.

*Apliqueu el privilegi mínim a les quatre superfícies. Un agent que només necessita llegir un calendari no hauria de tenir mai accés d'escriptura als sistemes de producció.*

## Controls de seguretat de dades

Protegiu les dades en els tres estats i reduïu quantes dades sensibles veu el model.

| Estat | Control |
|-------|---------|
| **En trànsit** | Xifratge mentre les dades viatgen per una xarxa, com TLS |
| **En repòs** | Xifratge de les dades d'entrenament, incrustacions i registres emmagatzemats |
| **En ús** | Xifratge o informàtica confidencial mentre les dades es processen a la memòria |

També reduïu el risc de les dades mateixes abans que arribin al model:

- **L'anonimització de dades** busca reduir els vincles amb una persona. Eliminar només els identificadors directes no elimina el risc de reidentificació. Avalueu els identificadors indirectes i el context de publicació previst. Vegeu [Guia del NIST sobre l’eliminació d’identificadors](https://csrc.nist.gov/Pubs/ir/8053/Final).
- **Les etiquetes de classificació de dades** indiquen el grau de sensibilitat. La política i el mecanisme que l’aplica determinen on s’envien les dades.
- **La redacció de dades** elimina permanentment el contingut sensible d'un registre.
- **L'emmascarament de dades** amaga els valors sensibles amb caràcters substituts mentre conserva el format.
- **La minimització de dades** recull i reté només les dades estrictament necessàries.

*La minimització redueix les dades que reculls, conserves i envies. Revisa conjuntament els camps restants per valorar el risc de privadesa.*

**Revisa els identificadors indirectes (2.4).** Una incidència omet el nom de l'empleat, però esmenta l'únic supervisor de nit d'una sucursal petita. Un company reconeix l'autor. Elimina torn i sucursal si només necessites la categoria de l'error. Avalua conjuntament els camps restants abans de considerar anònima la mostra.

**Comprova l’encaminament segons la classificació (2.4).** Dos fitxers amb dades sintètiques tenen etiquetes vàlides, un de públic (Public) i un de restringit (Restricted). La política només permet enviar fitxers públics a un model extern, però el registre d’auditoria indica que tots dos hi han arribat. Suspèn aquesta via i comprova si s’aplica la política abans de la inferència. En repetir la prova, espera una crida al model per al fitxer públic, cap per al restringit i una denegació registrada per aplicació de la política.

### Comprova què envia al model una previsualització emmascarada {#verify-masked-preview-payload}

Un classificador de sol·licituds de suport només necessita la categoria de l’error. La pantalla de revisió emmascara l’adreça de correu, però el registre de la petició mostra que el correu sintètic original arriba al model. El control de visualització funciona i la minimització de dades de sortida falla.

Retén el desplegament fins que la petició de sortida només inclogui la categoria aprovada. Amb un tiquet sintètic nou, inspecciona la petició serialitzada i l’esdeveniment desat. Comprova que la categoria arriba al classificador i que el correu no apareix en cap dels dos registres. [Guia del NIST sobre emmascarament i desidentificació](https://csrc.nist.gov/pubs/sp/800/188/final)

## Monitoratge i auditoria

Vigileu el sistema contínuament, protegiu les proves que produeix i auditeu-ne la qualitat.

- **El monitoratge de prompts** inspecciona tant la consulta que envia un usuari com la resposta que retorna el model per detectar abús o violacions de polítiques.
- **El monitoratge de registres** revisa els registres del sistema i d'accés per detectar anomalies i patrons d'atac.
- **El sanejament dels registres** elimina dades sensibles, com prompts o secrets, dels registres abans d'emmagatzemar-los.
- **La protecció dels registres** protegeix els registres contra manipulació i accés no autoritzat perquè serveixin com a prova.
- Un **nivell de confiança de la resposta** reflecteix com n'està de segur el model sobre una resposta, cosa que ajuda a detectar sortides de baixa confiança que poden ser incorrectes.
- **El monitoratge de taxes** vigila el volum de sol·licituds per client per detectar abús, extracció massiva i intents de denegació de servei.

**El monitoratge de costos d'IA** fa un seguiment de la despesa perquè un atac o un agent descontrolat no generi una factura enorme sense que ningú se n'adoni. Seguiu quatre factors de cost:

| Factor de cost | Què mesureu |
|-------------|------------------|
| **Prompts** | Volum i mida de les consultes entrants |
| **Emmagatzematge** | Cost de mantenir incrustacions, vectors i registres |
| **Resposta** | Tokens generats per tornar als clients |
| **Processament** | Potència de càlcul consumida durant la inferència |

També auditeu el model per qualitat i compliment:

- **Les al·lucinacions** són sortides presentades amb seguretat però falses que senyalau i corregiu.
- **La precisió** mesura com de sovint les sortides són correctes respecte a la veritat de referència.
- **L'auditoria de biaix i equitat** revisa les sortides per detectar comportament injust o discriminatori.
- **L'auditoria d'accés** revisa qui va consultar el model i a quines dades va arribar.

*El monitoratge de costos és un control de seguretat, no només financer. Un pic sobtat de despesa sovint és el primer senyal visible d'un atac de denegació de servei al model o d'una clau d'API filtrada.*

**Investiga un pic de despesa (2.5 i 2.6).** Un servei rep 100 sol·licituds per hora abans i després d'una actualització. La sortida mitjana puja de 200 a 800 tokens per sol·licitud. El volum es quadruplica de 20.000 a 80.000 tokens per hora amb freqüència constant. Compara longituds per versió del model i sol·licitant abans d'atribuir l'augment a abusos.

**Comprova l’esdeveniment desat i els permisos d’accés (2.5).** Afegeix el marcador únic `TEST-PRIVATE-482` a un tiquet de prova sense connexió. L’esdeveniment desat ha de conservar l’ID de la sol·licitud, l’hora i la decisió de la política sense el marcador. Comprova que l’esdeveniment apareix a l’exportació de l’auditor autoritzat i que es denega l’accés al mateix registre a un usuari de prova ordinari. Si el marcador es conserva, ha fallat la depuració del registre. Si algú el llegeix sense permís, ha fallat el control d’accés.

Si les respostes s'allarguen després de canviar una plantilla, **prova un límit de tokens de resposta** amb exemples. Comprova si conserven les proves necessàries. Limitar la freqüència no escurça les respostes.

## Atacs adversaris

Aquest és el cor del domini. Heu de reconèixer cada atac i la capa a què apunta. Agrupeu-los segons què intenta fer l'atacant.

**Atacs al model i al seu entrenament:**

| Atac | Què fa l'atacant |
|--------|------------------------|
| **Enverinament de dades** | Corromp les dades d'entrenament per esbiaixar o sabotejar el model |
| **Enverinament de models** | Manipula els paràmetres del model o el procés d'entrenament per corrompre el comportament |
| **Atac de porta del darrere** | Amaga un desencadenant que fa que el model produeixi un comportament triat per l'atacant |
| **Atac troià** | Incrusta comportament maliciós dins d'un model que sembla normal |
| **Atac d'aprenentatge per transferència** | Altera o explota un model preentrenat perquè l'ajust fi posterior pugui heretar comportament perjudicial. Proveu cada model derivat. |
| **Esbiaixament de model** | Desplaça lentament el comportament d'un model al llarg del temps alimentant-lo amb dades de retroalimentació esbiaixades |
| **Atac a la cadena de subministrament d'IA** | Compromet models, conjunts de dades o biblioteques de tercers abans que els feu servir |

**Atacs a través de prompts i entrades:**

| Atac | Què fa l'atacant |
|--------|------------------------|
| **Injecció de prompts** | Crea una entrada que substitueix les instruccions previstes del model |
| **Jailbreaking** | Eludeix les barreres de seguretat per obtenir sortides prohibides |
| **Manipulació d'entrades** | Pertorba una entrada just prou per forçar una classificació incorrecta |
| **Introducció de biaixos** | Dirigeix el model cap a sortides esbiaixades o injustes |
| **Elusió de les barreres de seguretat de la IA** | Troba una formulació o codificació que evadeix els filtres de seguretat |
| **Manipulació d'integracions d'aplicacions** | Abusa de les eines i connectors connectats al model per actuar sobre altres sistemes |

**Atacs que roben o trenquen el model:**

| Atac | Què fa l'atacant |
|--------|------------------------|
| **Inversió de model** | Reconstrueix dades d'entrenament sensibles a partir de les sortides del model |
| **Robatori de model** | Extreu o clona un model propietari mitjançant consultes repetides |
| **Inferència de pertinença** | Determina si un registre concret era a les dades d'entrenament |
| **Atac a la integritat de la sortida** | Manipula la sortida del model en trànsit perquè els consumidors actuïn sobre resultats falsificats |
| **Denegació de servei al model (DoS)** | Inunda el model amb sol·licituds costoses per esgotar la potència de càlcul i el pressupost |
| **Divulgació d'informació sensible** | Indueix el model a revelar secrets, PII o prompts de sistema |

La inversió de model busca informació sobre exemples d'entrenament o les seves característiques. La inferència de pertinença comprova si un registre era al conjunt d'entrenament. El xifratge protegeix les dades en trànsit i en repòs, però no atura les inferències a partir de sortides autoritzades del model. Limiteu les consultes, mesureu les fuites i considereu mètodes d'entrenament que preservin la privadesa, com la privadesa diferencial.

## Riscos a la capa d'aplicació

L'aplicació i els agents al voltant del model afegeixen riscos propis, extrets de l'OWASP LLM Top 10.

- **El tractament insegur de sortides** confia en la sortida del model sense validació, cosa que habilita atacs posteriors com cross-site scripting o injecció de comandes.
- **El disseny insegur de connectors** exposa els connectors d'un model amb validació d'entrada feble o permisos excessius.
- **L'agència excessiva** concedeix a un agent més autonomia, permisos o accés a eines del que la seva tasca requereix.
- **La dependència excessiva** es dona quan les persones confien en la sortida de la IA sense verificar-la i actuen sobre al·lucinacions o errors.

*Tracteu cada sortida del model com una entrada no fiable per al sistema següent. Aquest sol hàbit tanca bona part de les vulnerabilitats de les aplicacions d'LLM, incloent-hi el tractament insegur de sortides i l'abús d'integracions.*

## Controls compensatoris

Quan analitzeu les proves d'un atac, trieu controls compensatoris que contradiguin directament el que heu observat. Aparelleu el control amb l'atac.

| Control | Atacs que contraresta |
|---------|---------------------|
| **Tallafocs de prompts** | Injecció de prompts, jailbreaking, elusió de barreres de seguretat |
| **Barreres de seguretat del model** | Jailbreaking, divulgació d'informació sensible, sortides esbiaixades |
| **Plantilles de prompt** | Milloren l'estructura de l'entrada, però no apliquen protecció contra la injecció de prompts |
| **Controls d'accés** | Robatori de model, accés no autoritzat a dades, abús d'agents |
| **Privilegi mínim** | Agència excessiva, manipulació d'integracions d'aplicacions |
| **Controls d'integritat de dades** | Enverinament de dades, esbiaixament de model, manipulació de la cadena de subministrament |
| **Xifratge** | Escolta o manipulació en trànsit i exposició de dades emmagatzemades. No impedeix la inferència a partir de sortides autoritzades. |
| **Limitació de taxes** | Denegació de servei al model, robatori de model, inferència de pertinença |

*Tria un control a partir de les proves, comprova’n l’efecte i documenta el risc residual.*

**Comprova la capacitat de processament i el nombre de sol·licituds (2.6).** Un servei permet deu sol·licituds per minut. Els processos de treball disposen en conjunt de 240 segons de processament en aquest interval. Cadascuna de les vuit tasques acceptades requereix 35 segons, 280 en total. El límit de sol·licituds admet el lot, però la demanda supera la capacitat en 40 segons de processament. Limita la feina per sol·licitud i executa una mostra representativa de sol·licituds curtes i llargues. Compara el temps d’espera a la cua amb l’objectiu del servei i comprova que les respostes aprovades encara inclouen la informació necessària.

## Objectius de l'examen sobre dades en ús i priorització de riscos del model

Protegeix les dades durant el processament, l'emmagatzematge i la transmissió. La computació confidencial i els enclavaments segurs protegeixen certes càrregues segons la plataforma i el desplegament. Mantén controls d'accés, gestió de claus, tractament segur d'entrades i verificació de l'operador. Documenta quines dades entren, on es processen, qui controla les claus i com es conserven resultats i registres.

Prioritza les troballes per actiu afectat, interfície accessible, sensibilitat, facilitat d'explotació, impacte empresarial i defenses existents. La puntuació d'una CVE orienta l'avaluació del component vulnerable. Per si sola no mesura una via d'injecció d'instruccions, el comportament del model ni el perjudici comercial posterior. Registra proves i incertesa de cada nivell de gravetat i torna a comprovar la via concreta després de la mitigació. Compara amb el [mapa d'objectius de CY0-001 (en anglès)](https://simeononsecurity.com/secai-plus-start/) i la documentació pública de seguretat de la plataforma.

## Límits dels controls i qualitat de les proves

Els controls redueixen riscos sense demostrar seguretat total. Els filtres i les barreres passen per alt alguns atacs indirectes, multilingües, codificats o per etapes. Combina'ls amb permisos mínims per a les eines, validació de sortides, aprovació d'accions importants i proves basades en fluxos reals. Una prova superada només avala aquell cas i configuració.

La confiança només és útil si calibres la puntuació per a la tasca i la contrastes amb resultats coneguts. Una xifra alta no garanteix encert. Molts models generatius no ofereixen una probabilitat fiable de veracitat. Davant errors d'impacte significatiu, exigeix proves independents o revisió humana.

La inferència ordinària no implica xifratge durant l'ús. Amb maquinari, càrrega, certificació i lliurament de claus adequats, la computació confidencial protegeix certs processos davant alguns operadors. Registra el límit de confiança i l'exposició residual. Abans d'afirmar l'esborrament, verifica la supressió en rèpliques, memòries cau, registres, còpies de seguretat i conjunts derivats.

## Investiga un resultat de cerca entre equips

Un assistent cita un document salarial restringit en respondre a un usuari de suport. *On ha fallat la primera decisió d'accés?*

| Objectiu | Comprovació | Decisió esperada |
|---|---|---|
| **2.1 Model d'amenaces** | Segueix la sol·licitud per la passarel·la, el recuperador, el model i la memòria cau de respostes. | Marca els canvis d'identitat o de permisos del document. |
| **2.2 Controls del sistema** | Compara una resposta nova i una de desada amb dades sintètiques. | La memòria cau ha de respectar els permisos del sol·licitant actual. |
| **2.3 Accés** | Compara cerques d'un revisor de nòmines i un usuari de suport. | Només el revisor rep el passatge restringit. |
| **2.4 Tractament de dades** | Examina el text enviat al model. | Exclou passatges sense autorització abans de la inferència encara que un filtre els amagui després. |
| **2.5 Monitoratge** | Relaciona ID de sol·licitud, rol, ID de document, decisió i estat de la memòria cau. | Permet reconstruir la decisió sense registrar textos salarials. |
| **2.6 Resposta** | Distingeix entre recuperació i memòria cau compartida com a origen. | Aïlla la via afectada, corregeix el filtratge o l'aïllament de la memòria cau i repeteix ambdós controls després de revocar el rol. |

**Interpreta la repetició amb cura.** En revocar el rol de nòmines del revisor, tots dos usuaris han de rebre una denegació. Fes servir un altre revisor autoritzat com a control positiu per distingir una caiguda total d'una correcció eficaç.

## Comprova l’accés abans de la inferència (2.3 / 2.4)

Al [laboratori de publicació fora de línia (en anglès)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab), la sol·licitud `restricted-guide` té una resposta ajornada. El registre d’entrada mostra que el context enviat al model conté `review-guide` a la revisió r4. Comprova l’accés al punt d’entrada del model i compara’l amb la resposta visible. L’ajornament limita què veu l’usuari, però el registre revela l’error anterior.

Exigeix un context buit per a la sol·licitud restringida. Comprova també que el revisor autoritzat rep la font aprovada i obté el resultat permès. Executa totes dues proves. Si tots dos contextos són buits, falla la prova del cas autoritzat.

### Diferencia una prova autoritzada absent d’una de fallida {#compare-authorized-retrieval-controls}

En una còpia de `release-retested.json`, mantén `restricted-guide` i assigna `{}` al context de `reviewer-draft`. En una altra còpia, elimina tota la sol·licitud `reviewer-draft`. Executa el verificador fora de línia sobre les dues còpies.

Les dues comprovacions retornen el codi de sortida `1`. La primera indica que el context de la sol·licitud autoritzada no coincideix amb l’esperat. La segona indica que falta una prova. Restaura la sol·licitud amb `review-guide` a `r4`, comprova l’acció d’esborrany esperada i confirma que el context restringit continua buit.

## Passos següents

Amb els sistemes d'IA defensats, continueu amb [Seguretat assistida per IA (en anglès)](https://simeononsecurity.com/secai-plus/ai-assisted-security/) per convertir la IA en una eina defensiva, i després amb [Governança, risc i compliment de la IA (en anglès)](https://simeononsecurity.com/secai-plus/ai-governance-risk-compliance/) per gestionar-la de manera responsable. Reviseu els fonaments a [Conceptes bàsics de IA](/secai-plus/basic-ai-concepts/) i torneu al [Curs CompTIA SecAI+ (en anglès)](https://simeononsecurity.com/secai-plus-start/).
