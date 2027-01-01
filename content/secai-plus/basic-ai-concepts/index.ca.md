---
title: "CompTIA SecAI+ CY0-001: Fonaments d’IA i verificació de procedència"
date: 2025-01-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Verifica les revisions recuperades i determina què acredita la procedència signada d’un vídeo."
genre: ["Curs CompTIA SecAI+", "Conceptes d'IA", "Aprenentatge automàtic", "Aprenentatge profund", "Models de llenguatge grans", "IA generativa", "Gestió de dades", "Seguretat de la IA", "CY0-001", "Intel·ligència artificial"]
tags: ["CompTIA SecAI+", "CY0-001", "aprenentatge automàtic", "aprenentatge profund", "transformadors", "IA generativa", "models de llenguatge grans", "models de llenguatge petits", "enginyeria de prompts", "prompts de sistema", "ajust fi", "quantització", "poda", "generació augmentada per recuperació", "incrustacions vectorials", "emmagatzematge vectorial", "llinatge de dades", "procedència de dades", "integritat de dades", "cicle de vida de la IA", "humà en el bucle", "fonaments de la IA"]
cover: "/img/cover/futuristic-data-center-cloud-computing-illustration.webp"
coverAlt: "Un centre de dades futurista ple de fileres de bastidors de servidors lluents i pantalles hologràfiques, sobre un fons fosc amb accents vius de blau i verd."
coverCaption: "Domineu els fonaments de la IA darrere l'examen CY0-001"
---

[Feu clic aquí per tornar a la pàgina del curs CompTIA SecAI+ (en anglès)](https://simeononsecurity.com/secai-plus-start/)

**Els conceptes bàsics de IA relacionats amb la ciberseguretat** representen el **17%** de l'examen **CompTIA SecAI+ (CY0-001)**. Aquest domini estableix el vocabulari comú que necessiteu abans de poder protegir la IA o fer-la servir per defensar una xarxa. *No podeu protegir un sistema que no enteneu, així que domineu primer aquests termes. Tots els dominis posteriors els donen per sabuts.*

La IA no és màgia. És estadística, dades i potència de càlcul treballant juntes. Un cop veieu com aprenen els models, com els dirigeixen els prompts, com la qualitat de les dades modela el seu comportament i com un model recorre el seu cicle de vida, els riscos de seguretat es fan evidents i les defenses tenen sentit. Aquest domini té tres objectius: comparar tipus i tècniques d'IA, explicar la seguretat de les dades per a la IA i explicar la seguretat al llarg del cicle de vida de la IA.

## Fonaments de la IA i l'aprenentatge automàtic

El camp s'organitza en capes. Cada capa interna és un enfocament més específic per construir sistemes que imiten el raonament humà.

| Terme | Què significa |
|------|---------------|
| **Intel·ligència artificial (IA)** | Qualsevol sistema que imita el raonament o la presa de decisions humana |
| **Aprenentatge automàtic (ML)** | Sistemes que aprenen patrons a partir de dades en lloc de seguir regles explícites |
| **Aprenentatge profund** | Aprenentatge automàtic que utilitza xarxes neuronals de moltes capes per modelar patrons complexos |
| **IA generativa** | IA que crea contingut nou, com text, imatges, àudio o codi |
| **Aprenentatge estadístic** | Obtenir inferències de les dades amb mètodes estadístics en lloc de lògica escrita a mà |

*L'aprenentatge estadístic sustenta tot l'aprenentatge automàtic. Quan vegeu una pregunta sobre com "aprèn" un model, la resposta gairebé sempre és l'extracció de patrons de les dades, no regles programades.*

## Arquitectures clau de models

Uns quants dissenys concrets impulsen la IA moderna, i l'examen espera que els distingiu.

- Un **transformador** és l'arquitectura de xarxa neuronal que hi ha darrere dels models de llenguatge moderns. Utilitza un mecanisme d'atenció per ponderar com es relacionen les parts de l'entrada, cosa que li permet gestionar bé contextos llargs.
- Una **xarxa generativa adversarial (GAN)** aparella dues xarxes competidores. Un generador crea dades falses i un discriminador les jutja, i el generador millora fins que el discriminador ja no pot distingir la seva sortida de les dades reals.
- El **processament del llenguatge natural (NLP)** és el conjunt de tècniques que permeten a les màquines entendre, interpretar i produir llenguatge humà.
- Un **model de llenguatge gran (LLM)** és un model de NLP entrenat amb corpus de text enormes per generar i raonar sobre el llenguatge.
- Un **model de llenguatge petit (SLM)** és un model compacte ajustat per a l'eficiència i l'ús en el dispositiu quan importen el cost, la latència i la privadesa.

*Les GAN són el motor dels deepfakes, que tornen al domini 3. Recordeu l'aparellament generador contra discriminador.*

## Tècniques d'entrenament de models

Com aprèn un model determina quines dades necessita i on pot fallar.

| Mètode | Com entrena |
|--------|---------------|
| **Aprenentatge supervisat** | Aprèn de parelles d'entrada i sortida etiquetades |
| **Aprenentatge no supervisat** | Troba estructura i agrupacions en dades no etiquetades |
| **Aprenentatge per reforç** | Aprèn de recompenses i penalitzacions mentre interactua amb un entorn |
| **Aprenentatge federat** | Entrena localment i comparteix actualitzacions del model per agregar-les en lloc d'ajuntar habitualment registres d'entrenament en brut |

L'aprenentatge federat redueix les transferències habituals de dades en brut, però no garanteix la privadesa. Les actualitzacions del model i el model entrenat poden revelar informació sobre els participants. Avalueu el flux de dades, apliqueu proteccions adequades com l'agregació segura quan calgui i proveu el risc per a la privadesa. Vegeu l'[anàlisi de NIST sobre atacs a la privadesa en aprenentatge federat](https://www.nist.gov/blogs/cybersecurity-insights/privacy-attacks-federated-learning).

Després de l'entrenament base, adapteu i reduïu el model per a producció:

- **L'ajust fi** afegeix entrenament addicional per adaptar un model preentrenat a una tasca o un domini concret.
- **La poda** elimina pesos innecessaris per reduir un model sense una pèrdua important de precisió.
- **La quantització** redueix la precisió numèrica dels pesos per estalviar memòria i executar-se més ràpid.
- **La validació del model** prova un model entrenat amb dades reservades per confirmar que generalitza en lloc de memoritzar.
- Una **època** és una passada completa de tot el conjunt de dades d'entrenament pel model.

### Compara un model més petit amb un de referència

Un equip vol classificar incidències més de pressa. La **poda** elimina determinats paràmetres o estructures. La **quantificació** redueix la precisió numèrica. Mesura totes dues tècniques al maquinari de destinació. Cap no garanteix més velocitat ni el manteniment de l'exactitud per a les classes poc freqüents.

Per a l'**objectiu 1.1**, compara els models amb els mateixos casos reservats. Si el de referència detecta 19 de 20 incidències urgents i el petit en detecta 15, la sensibilitat baixa del 95 % al 75 %. *Si exigeixes una sensibilitat mínima del 90 % per a incidències urgents, descarta el model petit encara que millori l'exactitud global.*

## Enginyeria de prompts

Dirigiu el comportament d'un model mitjançant els prompts i els rols que li doneu, sense reentrenar-lo.

- Un **prompt de sistema** estableix el rol, les regles i les restriccions del model abans que arribi cap entrada de l'usuari.
- Un **prompt d'usuari** és l'entrada que proporciona una persona durant la conversa.
- Un **rol de sistema** assigna la persona o funció que el model ha d'adoptar, com un revisor de seguretat estricte o un tutor útil.
- Una **plantilla de prompt** és una estructura reutilitzable i parametritzada per obtenir entrades i sortides coherents. No és una frontera d'autorització.

El nombre d'exemples que incloeu al prompt també modela la resposta:

| Tècnica | Exemples donats |
|-----------|----------------|
| **Prompt sense exemples (zero-shot)** | Cap, el model es basa en l'entrenament previ |
| **Prompt amb un exemple (one-shot)** | Un sol exemple a seguir |
| **Prompt amb diversos exemples (multi-shot)** | Diversos exemples per establir el patró |

Les plantilles de prompt i els prompts de sistema guien el comportament. Apliqueu els permisos d'accés i d'eines fora del model. Proveu les entrades no fiables per detectar la substitució d'instruccions.

### Comprova què copia el model dels exemples (objectiu 1.1)

El resum d’una incidència exigeix el camp `owner`. La instrucció de sistema demana `unknown` quan la incidència no identifica la persona responsable. Mantén el mateix model, la mateixa regla i la mateixa incidència nova en cada comparació. En les respostes donades, el prompt sense exemples retorna `unknown`. Amb un sol exemple, la resposta copia `NetOps` tot i que la incidència no indica cap responsable. Amb dos exemples, un amb responsable i un sense, retorna `unknown`. Dona per correctes el primer i el tercer resultats. Prova incidències noves de tots dos tipus abans d’adoptar la plantilla.

## Processament de dades per a la IA

Els models només són tan bons com les seves dades, així que gestioneu-les i verifiqueu-les a cada pas.

- **La neteja de dades** corregeix o elimina registres inexactes, incomplets i duplicats.
- **La verificació de dades** confirma que les dades són correctes i aptes per a l'objectiu abans de l'entrenament.
- **El llinatge de dades** documenta el camí de les dades des de l'origen passant per cada transformació.
- **La procedència de dades** estableix d'on provenien originalment les dades i com es van produir.
- **La integritat de dades** garanteix que les dades siguin exactes i no alterades al llarg de la seva vida.
- **L'augmentació de dades** amplia un conjunt de dades creant còpies modificades de registres existents.
- **L'equilibri de dades** ajusta les proporcions de classes perquè el model no estigui esbiaixat cap a les classes majoritàries.

*El llinatge i la procedència confonen molta gent. La procedència és l'origen, el llinatge és el viatge complet, incloent-hi cada canvi pel camí.*

**Evita fuites de dades entre conjunts (1.2 i 1.3).** Agrupa els registres per incident abans de separar entrenament, validació i prova. Per a aquesta comparació, aplica l'augment de dades i l'equilibratge de classes només a l'entrenament. Mantén freqüències de classe realistes al conjunt d'avaluació final. Si dues versions d'una incidència queden en conjunts diferents, torna a agrupar i repeteix l'avaluació.

## Tipus de dades

Les dades es presenten en tres formes, i la forma determina com les emmagatzemeu i les processeu.

| Tipus | Estructura | Exemple |
|------|-----------|---------|
| **Estructurades** | Esquema rígid de files i columnes | Una taula de base de dades relacional |
| **Semiestructurades** | Etiquetes o claus però sense esquema fix | JSON, XML o fitxers de registre |
| **No estructurades** | Sense model predefinit | Text lliure, imatges, àudio o vídeo |

## Fonamentació amb RAG

Per mantenir les sortides exactes i actualitzades, fonamenteu un model en coneixement extern de confiança en lloc de dependre només del que va memoritzar durant l'entrenament.

- **La generació augmentada per recuperació (RAG)** recupera documents rellevants en el moment de la consulta i els alimenta al model perquè la resposta es fonamenti en les vostres fonts de confiança.
- **Les incrustacions** són representacions vectorials numèriques de dades que capturen el significat, de manera que els elements similars queden a prop els uns dels altres en l'espai vectorial.
- **L'emmagatzematge vectorial** és una base de dades d'incrustacions que permet cerques ràpides per similitud per trobar el contingut més rellevant per a una consulta.
- **La marca d'aigua** incrusta un senyal oculta i detectable per identificar contingut generat per IA o per fer una empremta d'un model.

**Què indica l'absència d'una marca d'aigua (1.2)?** Un detector no troba la marca en una còpia comprimida d'un vídeo de formació. Anota «marca no detectada» i demana l'original i el registre de procedència. Un generador aliè al sistema de marcatge o una errada de detecció donarien el mateix resultat. [Guia del NIST sobre procedència signada](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf) explica l'efecte de l'edició sobre la detecció.

*La RAG redueix les al·lucinacions donant al model fets que pot citar, però els documents recuperats esdevenen una nova superfície d'atac. Els documents d'origen enverinats arriben directament a la resposta.*

### Comprova què acredita una procedència signada {#verify-signed-media-provenance}

Una persona revisora rep dues còpies d’un vídeo d’entrenament sintètic. Per a la còpia A, l’eina de verificació confirma que el registre de procedència signat correspon al fitxer i que el signant consta a la llista d’editors aprovats. El registre descriu una escena preparada. La còpia B és una pujada comprimida per separat i no té cap registre de procedència disponible.

Per a A, registra el vincle verificat, el signant aprovat i el caràcter preparat que declara el registre. Per a B, deixa l’origen sense verificar i demana l’original o una relació documentada amb la versió aprovada. Demana proves independents abans de considerar qualsevol dels dos vídeos una prova d’un fet real. [Guia del NIST sobre procedència signada](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf)

## El cicle de vida segur de la IA

La seguretat no és un pas que afegiu al final. La incorporeu a cada etapa del cicle de vida del desenvolupament del model, des de la primera pregunta de negoci fins al manteniment continu.

| Etapa | Què passa | Focus de seguretat |
|-------|--------------|----------------|
| **Cas d'ús de negoci** | Definiu el problema i confirmeu que encaixa amb necessitats reals | Alineeu el projecte amb els objectius corporatius abans de gastar |
| **Recollida de dades** | Recolliu les dades amb què aprendrà el model | Verifiqueu la fiabilitat i l'autenticitat de cada font |
| **Preparació de dades** | Netegeu, etiqueteu, equilibreu i transformeu les dades | Protegiu la integritat i elimineu els camps sensibles aviat |
| **Desenvolupament o selecció del model** | Construïu o trieu el model | Reviseu models i biblioteques de tercers pel risc de cadena de subministrament |
| **Avaluació del model** | Mesureu la precisió, el biaix i la robustesa | Proveu amb entrades adversàries, no només amb dades netes |
| **Desplegament** | Allibereu el model a producció | Apliqueu controls d'accés, barreres de seguretat i xifratge |
| **Validació** | Confirmeu que el model desplegat es comporta com cal | Comproveu que generalitza i compleix els requisits en producció |
| **Monitoratge i manteniment** | Vigileu el model en producció al llarg del temps | Detecteu deriva, abús, pics de cost i precisió degradada |
| **Retroalimentació i iteració** | Torneu els resultats del món real a la millora | Protegiu el bucle de retroalimentació contra l'enverinament i el biaix |

*L'examen planteja moltes preguntes com "en quina etapa s'hauria d'aplicar aquest control?". Ancora cada control a la seva etapa del cicle de vida en lloc de memoritzar controls aïllats.*

Quan trieu les fonts de dades, hi ha dues qualitats que importen més:

- **La fiabilitat** significa que la font és fiable i no conté registres maliciosos ni de baixa qualitat.
- **L'autenticitat** significa que les dades són genuïnes i no s'han falsificat ni manipulat durant el trànsit.

## Disseny de IA centrat en les persones

La IA responsable manté les persones al control de les decisions importants. Els objectius enumeren tres nivells de participació humana.

- **Humà en el bucle** situa una persona dins del camí de decisió per revisar o aprovar sortides concretes de la IA abans que tinguin efecte.
- **La supervisió humana** és la vigilància més àmplia i contínua del comportament i els resultats globals del sistema.
- **La validació humana** fa que una persona confirmi que la sortida d'un model és correcta abans de confiar-hi o actuar-hi.

*Feu servir humà en el bucle quan una decisió individual necessita aprovació, i supervisió humana quan governeu el sistema en conjunt. La distinció apareix tant en aquest domini com en el domini 4.*

## Interpreta els resultats de la IA sense exagerar

Els conceptes se superposen i no formen una jerarquia estricta. L'aprenentatge estadístic agrupa nombrosos mètodes i sovint inclou l'aprenentatge automàtic. La IA generativa designa una família de tasques. Els transformadors i les GAN són arquitectures. Un sistema generatiu pot prescindir de totes dues.

Un LLM genera una continuació probable a partir de l'entrada i dels paràmetres apresos. La fluïdesa no demostra un raonament correcte, dades actuals ni accés a una font autoritzada. Contrasta la resposta amb la tasca, les proves i l'impacte abans de refiar-te'n. El prompt o el rol modifica les instruccions sense imposar permisos ni confidencialitat.

RAG afegeix material recuperat al context sense garantir dades correctes ni citacions. Comprova la titularitat, la vigència, els permisos i la qualitat de la recuperació. Tracta el text com a entrada no fiable per possibles instruccions malicioses o dades manipulades. Verifica l'autorització durant la recuperació i exigeix referències a passatges concrets quan calguin proves.

La validació amb dades reservades mesura la generalització abans del llançament. En producció, comprova si la configuració correspon al model aprovat, si el comportament varia i si els usuaris aconsegueixen generar respostes insegures. Documenta la partició de dades, les condicions i el llindar d'acceptació per delimitar el resultat.

## Matisos sobre els hipertrucatges i els formats estructurats (objectius 1.1 i 1.2)

Les xarxes generatives antagòniques (GAN) produeixen contingut sintètic i hipertrucatges. Els models de difusió i altres models generatius també creen o modifiquen contingut. La família del model aporta context sense demostrar l'autenticitat d'una imatge, una veu o un vídeo.

JSON i XML admeten esquemes i validació sense exigir un esquema universal. JSON Schema i XML Schema permeten imposar estructures, tipus i restriccions per aplicació. Valida amb l'esquema esperat pel sistema receptor i conserva de manera segura les entrades inesperades o mal formades per analitzar-les.

## Verifica la revisió de la font recuperada (1.2)

Al [laboratori de publicació fora de línia (en anglès)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab), compara la sol·licitud `public-guide` amb l’inventari de documents aprovats. La resposta sembla plausible. L’entrada del model fa servir la revisió r2 de la guia de suport i la política exigeix la r3.

Anota la sol·licitud, l’identificador del document i les revisions observada i aprovada. Demana al responsable de la recuperació quina versió ha rebut el model. L’identificador confirma de quin document es tracta i la revisió indica la còpia concreta. A la repetició de la prova, espera `support-guide` a la revisió r3 i una resposta pel flux aprovat.

## Passos següents

Amb els fonaments establerts, continueu amb [Protegir els sistemes d'IA](/secai-plus/securing-ai-systems/) per defensar els models contra atacs adversaris, i després amb [Seguretat assistida per IA (en anglès)](https://simeononsecurity.com/secai-plus/ai-assisted-security/) per posar la IA a treballar en la defensa. Torneu al [Curs CompTIA SecAI+ (en anglès)](https://simeononsecurity.com/secai-plus-start/) i reviseu els [consells per aprovar els exàmens CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/).
