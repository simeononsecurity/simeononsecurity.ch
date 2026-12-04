---
title: "Criptografia postquàntica i RSA: què cal migrar i què encara en bloqueja el desplegament"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Compara els riscos quàntics per a RSA i AES, revisa les estimacions d’atac a RSA-2048 i planifica una migració postquàntica tenint en compte TLS, el suport dels proveïdors i FIPS 140-3."
genre: ["Criptografia", "Ciberseguretat"]
tags: ["criptografia postquàntica", "RSA", "ML-KEM", "ML-DSA", "TLS 1.3", "FIPS 140-3", "migració criptogràfica"]
cover: "/img/cover/post-quantum-cryptography-rsa-migration.webp"
coverAlt: "Il·lustració editorial d’un anell i una xarxa de punts connectats al costat d’un encapsulat de semiconductors"
coverCaption: ""
---

La **criptografia postquàntica (PQC)** substitueix els algorismes de clau pública que un ordinador quàntic prou potent podria trencar per les seves bases matemàtiques. La millora de seguretat prové de canviar el problema difícil. RSA depèn de la dificultat de factoritzar un nombre enter gran. **ML-KEM**, l’estàndard del NIST per establir claus postquàntiques, depèn d’un problema de retícules per al qual no es coneix cap atac pràctic amb els paràmetres estandarditzats. El xifratge simètric modern, com AES, té una funció diferent i continua formant part del disseny. [Visió general del NIST sobre criptografia postquàntica](https://www.nist.gov/cybersecurity/what-post-quantum-cryptography) · [Full de ruta de transició del NIST](https://csrc.nist.gov/pubs/ir/8547/final)

**RSA-2048 és vulnerable en teoria. A 3 de desembre de 2026, no hi ha cap trencament verificat públicament d’un mòdul RSA-2048 generat correctament.** L’algorisme quàntic existeix. Les demostracions públiques de maquinari encara són lluny del càlcul amb correcció d’errors necessari per a un atac complet. La recerca assistida per IA ha reduït algunes estimacions de la feina necessària. Aquests avenços mereixen atenció fins i tot abans que hi hagi el maquinari adequat. [Full de ruta de transició del NIST](https://csrc.nist.gov/pubs/ir/8547/final) · [Avaluació del BSI de desembre de 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html) · [Recerca assistida per IA de circuits RSA-2048](https://arxiv.org/abs/2611.31158)

Comença per les **connexions que transporten informació que val la pena robar ara i desxifrar més endavant**. Actualitza l’establiment de claus a cada tram de xarxa rellevant i, després, migra l’autenticació i la signatura per vies pròpies. Alguns desplegaments ja disposen d’estàndards i suport de programari. El bloqueig apareix quan una aplicació amaga el paràmetre, un dels parells no pot negociar el grup o el **mòdul FIPS 140-3** requerit no ofereix un servei aprovat per a l’operació.

## Idees clau

- **RSA i les corbes el·líptiques comparteixen una debilitat quàntica.** Les claus RSA més grans augmenten el marge de seguretat clàssic, però mantenen el problema de la factorització. L’algorisme de Shor també s’aplica als problemes del logaritme discret que fonamenten els esquemes habituals de Diffie-Hellman i de corbes el·líptiques.
- **Un futur trencament de RSA-2048 també requeriria temps.** Les estimacions publicades per a algunes màquines hipotètiques van d’hores a dies, amb grans diferències d’arquitectura i d’hipòtesis sobre els recursos. AES afronta una altra amenaça quàntica: una acceleració general de la cerca de claus.
- **Una connexió segura fa diverses tasques criptogràfiques.** Una connexió TLS pot utilitzar l’establiment híbrid de claus ML-KEM, un certificat RSA o ECDSA i AES-GCM per a les dades en trànsit. Cada elecció respon una pregunta de seguretat diferent.
- **FIPS 203 i FIPS 140-3 responen preguntes diferents.** El primer defineix ML-KEM. El segon cobreix els requisits de validació d’un mòdul criptogràfic concret. Confirma l’operació aprovada en la versió, plataforma i mode exactes que valores.
- **Fes servir proves de negociació.** Que una nota de versió digui que un navegador, balancejador de càrrega, VPN, aplicació o servidor admet PQC diu poca cosa d’una sessió fins que comprovis els dos extrems i l’algorisme seleccionat.
- **Protegeix ara els vincles de confiança de llarga durada.** Els registres confidencials són una prioritat a curt termini perquè les captures es conserven. Planifica aviat també el microprogramari, les arrels dels certificats i la signatura d’artefactes, perquè substituir les claus de verificació requereix temps.

## Què fa que la criptografia postquàntica sigui més forta que RSA?

### El problema difícil canvia

RSA utilitza un mòdul format multiplicant nombres primers grans. Els ordinadors clàssics no tenen cap mètode general pràctic per factoritzar un mòdul RSA generat correctament i de la mida recomanada. Un **ordinador quàntic rellevant per a la criptoanàlisi**, abreujat de vegades CRQC, tindria prou recursos quàntics fiables per executar l’algorisme de Shor amb paràmetres criptogràfics reals. L’algorisme de Shor resol la factorització d’enters i els logaritmes discrets en temps polinòmic dins del model quàntic pertinent. [NIST IR 8547, algorismes vulnerables a la computació quàntica](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

Passar de RSA-2048 a **RSA-3072** millora el marge clàssic. Les directrius del NIST sobre gestió de claus associen aquestes mides de mòdul amb uns 112 i 128 bits de força de seguretat clàssica, respectivament. Cap dels dos canvis substitueix la hipòtesi de la factorització. **ECDH, ECDSA i EdDSA** utilitzen corbes el·líptiques amb claus públiques molt més petites, però l’algorisme de Shor també s’aplica al problema de logaritme discret subjacent. [Directrius del NIST sobre gestió de claus](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**ML-KEM** canvia el problema subjacent per Module Learning With Errors. Una manera útil d’entendre el nom és imaginar un conjunt extens d’equacions estructurades amb petits errors afegits. Recuperar la informació oculta a partir de les dades públiques requereix resoldre un problema diferent de factoritzar RSA o calcular un logaritme discret en una corba el·líptica. **ML-DSA** també es basa en retícules estructurades, però fa una altra tasca criptogràfica. **SLH-DSA** crea signatures a partir de funcions hash i ofereix una alternativa de signatura aprovada d’una altra família matemàtica. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

### Què han demostrat els processadors quàntics actuals

Un **qubit físic** és un element de maquinari sotmès a soroll. Un **qubit lògic** codifica informació quàntica en diversos qubits físics perquè la màquina detecti i corregeixi errors mentre calcula. La mesura rellevant és quantes operacions lògiques fiables manté la màquina durant un càlcul gran. Un recompte brut de qubits no inclou les taxes d’error, les operacions admeses ni el temps necessari per completar un circuit. [Recerca del NIST sobre computació tolerant a fallades amb àtoms neutres](https://www.nist.gov/publications/fault-tolerant-neutral-atom-architecture-universal-quantum-computation)

El desembre de 2026, investigadors de Quantinuum van informar de **descodificació d’errors en temps real i operacions lògiques universals** a Helios, amb un codi que representa vuit qubits lògics en 30 qubits físics. L’experiment mostra un mètode per corregir errors durant operacions útils en un bloc petit codificat. Una execució completa de Shor requeriria un sistema molt més gran, capaç de mantenir les operacions lògiques i la correcció d’errors necessàries durant tot el càlcul. Els experiments amb enters petits o circuits amb resultats coneguts no demostren aquesta capacitat. [Informe de maquinari de Quantinuum](https://www.quantinuum.com/blog/quantinuum-demonstrates-real-time-decoding-with-universal-logic) · [Article experimental](https://arxiv.org/abs/2612.02257)

### Quant trigaria un atac quàntic contra RSA-2048?

**El temps polinòmic descriu com escala la feina amb la mida de l’entrada.** Per a una mida de clau concreta, la màquina encara ha d’executar un circuit gran. El temps depèn de la rapidesa amb què corregeix errors, executa operacions lògiques i respon a les mesures. Més maquinari permet que un disseny executi part de la feina en paral·lel. Dissenys diferents produeixen estimacions diferents per a una mateixa mida de clau. [Article de Shor sobre factorització](https://arxiv.org/abs/quant-ph/9508027) · [Estimació de recursos de Google per a RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)

| Estimació publicada per a un mòdul RSA-2048 | Qubits físics modelats | Temps d’execució previst |
|---|---:|---:|
| Craig Gidney, Google Quantum AI, 2025 | Menys d’un milió de qubits sorollosos | Menys d’una setmana |
| Pappalardo i col·laboradors, 2026, disseny compacte de cat qubits | Uns 23.000 cat qubits | 3,14 dies |
| Pappalardo i col·laboradors, 2026, disseny més ràpid de cat qubits | Uns 611.000 cat qubits | 1,25 hores |

Són **estimacions de recursos per a màquines proposades**. Tots dos estudis assumeixen un cicle de correcció d’errors d’1 microsegon i un temps de reacció del control de 10 microsegons. Gidney fa servir un codi de superfície i una taxa d’error de porta del 0,1 %. Les configuracions de cat qubits citades assumeixen una probabilitat d’inversió de fase a nivell de circuit del 0,05 % i cap inversió de bit. Els recomptes bruts de qubits entre dissenys no mesuren capacitats equivalents. Les estimacions indiquen quant podria durar una execució quan hi hagi maquinari adequat. No indiquen quan estarà disponible. [Estimació de recursos de Google](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/) · [Estimacions de recursos per a cat qubits](https://arxiv.org/abs/2610.37839v2)

**Una execució reeixida apunta a un mòdul.** Recuperar la clau privada d’un certificat RSA reutilitzat afectaria tots els sistemes que depenen de la mateixa clau. La resta de claus generades de manera independent encara requeririen atacs separats, i les sessions TLS anteriors amb forward secrecy tenen els seus propis intercanvis efímers. Tingues present aquesta diferència quan inventariïs les claus compartides dels certificats i el transport de claus RSA antic. [NIST SP 800-56B Rev. 2](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final) · [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

### Per què AES continua a la pila

**AES** protegeix grans volums de dades amb una clau secreta que comparteixen les dues parts. Shor explota la factorització i els logaritmes discrets, les matemàtiques dels esquemes tradicionals de clau pública. Per a AES, l’amenaça quàntica genèrica és **l’algorisme de Grover**, que redueix els intents d’una cerca idealitzada de claus d’aproximadament `2^k` a `2^(k/2)` per a una clau de `k` bits. Això és una acceleració quadràtica. El cost de la cerca continua creixent exponencialment amb la longitud de la clau. [Estàndard AES del NIST](https://csrc.nist.gov/pubs/fips/197/final) · [Preguntes freqüents PQC del NIST sobre l’algorisme de Grover](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs)

| Xifratge simètric | Cerca exhaustiva clàssica, ordre d’intents | Cerca idealitzada de Grover, ordre de consultes |
|---|---:|---:|
| AES-128 | `2^128` | `2^64` |
| AES-192 | `2^192` | `2^96` |
| AES-256 | `2^256` | `2^128` |

La columna dreta compta **consultes quàntiques idealitzades**, assumint una clau escollida a l’atzar i prou text pla i xifrat coneguts per identificar-la. Per estimar el temps transcorregut, compta un circuit AES reversible i moltes iteracions seqüencials amb correcció d’errors. El NIST també assenyala que paral·lelitzar grans cerques redueix l’avantatge de Grover davant d’una cerca clàssica paral·lela. AES-256 ofereix més marge de cerca de claus quan el teu perfil el permet o el requereix. [Preguntes freqüents PQC del NIST sobre cerca quàntica pràctica](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs) · [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final)

**Exemple:** un arxiu xifrat amb AES-256 també depèn de com el servei protegeix la clau AES. Si l’arxiu inclou una clau embolcallada amb RSA, un futur trencament de RSA podria exposar-la i permetre el desxifrat AES habitual. Conserva el xifratge massiu i prioritza el **intercanvi o embolcallament de claus** vulnerable en cada ruta. [NIST SP 800-56B Rev. 2, transport de claus RSA](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final)

| Funció criptogràfica | Exemple actual | Migració postquàntica |
|---|---|---|
| **Establir claus de sessió** | ECDHE, DH clàssic o transport de claus RSA en sistemes antics | Fes servir un protocol revisat que admeti ML-KEM o l’establiment híbrid de claus |
| **Provar identitat o origen** | Signatures RSA-PSS, ECDSA o EdDSA | Planifica la signatura i la verificació compatibles amb ML-DSA o SLH-DSA |
| **Xifrar trànsit o fitxers** | AES amb un mode adequat, com AES-GCM per a TLS | Conserva el xifratge simètric adequat i protegeix com s’estableixen i s’emmagatzemen les claus |

*Primer, el model d’amenaça. Abans d’escollir un substitut, identifica l’operació de clau pública que protegeix les dades o la decisió de confiança.*

{{< figure src="public-key-and-symmetric-roles.webp" alt="Diagrama que mostra l’establiment de claus i la verificació d’identitat com a operacions separades abans que AES protegeixi les dades de l’aplicació" >}}

## Per què migrar abans que hi hagi un ordinador quàntic preparat?

### Recollir ara, desxifrar després

Un tercer que avui registra intercanvis xifrats obté **una còpia del text xifrat i de les dades públiques de l’encaixada**. Si les parts només fan servir l’establiment tradicional de claus de clau pública, un futur atac quàntic contra una encaixada enregistrada posaria en risc el trànsit subjacent. Fins i tot ECDHE efímer, que proporciona forward secrecy davant la futura filtració d’una clau de signatura de llarga durada, continua depenent de la seguretat de l’intercanvi efímer enregistrat a la xarxa. Una **encaixada híbrida postquàntica** compatible aborda aquesta exposició concreta en el tram on els dos parells la negocien. [Full de ruta de transició del NIST](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html)

**Exemple il·lustratiu:** una organització de recerca transfereix resultats d’exàmens i registres de suport el 2026. Aquests registres continuen sent sensibles durant **15 anys**, fins al 2041. Si contractació, substitució, actualitzacions i proves de desplegament triguen **quatre anys**, el desplegament s’acaba el 2030.

Compara **la vida de confidencialitat de les dades més el termini de migració** amb el temps incert que falta per a un atac pràctic. Les adquisicions llargues i les dades que han de conservar la confidencialitat durant molt de temps fan més valuós començar abans. [NIST IR 8547, calendari de migració](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

| Dades o actiu | Primera pregunta |
|---|---|
| **Registres de pacients o recerca** | Durant quant de temps una transferència enregistrada revelaria informació sensible? |
| **Còpies de seguretat i exportacions** | Quin mecanisme de clau pública protegeix les claus AES de les dades desades i qui conserva les còpies antigues? |
| **Confiança del microprogramari i l’arrencada** | Durant quant de temps els dispositius desplegats acceptaran l’arrel de signatura actual, i com en rebran una de nova? |
| **Contingut públic de curta durada** | Quina sessió transporta credencials o trànsit administratiu autenticat juntament amb el material públic? |

### Les signatures tenen un termini diferent

Una **clau de signatura** protegeix la integritat i l’origen. Quan un atacant pot recuperar o imitar l’operació privada de signatura a partir de la clau pública, un verificador vulnerable podria acceptar una imatge de microprogramari o un certificat fals. Els dispositius que continuaran desplegats durant una dècada necessiten una manera pràctica d’instal·lar nous algorismes de verificació i ancoratges de confiança. Les signatures actuals del microprogramari mereixen atenció encara que no hi hagi dades privades. [Full de ruta de transició del NIST](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [Centre de recursos de la NSA sobre PQC](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Exemple resolt:** una flota verifica el microprogramari amb una clau fixada al primer nivell del carregador d’arrencada. Instal·lar un nou signatari al servidor de compilació canvia la signatura següent, però la flota encara necessita un verificador i un ancoratge de confiança compatibles. Dissenya i prova **l’actualització del verificador abans de desactivar el signatari antic**. Desa paquets de recuperació signats i comprova el comportament de retrocés, també quan un dispositiu es perdi diversos cicles d’actualització.

{{< youtube id="TRp1TyHHvoI" title="La IA acaba de trencar el xifratge?" enable="true" >}}

## Els estàndards del NIST i què substitueix cadascun

**FIPS 203** especifica ML-KEM, un **mecanisme d’encapsulació de claus** basat en retícules de mòduls. Una part fa servir la clau pública d’encapsulació del parell per crear un text xifrat i un secret compartit. El parell recupera el mateix secret amb la seva clau privada de desencapsulació. Un protocol autenticat deriva després claus de trànsit del material compartit i utilitza xifratge simètric per a les dades de l’aplicació. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [NIST SP 800-227, recomanacions sobre KEM](https://csrc.nist.gov/pubs/sp/800/227/final)

| Conjunt de paràmetres ML-KEM | Clau d’encapsulació | Text xifrat |
|---|---:|---:|
| **ML-KEM-512** | 800 bytes | 768 bytes |
| **ML-KEM-768** | 1.184 bytes | 1.088 bytes |
| **ML-KEM-1024** | 1.568 bytes | 1.568 bytes |

*Tots tres conjunts produeixen un secret compartit de 32 bytes. A l’IR 8547, el NIST recomana ML-KEM-768 com a opció general predeterminada. Segueix el perfil indicat si un contracte o una política aplicable exigeix un altre conjunt.* [FIPS 203, taula 3](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

**FIPS 204** especifica ML-DSA per a signatures. Un signatari fa servir una clau privada i publica una signatura. Un verificador utilitza la clau pública per comprovar els bytes signats. **FIPS 205** especifica SLH-DSA, que ofereix diversitat basada en hash i signatures més grans. Tria segons la política, la mida de les signatures, el rendiment de signatura i verificació, el model de confiança i la disponibilitat de la implementació. [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

| Conjunt de paràmetres ML-DSA | Clau pública | Signatura |
|---|---:|---:|
| **ML-DSA-44** | 1.312 bytes | 2.420 bytes |
| **ML-DSA-65** | 1.952 bytes | 3.309 bytes |
| **ML-DSA-87** | 2.592 bytes | 4.627 bytes |

*Aquestes mides corresponen a claus i signatures en brut. Els certificats i les codificacions de protocol afegeixen més bytes.* [FIPS 204, taula 2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) · [RFC 9881, identificadors de certificat ML-DSA](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909, identificadors de certificat SLH-DSA](https://www.rfc-editor.org/rfc/rfc9909.html)

La **diversitat d’algorismes** importa perquè un resultat nou sobre retícules estructurades podria afectar més d’un membre de la mateixa família d’algorismes desplegada. El NIST va seleccionar **HQC**, un KEM basat en codis, per estandarditzar-lo com a alternativa futura a ML-KEM. L’anunci de la selecció és un pas cap a l’estàndard. Per a compres de producció, utilitza els estàndards publicats i les opcions validades que permeti la teva política. [Selecció d’HQC per part del NIST](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

## TLS híbrid, SSH, VPN i suport de certificats

### Què protegeix el TLS híbrid

**RFC 10024** defineix tres grups híbrids d’acord de claus per a TLS 1.3. El grup habitual `X25519MLKEM768` combina Diffie-Hellman efímer X25519 amb ML-KEM-768. TLS incorpora els dos secrets amb la construcció descrita a RFC 9954. La protecció prevista resisteix la fallada d’un component si l’altre continua sent segur i el protocol i la implementació compleixen els supòsits. També cal provar la política de retrocés híbrid. Una connexió que només selecciona X25519 no incorpora l’aportació de ML-KEM. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [RFC 9794, terminologia híbrida](https://www.rfc-editor.org/rfc/rfc9794.html)

**L’establiment de claus i l’autenticació es negocien per separat.** Un servei que utilitza un certificat basat en RSA també obté el benefici de l’establiment híbrid de claus contra la captura passiva de la sessió. Una signatura de negociació o una cadena de certificats clàssica continua important en valorar un atacant futur que interactua amb la connexió o es fa passar per un servidor. Desa el grup negociat, la signatura de negociació i la cadena de certificats en camps separats. [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="tls-hybrid-key-share-bytes.webp" alt="Gràfic que compara parts X25519 de 32 bytes amb parts X25519MLKEM768 d’1.216 bytes per al client i 1.120 bytes per al servidor" >}}

| Grup d’intercanvi de claus TLS | Part del client | Part del servidor |
|---|---:|---:|
| **X25519** | 32 bytes | 32 bytes |
| **X25519MLKEM768** | 1.216 bytes | 1.120 bytes |
| **SecP256r1MLKEM768** | 1.249 bytes | 1.153 bytes |
| **SecP384r1MLKEM1024** | 1.665 bytes | 1.665 bytes |

*La comparació utilitza les longituds brutes de les càrregues útils de les parts de clau.* L’híbrid X25519 afegeix **1.184 bytes al client** i **1.088 bytes al servidor** respecte d’una sola part X25519. Les extensions, parts addicionals ofertes, cadenes de certificats i capçaleres de transport afegeixen més cost. [Codificació de les parts de clau TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, mides de les parts híbrides](https://www.rfc-editor.org/rfc/rfc10024.html)

### On es bloqueja el desplegament

**La mida de connexió i la latència** requereixen mesures separades. Un ClientHello més gran de vegades ocupa diversos segments TCP. Amb QUIC, la mida de la salutació interactua amb la dels datagrames UDP i el límit d’amplificació del servidor abans de validar l’adreça. Els proxys o dispositius d’inspecció antics poden gestionar malament missatges més grans o grups desconeguts. Mesura **la taxa d’èxit, el grup negociat, la latència de negociació, els reintents i la CPU** en enllaços habituals i limitats. Una part més gran no indica, per si sola, el cost de les anades i tornades ni el rendiment sostingut. [Transport QUIC, RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) · [TLS per a QUIC, RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html)

Prova per separat les **sessions completes i reprèses**, i inclou 0-RTT si el servei accepta dades primerenques. Les dades primerenques utilitzen claus derivades del secret precompartit abans que el servidor aporti una part nova. Una negociació completa amb un grup híbrid mostra quin intercanvi ha protegit la sessió completa. Comprova separadament el mode de represa quan avaluïs la cobertura. [TLS 1.3, negociació completa, represa i 0-RTT](https://www.rfc-editor.org/rfc/rfc9846.html)

**OpenSSL 3.5** va afegir ML-KEM, ML-DSA i SLH-DSA i va canviar el comportament TLS predeterminat per prioritzar els grups híbrids. Les notes de versió d’OpenSSL expliquen que, per defecte, s’ofereixen `X25519MLKEM768` i `X25519`. Una aplicació pot incloure la seva pròpia biblioteca, fixar la llista de grups, carregar un proveïdor diferent o acabar les connexions en un proxy. Comprova el resultat del servei en execució en connexions representatives. [Notes de versió d’OpenSSL 3.5](https://www.openssl-library.org/news/openssl-3.5-notes/) · [Documentació d’OpenSSL sobre grups admesos](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/)

**El suport dels navegadors és només la meitat d’un desplegament TLS.** Chrome 131 va passar de l’híbrid Kyber de prova a la variant ML-KEM definitiva amb un altre identificador de grup TLS. El 3 de desembre de 2026, Mozilla va informar de protecció postquàntica en el **52 % de les negociacions TLS iniciades per Firefox** i va assenyalar la baixa adopció als servidors com una limitació. Mesura el percentatge de sessions del teu servei que negocien un establiment híbrid de claus. [Transició de Chrome a ML-KEM](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) · [Actualització de Mozilla sobre el desplegament postquàntic](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)

**OpenSSH 9.9** va afegir `mlkem768x25519-sha256`, i **10.0** va convertir l’esquema en l’opció predeterminada. Els dos parells encara necessiten una configuració compatible. OpenSSH **10.1** adverteix per defecte si l’intercanvi de claus escollit no té protecció postquàntica. [Suport postquàntic d’OpenSSH](https://www.openssh.org/pq.html) · [RFC 10042, especificació informativa de l’intercanvi híbrid de claus SSH](https://www.rfc-editor.org/rfc/rfc10042.html)

Comprova per separat **l’autenticació d’amfitrions i usuaris SSH**. OpenSSH 10.6 va habilitar l’algorisme de signatura híbrid `ssh-mldsa44-ed25519`, i 10.6p2 en va permetre l’ús com a algorisme de signatura de CA. Actualitzar només l’intercanvi de claus manté la configuració de confiança actual d’amfitrions i usuaris. [Notes de versió d’OpenSSH 10.6 i 10.6p2](https://www.openssh.org/releasenotes.html#10.6p2)

Els **desplegaments VPN** requereixen comprovacions específiques del protocol i dels parells. IKEv2 té un marc per a diversos intercanvis de claus i una altra extensió per combinar una clau precompartida postquàntica. Aquestes RFC descriuen les capacitats del protocol. Les opcions que ofereix la VPN depenen de la passarel·la, el client, l’aprovisionament, els algorismes seleccionats, la descàrrega de tasques al maquinari i el mòdul criptogràfic de la plataforma. [RFC 9370, diversos intercanvis de claus IKEv2](https://www.rfc-editor.org/rfc/rfc9370.html) · [RFC 8784, claus precompartides postquàntiques IKEv2](https://www.rfc-editor.org/rfc/rfc8784.html)

{{< youtube id="lpC1oMiHrYw" title="La NSA acaba de publicar una advertència urgent sobre el xifratge" enable="true" >}}

### Un extrem que sembla segur pot amagar un tram clàssic

**Exemple:** un portal de prestacions negocia TLS híbrid entre un navegador i un node de vora d’una CDN. La CDN acaba la connexió del navegador i n’obre una de nova cap a l’origen del portal. Una captura de la sessió entre el node de vora i l’origen, si només utilitza ECDHE clàssic, continua sent vulnerable a un desxifrat posterior si un atacant obté les capacitats quàntiques necessàries. Comprova els paràmetres del node de vora i de l’origen, i inclou el trànsit de la base de dades, les còpies de seguretat i altres rutes posteriors quan calgui. [Paràmetres TLS d’origen de Cloudflare](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) · [TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="post-quantum-edge-to-origin.webp" alt="Diagrama de sessions TLS separades entre navegador i vora, i entre vora i origen, amb establiment híbrid de claus només al primer tram" >}}

### El suport dels certificats necessita una migració pròpia

Els **identificadors d’algorisme X.509** permeten al programari codificar i reconèixer l’algorisme d’un certificat. RFC 9881 defineix identificadors per a ML-DSA, RFC 9909 cobreix SLH-DSA i RFC 9935 tracta les claus ML-KEM utilitzades per encapsular claus. Un identificador publicat és només una peça. Les polítiques d’emissió, els magatzems de confiança, les eines de CA, les parts que confien en els certificats, les comprovacions de revocació, la infraestructura de prova i els clients amb sistemes operatius antics determinen l’abast real del desplegament. Demostra l’alta, la renovació, la revocació i la recuperació en tota la flota real abans d’exigir un perfil de certificat nou. [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909](https://www.rfc-editor.org/rfc/rfc9909.html) · [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html)

## Per què la validació FIPS 140-3 triga més que el suport de programari

**FIPS 203 va quedar definitiu l’agost de 2024.** El suport de la biblioteca, un certificat de validació del mòdul que cobreixi la implementació i el suport del producte en una configuració aprovada són fites separades. Si la política exigeix les tres, l’última determina la data de desplegament. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 140-3](https://csrc.nist.gov/pubs/fips/140-3/final) · [NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program)

| Prova | Què t’indica |
|---|---|
| **FIPS 203, 204 o 205** | L’algorisme i els conjunts de paràmetres estandarditzats pel NIST |
| **Programa de validació d’algorismes criptogràfics (CAVP)** | La implementació d’algorisme provada compleix els requisits aplicables |
| **Certificat de mòdul CMVP** | Un mòdul criptogràfic definit ha complert els requisits FIPS 140 en unes condicions documentades |
| **Guia de configuració del proveïdor i proves en temps d’execució** | La versió del producte es connecta al mòdul i fa l’operació requerida amb la configuració aprovada |

Els **límits del mòdul** expliquen bona part de la diferència. Un laboratori examina un mòdul concret, inclosos els rols, serveis, gestió de paràmetres de seguretat sensibles, autotests i entorn operatiu. El Cryptographic Module Validation Program revisa la documentació del laboratori. Un certificat pot tenir una reserva, cobrir només certes versions o enumerar un servei que l’aplicació consumidora no invoca mai. La **Security Policy** del mòdul defineix les condicions del desplegament, i la documentació d’integració del proveïdor hauria d’explicar com les compleix el producte. [NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program) · [Manual de gestió del CMVP](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/cmvp-fips-140-3-management-manual)

**L’identificador del grup híbrid compta en mode aprovat.** RFC 10024 posa primer el secret compartit ML-KEM a `X25519MLKEM768`. Per a `SecP256r1MLKEM768` i `SecP384r1MLKEM1024`, el secret ECDHE va primer. La derivació híbrida aprovada descrita a la RFC exigeix una implementació certificada per al primer esquema. Comprova la política de seguretat del mòdul i qualsevol requisit addicional de la teva organització per a tots dos components. [RFC 10024, secció 5](https://www.rfc-editor.org/rfc/rfc10024.html#section-5)

### Què mostren les dates públiques

**OpenSSL 3.5** va publicar suport PQC l’abril de 2025. El certificat del NIST **OpenSSL FIPS Provider 3.5.9 núm. 5586** indica com a data de validació inicial el **13 de novembre de 2026** i enumera serveis aprovats de ML-KEM, ML-DSA i SLH-DSA. Entre la primera versió de la biblioteca i aquest certificat de mòdul van passar uns 19 mesos. Per atribuir aquest interval calen proves separades del desenvolupament del proveïdor, les proves de laboratori i el temps que la sol·licitud va estar en revisió CMVP. [Anunci d’OpenSSL 3.5](https://www.openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [Certificat CMVP núm. 5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) · [Política de seguretat del mòdul](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5586.pdf)

El **mòdul criptogràfic Sansec HSM, certificat núm. 5503**, indica una data de validació inicial del **25 d’agost de 2026** i enumera operacions aprovades per a aquestes tres famílies d’algorismes. El problema de compra és trobar un mòdul validat que cobreixi **l’operació, la integració i l’entorn exactes** que necessita el producte. Per exemple, una operació de signatura aprovada en un HSM encara necessita una autoritat de certificació compatible i prou suport de l’aplicació. [Certificat CMVP núm. 5503](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5503)

El NIST va utilitzar un **programa de validació provisional limitat en el temps** per a sol·licituds antigues qualificades, amb venciment del certificat al cap de dos anys i un procés de seguiment definit. El termini inicial de presentació era abans de l’1 de gener de 2024, i el de notificació abans de l’1 d’octubre de 2024. Un mòdul PQC nou el 2026 necessita una via actual segons les regles CMVP aplicables. Demana als proveïdors el certificat o l’estat real, l’abast previst i la plataforma objectiu. [Transicions programàtiques del CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program/programmatic-transitions) · [Mòduls en procés](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list)

{{< figure src="pqc-module-to-production-dependencies.webp" alt="Diagrama que connecta un estàndard d’algorisme, una implementació provada, el certificat d’un mòdul, la integració del producte i una connexió de producció negociada" >}}

### Què cal preguntar al proveïdor abans de comprar

1. **Identifica la compilació exacta.** Demana la compilació del producte, la versió del mòdul criptogràfic, el número de certificat i les plataformes cobertes per la política de seguretat.
2. **Verifica el servei concret.** Pregunta quines operacions aprovades cobreixen l’encapsulació i desencapsulació de ML-KEM, l’establiment de claus al grup híbrid escollit o la signatura i verificació.
3. **Demana proves en temps d’execució.** Pregunta com es comproven el mode aprovat i el grup negociat. Revisa els dos extrems i qualsevol terminador TLS intermedi.
4. **Revisa les reserves.** Confirma les restriccions rellevants sobre fonts d’entropia, claus externes, conjunts de paràmetres, entorns operatius aprovats i actualitzacions.
5. **Planifica els retards.** Si la combinació requerida encara està en procés, registra la dependència de compra o desplegament. Fes servir una configuració conforme en producció i prepara proves de compatibilitat quan ho permeti la política.

**Exemple:** un client regulat demana FIPS 140-3 per a una passarel·la. El proveïdor mostra un certificat d’una altra compilació del mòdul i una captura de pantalla de negociació híbrida en una compilació de prova. Demana el certificat i la política de seguretat de la **compilació de producció lliurada al client** i verifica el servei híbrid real en mode aprovat.

## Què signifiquen els terminis governamentals el desembre de 2026

El **NIST IR 8547 final** programa la retirada de determinats esquemes de signatura i d’establiment de claus vulnerables als ordinadors quàntics després de **2030**, i la seva prohibició segons els estàndards i les directrius del NIST després de **2035**. L’informe fixa objectius anteriors per als sistemes federals de prioritat més alta. Tracta aquestes dates com a terminis de planificació i transició d’estàndards. No prediuen quan serà pràctic un atac quàntic. [NIST IR 8547 final](https://csrc.nist.gov/pubs/ir/8547/final)

**L’Executive Order 14412 i el memoràndum OMB M-26-15** fixen una via de migració federal dels Estats Units més exigent. L’ordre executiva estableix el 31 de desembre de **2030** per a l’establiment postquàntic de claus i el 31 de desembre de **2031** per a les signatures digitals postquàntiques en actius federals d’alt valor i sistemes d’alt impacte. El memoràndum d’OMB posa en pràctica la migració dels sistemes coberts i n’exclou els sistemes de seguretat nacional. Comprova quina autoritat s’aplica abans de fer servir qualsevol data en un pla de compra o correcció. [Executive Order 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) · [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

La secció 6 de l’ordre també demana al NIST que **revisi els processos CMVP per accelerar la validació** en els 180 dies posteriors al 22 de juny de 2026. Una instrucció per accelerar la validació no elimina la dependència del projecte fins que estiguin disponibles el certificat del mòdul i la configuració del producte necessaris. [Executive Order 14412, secció 6](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

Els **National Security Systems** segueixen les directrius aplicables de la NSA i el CNSS, inclosa CNSA 2.0 per als usos coberts. El **2 de desembre de 2026**, la NSA va demanar als propietaris, operadors i proveïdors dels NSS que acceleressin la migració immediatament. Les directrius destaquen els inventaris criptogràfics, les dependències de TLS i de confiança, la compra, els productes validats i el suport de futurs canvis d’algorisme. La resta d’organitzacions han de determinar les dates segons contractes, normatives i durada de les dades. [Avís de la NSA de desembre de 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [Centre de recursos PQC de la NSA](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

{{< youtube id="8cGDQRjm8xE" title="Els gegants tecnològics i la NSA emeten una alerta urgent sobre el xifratge" enable="true" >}}

## Què impliquen les recerques recents per a la seguretat general

### Què ha canviat la IA en l’amenaça de RSA

**La IA ja ajuda els investigadors a buscar circuits millors.** Un preprint de Li i col·laboradors, del novembre de 2026, fa servir un LLM per buscar dissenys millorats de l’aritmètica quàntica de l’algorisme de Shor. L’equip presenta un circuit RSA-2048 projectat amb menys de mil milions d’operacions Toffoli, un tipus de porta quàntica que utilitza per calcular el cost del circuit. El treball verifica components del disseny i estima el treball lògic. No informa d’haver executat el circuit complet ni recuperat una clau RSA-2048 real. [Li i col·laboradors, compilació quàntica per a RSA-2048](https://arxiv.org/abs/2611.31158)

**La recerca assistida per IA podria reduir els recursos quàntics necessaris o ajudar a trobar una drecera clàssica.** El segon resultat canviaria l’amenaça fins i tot sense un ordinador quàntic. En l’avaluació del 3 de desembre, el BSI alemany no va trobar cap amenaça immediata i generalitzada per a la criptografia d’ús normal segons la informació disponible. L’agència va advertir que els avenços en matemàtiques assistides per IA podrien escurçar els calendaris actuals de migració. Davant una afirmació de trencament de RSA, busca un mòdul representatiu de 2.048 bits, factors verificats independentment o una demostració equivalent vàlida, i un cost declarat. Les claus generades amb poca qualitat i els casos de prova reduïts responen preguntes més limitades. [Avaluació de riscos del BSI](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

El mateix límit d’evidència s’aplica a altres primitives. Anthropic va informar el juliol de 2026 d’un atac millorat a **set de les deu rondes d’AES-128**. AES-128 complet les fa servir totes deu. Per separat, el NCSC britànic no va trobar cap amenaça pràctica per a **ML-KEM o ML-DSA** estandarditzats derivada de la recerca teòrica recent sobre problemes de retícules i va mantenir els consells de migració. Abans de canviar una decisió de producció, llegeix l’algorisme afectat, els paràmetres i el model de càlcul. [Recerca d’Anthropic sobre AES amb menys rondes](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) · [Avaluació del NCSC britànic sobre recerca postquàntica](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)

### Què passaria si P = NP?

**P vs. NP és una pregunta oberta sobre computació clàssica.** En termes generals, P conté problemes de decisió amb solucions en temps polinòmic. NP conté problemes de decisió les solucions proposades dels quals es poden verificar en temps polinòmic. El problema de decisió de la factorització pregunta si un nombre té un factor no trivial fins a un límit determinat. És fàcil comprovar un factor proposat mitjançant una divisió. Un mètode eficient per respondre sí o no també permetria acotar els límits fins a trobar un factor. [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [Enunciat formal del problema de Stephen Cook](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)

**Un resultat constructiu i pràctic que demostrés P = NP tindria conseqüències més enllà de RSA.** Una cerca general eficient també posaria en risc altres hipòtesis de clau pública i les claus simètriques, ja que és fàcil comprovar una clau candidata amb text pla i xifrat coneguts. El temps polinòmic, per si sol, no indica una durada pràctica per a les mides de paràmetres habituals. Una prova de P ≠ NP establiria una separació en el pitjor cas i encara permetria una factorització eficient o atacs a problemes criptogràfics concrets. L’algorisme de Shor ja mostra per què l’amenaça quàntica a RSA no requereix resoldre aquesta qüestió clàssica. [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [Goldreich sobre complexitat en criptografia](https://www.wisdom.weizmann.ac.il/~oded/PDF/cc-cry.pdf) · [Article original de Shor](https://arxiv.org/abs/quant-ph/9508027)

**La seguretat depèn d’un inventari que travessi els límits organitzatius.** Una transacció comercial pot passar per navegadors, passarel·les gestionades, SaaS de tercers i emmagatzematge. Els navegadors, serveis gestionats i aparells de xarxa es publiquen segons calendaris diferents. Registra el responsable i les proves a cada límit, i inclou fites de renovació i substitució als contractes amb proveïdors.

**L’agilitat d’algorismes necessita una definició operativa.** Una llista d’algorismes configurable ajuda quan apareix un primitiu nou. La flota també necessita capacitat, biblioteques, ancoratges de confiança, supervisió i recuperació per canviar amb seguretat. Defineix l’agilitat com la **capacitat demostrada de provar, desplegar, mesurar i revertir un nou perfil aprovat**. Mantén els algorismes antics només on ho permeti la política i documenta la data de retirada de les excepcions. Un indicador de funcionalitat sense proves de desplegament és un senyal feble de preparació. [Full de ruta de transició del NIST](https://csrc.nist.gov/pubs/ir/8547/final) · [Centre de recursos PQC de la NSA](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**La concentració crea urgència sense exigir una substitució precipitada.** L’establiment híbrid de claus redueix l’exposició a una debilitat inesperada. Els enfocaments matemàtics independents, com les signatures basades en hash, ofereixen més opcions als defensors quan ho permeten la política i les limitacions del producte. Canviar diverses dependències de confiança alhora augmenta el risc d’interrupció. Migra per camins de xarxa i cadenes de verificació validats, i assigna un responsable a cada excepció. [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

{{< youtube id="1rQEGKjcVEM" title="El xifratge bancari no està trencat! - Computerphile" enable="true" >}}

## Un pla de desplegament amb comprovacions mesurables

### 1. Inventaria les decisions criptogràfiques

Registra **cada punt final, client, protocol, biblioteca criptogràfica, cadena de certificats, signatari, magatzem de claus, límit del mòdul i durada de les dades admesos**. Inclou tasques fora del trànsit interactiu, com ara exportacions per lots, comptes de servei, còpies de seguretat fora de línia, incorporació de dispositius i recuperació davant desastres. Identifica qui decideix el perfil criptogràfic de cada ruta. Recull una línia de base abans de canviar els valors predeterminats. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [OMB M-26-15, guia d’inventari i migració](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### 2. Prova la confidencialitat híbrida en una ruta controlada

Tria un servei amb **trànsit sensible de llarga durada i punts finals que controls**. Observa si un client i un servidor representatius negocien el grup esperat i, després, revisa cada tram TLS. Afegeix un client antic, un enllaç limitat i un intermediari a la mateixa prova. Registra el grup, el percentatge d’èxit, el temps p95 de negociació, les fallades i el comportament de recuperació. Indica què has mesurat i amb quines versions del programari. Si cal, prova per separat la configuració aprovada. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

### 3. Prova la confiança i les signatures per separat

Llista els **signataris i verificadors** de certificats, programari, microprogramari, arrencada, repositoris de paquets i registres signats internament. Prova les signatures noves en un entorn de proves amb tots els verificadors previstos, inclosos el maquinari antic i les eines de recuperació fora de línia. Estableix un pla de transició per a les claus, els ancoratges de confiança i els objectes signats històrics. Per a les signatures hash amb estat, segueix els requisits de gestió de l’estat aplicables o utilitza una alternativa aprovada adequada al flux de treball. [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

### 4. Defineix un pla de sortida del programari sense suport

Per a cada dependència sense suport, segueix **el responsable, la fita del proveïdor, l’impacte en la política, les dades afectades i la data de substitució**. Assigna a cada excepció una data de caducitat i un motiu mesurable per tancar-la. Un límit criptogràfic codificat a foc en un producte que continuarà en servei durant anys és una prioritat de compra.

| Comprovació de migració | Prova que convé recollir |
|---|---|
| **Interoperabilitat** | Resultats de prova que mostrin el grup o la signatura seleccionats per a cada parell de peers requerit |
| **Rendiment** | Èxit de connexió, latència p95, reintents, CPU i comportament de transport abans i després del canvi |
| **Compliment** | Certificat actiu exacte, política de seguretat, servei, entorn operatiu i resultat del mode aprovat |
| **Continuïtat de confiança** | Comportament verificat d’alta, renovació, revocació, recuperació del microprogramari i retrocés |
| **Excepcions antigues** | Responsable identificat, perfil alternatiu permès, abast i data de retirada |

**Pas següent:** tria la ruta de xarxa que transporta les dades sensibles durant més temps. Troba el grup actiu d’establiment de claus a cada tram. Si la ruta continua sent clàssica, esbrina si el primer bloqueig és un peer, un paràmetre del producte, un protocol o un requisit de validació. Programa en paral·lel la migració de signatures i ancoratges de confiança. Tots dos plans necessiten proves del sistema en funcionament abans de tancar-los.

Per conèixer el maquinari i el model de càlcul, llegeix la [visió general de computació quàntica i ciberseguretat](/articles/the-future-of-quantum-computing-in-cybersecurity/).

## Referències

### Estàndards NIST, validació i política de migració

- [FIPS 203, encapsulació de claus ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204, signatures digitals ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)
- [FIPS 205, signatures digitals SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final)
- [FIPS 140-3, requisits de seguretat per a mòduls criptogràfics](https://csrc.nist.gov/pubs/fips/140-3/final)
- [NIST SP 800-227, recomanacions per a mecanismes d’encapsulació de claus](https://csrc.nist.gov/pubs/sp/800/227/final)
- [NIST IR 8547 final, transició als estàndards de criptografia postquàntica](https://csrc.nist.gov/pubs/ir/8547/final)
- [Cerca de mòduls validats del NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search)
- [Executive Order 14412, protegir el país contra atacs criptogràfics avançats](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [OMB M-26-15, execució de la migració a la criptografia postquàntica](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### Estàndards d’Internet

- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 9954, intercanvi híbrid de claus a TLS 1.3](https://www.rfc-editor.org/rfc/rfc9954.html)
- [RFC 10024, grups TLS híbrids postquàntics i tradicionals](https://www.rfc-editor.org/rfc/rfc10024.html)
- [RFC 10042, intercanvi híbrid ML-KEM i tradicional de claus SSH](https://www.rfc-editor.org/rfc/rfc10042.html)
- [RFC 9881, ML-DSA a X.509](https://www.rfc-editor.org/rfc/rfc9881.html)
- [RFC 9909, SLH-DSA a X.509](https://www.rfc-editor.org/rfc/rfc9909.html)
- [RFC 9935, ML-KEM a X.509](https://www.rfc-editor.org/rfc/rfc9935.html)

### Maquinari quàntic i criptoanàlisi

- [Algorismes quàntics en temps polinòmic de Shor per a factorització i logaritmes discrets](https://arxiv.org/abs/quant-ph/9508027)
- [Estimació de Gidney per factoritzar RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)
- [Pappalardo i col·laboradors, estimacions de recursos RSA-2048 amb cat qubits](https://arxiv.org/abs/2610.37839v2)
- [Brown i col·laboradors, descodificació d’errors en temps real en un processador quàntic](https://arxiv.org/abs/2612.02257)
- [Li i col·laboradors, compilació assistida per IA per factoritzar RSA-2048](https://arxiv.org/abs/2611.31158)
- [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/)

### Més vídeos

- [La IA acaba de trencar el xifratge?](https://www.youtube.com/watch?v=TRp1TyHHvoI)
- [Els gegants tecnològics i la NSA publiquen una alerta URGENT sobre el xifratge: «NO HO IGNORIS»](https://www.youtube.com/watch?v=8cGDQRjm8xE)
- [La NSA acaba de publicar una advertència urgent sobre el xifratge…](https://www.youtube.com/watch?v=lpC1oMiHrYw)
- [El xifratge bancari no està trencat! - Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)
