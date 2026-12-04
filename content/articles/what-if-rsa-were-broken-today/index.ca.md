---
title: "I si RSA es trenqués avui?"
date: 2026-12-03
lastmod: 2026-12-03
draft: false
toc: true
description: "Descobreix què podria exposar un trencament pràctic de RSA, quines sessions TLS conservarien la confidencialitat i com recuperar certificats, tokens i sistemes de signatura."
genre: ["Criptografia", "Resposta a incidents"]
tags: ["RSA", "compromís de claus criptogràfiques", "TLS", "confidencialitat cap endavant", "PKI", "signatura de codi", "agilitat criptogràfica"]
cover: "/img/cover/what-if-rsa-were-broken-today.webp"
coverAlt: "Un component ceràmic esquerdat sobre una placa de circuits fosca, amb pistes blaves i ambre."
coverCaption: ""
---

Si algú demostrés un mètode fiable i assequible per recuperar claus privades RSA a partir de claus públiques habituals, caldria prestar atenció immediata a dues coses. **Les dades enregistrades i protegides amb transport de claus RSA podrien esdevenir llegibles. Els sistemes que confien en signatures RSA podrien acceptar identitats, tokens o actualitzacions falsificats.** Les sessions TLS anteriors amb Diffie-Hellman efímer conservarien la confidencialitat davant la recuperació de claus RSA per si sola, sempre que l'intercanvi continués sent segur i els secrets de sessió haguessin estat privats. [RFC 10015, transport de claus TLS antic](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

Aquest és un incident hipotètic. En l'avaluació del 3 de desembre de 2026, l'organisme alemany BSI no va detectar, a partir de la informació disponible, cap amenaça immediata i generalitzada per a la criptografia desplegada normalment. La resposta següent pressuposa un mètode verificat independentment per recuperar claus privades RSA a un cost rellevant per als sistemes afectats. Per entendre com un ordinador quàntic podria arribar a aquest punt, consulta la [guia de migració postquàntica](/articles/post-quantum-cryptography-rsa-migration/). [Avaluació de BSI del desembre de 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

## Què es consideraria un trencament de RSA?

La primera decisió és determinar **quines claus i operacions compromet el resultat**. Una clau pública RSA conté el mòdul. Factoritzar un mòdul ben generat a un cost pràctic permetria reconstruir les capacitats de la clau privada, fet que afecta tant el xifratge RSA com les signatures RSA per a les mides de clau afectades. Un error d'una biblioteca en gestionar un mode de xifratge concret tindria un abast més limitat. La filtració d'una clau privada assenyala els sistemes que comparteixen aquesta clau i la confiança que aquesta delega. [RFC 8017, xifratge i signatures RSA](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST SP 800-57 part 1, compromís de claus](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

| Resultat comunicat | Què cal determinar abans d'actuar | Primera resposta |
|---|---|---|
| Exposició d'una clau privada | On es reutilitzen la mateixa clau i la confiança associada | Substituir la clau i retirar la confiança afectada |
| Error d'una biblioteca o del farciment | Quines versions, operacions i configuracions estan exposades | Aplicar el pedaç, desactivar el mode afectat i avaluar l'exposició de claus |
| Recuperació pràctica de claus privades RSA | Quines mides de clau i distribucions habituals estan afectades, i quin cost té cada clau | Planificar l'eliminació de dependències RSA afectades dels productes |

Una hora per clau continuaria sent rellevant per a una autoritat de certificació, un emissor de tokens o un signant d'actualitzacions. Una sola clau de confiança podria cobrir milers de sistemes. El mateix cost té un efecte diferent en claus generades de manera independent i repartides entre serveis no relacionats. Demana **els recursos necessaris per clau, la taxa d'error i proves de reproducció independent** abans de tractar una demostració com una mesura de l'exposició a gran escala. Canviar el farciment o el hash no resoldria el compromís d'una clau privada RSA recuperada. [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) · [Guia de gestió de claus de NIST](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Quin trànsit passat es podria llegir?

### Transport de claus RSA en TLS antic

En TLS antic amb un intercanvi de claus `TLS_RSA_*`, el client xifra el secret premestre amb la clau pública RSA del servidor. Si algú hagués enregistrat tota la negociació i el trànsit xifrat, recuperar posteriorment la clau privada RSA exposaria el material usat per derivar les claus de trànsit. El xifratge de dades podria haver estat AES-256. La feblesa rau en com la sessió ha obtingut la clau AES. **Renovar avui el certificat del servidor no protegiria les captures anteriors.** La RFC 10015 desaconsella el transport de claus RSA a TLS 1.2 i DTLS 1.2. [RFC 10015, transport de claus RSA](https://www.rfc-editor.org/rfc/rfc10015.html)

### Diffie-Hellman efímer amb autenticació RSA

En una connexió TLS 1.2 `ECDHE_RSA`, el Diffie-Hellman efímer amb corba el·líptica estableix el secret compartit i RSA autentica l'intercanvi. TLS 1.3 també admet signatures RSA per a l'autenticació, mentre que les seves negociacions completes amb clau pública fan servir un establiment de claus separat. Recuperar només la clau de signatura RSA no revelaria el secret efímer a partir de la gravació. **Les connexions futures s'exposarien a la suplantació si els clients continuessin confiant en l'autenticació compromesa.** L'atacant també necessitaria un mitjà per presentar un punt final suplantat a aquests clients. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, autenticació i confidencialitat cap endavant](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="rsa-tls-retrospective-exposure.webp" alt="Dos camins TLS. El transport de claus RSA exposa el trànsit enregistrat després de recuperar la clau del servidor. Diffie-Hellman efímer protegeix el trànsit anterior de la recuperació només de RSA, mentre que les sessions futures autenticades amb RSA s'exposen a la suplantació." caption="Compara l'establiment de claus i l'autenticació de cada connexió enregistrada." >}}

Aquesta distinció s'aplica a un **trencament només de RSA**. Un sistema quàntic capaç d'executar l'algorisme de Shor a escala suficient també amenaçaria els logaritmes discrets del Diffie-Hellman tradicional i les corbes el·líptiques. Avalua les sessions represes i les dades inicials per separat de les negociacions completes, perquè tenen propietats diferents d'establiment de claus. Una sessió que faci servir l'establiment de claus híbrid ML-KEM té una dependència diferent pel que fa a la confidencialitat, però cal avaluar separadament la cadena de certificats i les signatures de la negociació. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 9846, represa i dades inicials](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, grups TLS híbrids](https://www.rfc-editor.org/rfc/rfc10024.html)

### Correu electrònic, còpies de seguretat i exportacions xifrades

Les dades emmagatzemades presenten una distinció semblant. Un arxiu xifrat sovint conté el text xifrat AES i una còpia de la clau de dades embolcallada per a cada destinatari. **La recuperació d'una clau RSA de destinatari posaria en risc totes les còpies antigues accessibles embolcallades amb aquella clau.** Consulta el sobre criptogràfic o els registres de gestió de claus per saber quin algorisme d'embolcall s'ha fet servir. S/MIME i CMS admeten diversos mecanismes, de manera que el format del fitxer, per si sol, no demostra l'exposició. [RFC 8551, S/MIME](https://www.rfc-editor.org/rfc/rfc8551.html) · [RFC 9690, RSA-KEM a CMS](https://www.rfc-editor.org/rfc/rfc9690.html)

Si un tercer ja té la clau antiga embolcallada i el text xifrat, tornar a embolcallar la teva còpia no impedirà que desxifri la seva. Per a les dades que controles, fes servir claus de dades noves amb un mecanisme d'embolcall admès i torna a xifrar-les si les claus actuals podrien haver quedat exposades. Aplica els requisits de retenció als arxius, les còpies de seguretat immutables i les proves d'incident conservades. [NIST SP 800-57 part 1, recuperació i compromís de claus](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Quines identitats deixarien de ser fiables?

### Llocs web i autoritats de certificació

Comença per la **cadena de certificats completa**. Una clau RSA final autentica un lloc concret o un conjunt de noms. El compromís d'una clau d'una CA té un efecte més ampli perquè els clients confien en els certificats emesos sota la seva autoritat, amb les restriccions de nom i política corresponents. Un certificat final amb una clau pública de corba el·líptica podria continuar depenent d'una CA intermèdia RSA o d'una arrel de confiança RSA. Comprova cada clau emissora i la signatura de negociació que accepta el client. [RFC 5280, validació de la cadena de certificats](https://www.rfc-editor.org/rfc/rfc5280.html) · [RFC 9846, autenticació de certificats](https://www.rfc-editor.org/rfc/rfc9846.html)

El compromís d'una clau final sol requerir generar-ne una de nova, revocar el certificat i tornar-lo a emetre. **Un trencament de l'algorisme també exigiria canvis coordinats en allò que accepten els clients i els magatzems de confiança.** Emetre un certificat nou amb RSA afectat tornaria a crear la dependència. Si la CA compromesa continués sent fiable, substituir només el certificat d'un lloc web legítim deixaria els clients exposats a acceptar un altre certificat vàlid emès per la mateixa CA. Coordina les mesures de la CA i dels magatzems de confiança, prova la cadena substituta amb el parc real de clients i té en compte els sistemes amb claus fixades. [Requisits bàsics TLS del CA/Browser Forum](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) · [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html)

{{< figure src="rsa-certificate-trust-path.webp" alt="Un client confia en una arrel RSA i una intermediària RSA. La intermediària signa un certificat final ECDSA, de manera que la connexió continua depenent de RSA a nivell de l'emissor." caption="L'algorisme de clau pública del certificat final és una dependència. Comprova també les claus emissores i l'arrel de confiança." >}}

### Tokens d'API i accés administratiu

Una API que accepta `RS256` confia en signatures RSA sobre les declaracions dels tokens. Si es pogués recuperar la clau privada de l'emissor, un token falsificat podria superar la verificació de signatura als serveis que encara confiessin en la clau pública corresponent. **Una vida útil curta limita la validesa d'un token robat.** Una clau recuperada encara pot signar tokens nous mentre els serveis l'acceptin. Identifica tots els serveis que accepten l'emissor, deixa d'acceptar la clau i l'algorisme afectats segons correspongui, i comprova les claus de signatura emmagatzemades a les passarel·les d'API i a les aplicacions. [RFC 7518, algorismes JOSE](https://www.rfc-editor.org/rfc/rfc7518.html) · [RFC 8725, bones pràctiques JWT](https://www.rfc-editor.org/rfc/rfc8725.html)

SSH també separa l'autenticació d'amfitrions i usuaris de l'intercanvi de claus de transport. `rsa-sha2-256` i `rsa-sha2-512` fan servir claus RSA amb funcions hash més fortes que l'antic esquema de signatura `ssh-rsa`. La recuperació d'una clau RSA també afectaria aquestes signatures. Comprova les claus d'amfitrió de servidors fiables, les claus d'usuari i les autoritats de certificació SSH abans de declarar que un entorn està net. Estableix una via verificada perquè els clients coneguin les noves claus d'amfitrió. [RFC 8332, signatures RSA a SSH](https://www.rfc-editor.org/rfc/rfc8332.html) · [RFC 9142, intercanvi de claus SSH](https://www.rfc-editor.org/rfc/rfc9142.html)

### Programari, microprogramari i signatures de llarga durada

Les actualitzacions de programari depenen de les claus que reconeixen els clients. Si un dispositiu confia en una clau arrel de signatura RSA afectada, instal·lar un signant nou al servidor de compilació canvia la pròxima versió, però deixa intacta la política de verificació del dispositiu. Planifica **com rebran una nova arrel de confiança els verificadors instal·lats i com rebutjaran les signatures antigues** abans de confiar en el substitut. Si totes les claus autoritzades per a una transició de confiança estan compromeses, la recuperació podria requerir un canal independent de distribució o aprovisionament. [Especificació de The Update Framework, claus arrel i recuperació](https://theupdateframework.github.io/specification/latest/)

Per a una versió antiga, conserva els artefactes coneguts com a bons, els hashes, les metadades signades i els registres independents. Una marca de temps només ajuda si la seva pròpia cadena de confiança i les proves de l'hora continuen sent fiables. Comprova d'on prové la marca de temps i quina política de validació regeix les signatures històriques. [RFC 3161, protocol de marca de temps](https://www.rfc-editor.org/rfc/rfc3161.html) · [Guia de gestió de claus de NIST](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## Què haurien de fer primer els responsables de resposta?

### 1. Confirma l'abast i conserva les proves

Tracta el primer avís com una pista d'incident. Identifica l'operació afectada, l'interval de mides de clau, els recursos necessaris, la demostració i l'avaluació independent. Separa allò que l'organització ha confirmat de les preguntes pendents. Conserva **les metadades de negociació, les cadenes de certificats, els identificadors de claus de signatura, les versions dels magatzems de confiança, els artefactes coneguts com a bons i els registres pertinents**. Protegeix les proves restringides segons la política de gestió d'incidents. Necessites proves històriques per valorar l'exposició de la confidencialitat i configuracions actuals per valorar el risc de suplantació. [NIST SP 800-61 Rev. 3, resposta a incidents](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

### 2. Ordena la feina segons l'exposició de confiança i confidencialitat

| Dependència | Proves que cal recopilar | Primera acció de contenció |
|---|---|---|
| CA RSA o autoritat de signatura | Cadena de confiança, verificadors i claus delegades | Coordinar la revocació o la desconfiança i establir un substitut verificat |
| Signant de tokens RSA | Identificadors de claus de l'emissor i dels verificadors, algorismes acceptats, distribució de claus | Deixar d'acceptar el signant afectat i restaurar una cadena de signatura verificada |
| Transport antic de claus TLS RSA | Sessions negociades per cada tram de xarxa i identificadors històrics de claus afectades | Retirar el transport de claus RSA i avaluar l'exposició del trànsit conservat |
| Clau de dades embolcallada amb RSA | Còpies de text xifrat, claus de destinatari i retenció | Protegir les còpies accessibles i renovar el material de xifratge exposat |
| Signatura de microprogramari o paquet | Arrels de confiança dels dispositius, política d'actualitzacions i mecanisme de recuperació | Verificar una transició segura de confiança abans de reprendre la via d'actualització afectada |

Les prioritats depenen de **quina confiança arriba a més sistemes i quina pèrdua de confidencialitat és més difícil de revertir**. Un proveïdor d'identitat amb un intercanvi TLS híbrid també necessita avaluar les seves claus de signatura de tokens. Prioritza una passarel·la antiga si les dades que transportava continuaran sent sensibles durant anys. Registra el responsable i les proves necessàries per tancar cada acció. [NIST SP 800-57 part 1](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [Guia de NIST sobre agilitat criptogràfica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

### 3. Substitueix la confiança i prova el resultat en camins reals

Tria substituts segons el problema confirmat. Si un resultat clàssic afecta RSA i l'anàlisi independent avala els algorismes de corba el·líptica, una opció ja disponible amb corbes el·líptiques podria contenir el problema a curt termini en una aplicació amb iguals compatibles. Si l'amenaça també afecta els logaritmes discrets, planifica l'establiment de claus i l'autenticació postquàntics per a cada protocol. **ML-KEM i ML-DSA tenen funcions diferents.** Abans d'aplicar un substitut, confirma els grups compatibles, la cadena de certificats, el mòdul criptogràfic aprovat i el servei quan correspongui, així com la via de recuperació. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

Prova tant l'èxit com el fracàs. Verifica que el substitut funciona amb els clients previstos, que les claus antigues fallen, que la rotació arriba als verificadors amb memòria cau i que els clients no compatibles reben un error controlat. Prova separadament el tram navegador-capa perimetral i el tram capa perimetral-origen. Després de l'actualització, registra la política configurada al costat de l'algorisme que cada client o servei provat ha negociat o acceptat. [Guia de NIST sobre agilitat criptogràfica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Escenari pràctic d'incident

Una empresa descobreix tres dependències RSA al seu servei de prestacions. El lloc web per a clients té un certificat RSA per a TLS 1.3 i les sessions completes examinades han fet servir ECDHE efímer. Una passarel·la antiga acceptava transport RSA estàtic per a un canal de dades d'un soci. Les passarel·les d'API de la mateixa empresa accepten tokens d'un emissor RSA. Suposa que s'ha confirmat la recuperació pràctica només de claus RSA i que no s'han filtrat secrets de sessió.

1. **Els responsables d'identitat** substitueixen el signant de tokens i retiren la clau antiga de tots els verificadors. En un entorn controlat, proven el rebuig d'un token de prova intern signat amb la clau retirada.
2. **Els responsables web** substitueixen la confiança del certificat afectat i verifiquen les cadenes resultants i els algorismes de negociació als clients compatibles. Les sessions ECDHE enregistrades queden fora de l'avaluació de desxifrat històric per recuperació només de RSA.
3. **Els responsables de dades** identifiquen els períodes i les claus de l'antic canal del soci. Desactiven l'intercanvi antic i avaluen quines transferències enregistrades anteriorment podrien exposar dades sensibles.

Les tres dependències fan servir RSA, però les proves necessàries per tancar-les són diferents. Un equip verifica **el rebuig de la clau emissora**, un altre verifica el **camí d'autenticació actiu** i el tercer registra **l'exposició històrica**. Mantén aquestes conclusions separades al registre de l'incident. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html)

## Què significa això per a tu?

Si utilitzes un servei afectat, segueix l'avís verificat i aplica les actualitzacions del navegador, del sistema operatiu i de les aplicacions des de canals de distribució fiables. Si el servei confirma que s'han exposat credencials, canvia les credencials afectades mitjançant el seu procés de recuperació verificat. Si hi ha missatges contradictoris sobre una actualització urgent de seguretat, contacta amb el proveïdor o el servei per una via coneguda abans d'actuar.

Si gestiones un servei, tria una transacció crítica i anota **totes les claus que estableixen la confidencialitat, autentiquen la connexió, signen la identitat o verifiquen una actualització de programari**. Registra qui controla cada verificador i com rep un substitut. Prova el canvi mentre encara disposes d'una via d'actualització fiable. La preparació més útil és demostrar que el sistema acceptarà la confiança nova i rebutjarà l'antiga. [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [Guia de NIST sobre agilitat criptogràfica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Referències

- [RFC 8017, especificacions de criptografia RSA](https://www.rfc-editor.org/rfc/rfc8017.html)
- [RFC 10015, retirada dels intercanvis antics de claus TLS 1.2 i DTLS 1.2](https://www.rfc-editor.org/rfc/rfc10015.html)
- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 5280, perfil d'Internet per a certificats X.509 i CRL](https://www.rfc-editor.org/rfc/rfc5280.html)
- [NIST SP 800-57 part 1 Rev. 5, gestió de claus](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [NIST SP 800-61 Rev. 3, recomanacions de resposta a incidents](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST IR 8547, guia per a la transició postquàntica](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CSWP 39-upd1, consideracions per assolir agilitat criptogràfica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)
- [Did AI Just Crack Encryption? | Low Level](https://www.youtube.com/watch?v=TRp1TyHHvoI)
