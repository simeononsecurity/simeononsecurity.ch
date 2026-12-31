---
title: "CompTIA Network+ N10-009: seguretat sense fils i accés de dispositius IoT"
date: 2023-07-24
lastmod: 2026-12-31
toc: true
draft: false
description: "Estudia WPA2, WPA3, PSK i 802.1X per a Network+ N10-009. Provoca una avaria controlada al laboratori i documenta la recuperació."
genre: ["CompTIA Network+", "N10-009", "Xarxes informàtiques", "Curs de certificació"]
tags: ["CompTIA Network+", "N10-009", "seguretat sense fil", "laboratori de xarxes", "resolució d’avaries de xarxa", "preparació de l’examen"]
cover: "/img/cover/A_cartoon_illustration_of_a_lock_securing_a_wi.webp"
coverAlt: "Dibuix d’un cadenat protegint una connexió de xarxa sense fil."
coverCaption: "Protegeix les xarxes sense fil i limita l’accés dels dispositius IoT"
---

[Torna al curs Network+](/network-plus-start)

Les xarxes sense fil connecten ordinadors, telèfons i dispositius de la Internet de les Coses (IoT). La **seguretat sense fil** depèn de com es comproven les identitats, es limita la cobertura i se separen els accessos. En aquesta lliçó estudiaràs mesures de protecció del Wi-Fi i de control de l’accés dels dispositius IoT.

## Aplicar el filtratge MAC i situar les antenes

**El filtratge MAC** permet o rebutja connexions segons una llista d’adreces. La llista ajuda a fer l’inventari i a aplicar regles d’accés bàsiques. Una adreça MAC observable es pot suplantar. Per a una xarxa personal, fes servir WPA3 o WPA2 amb una contrasenya robusta. Per a usuaris gestionats, aplica autenticació empresarial. Situa les antenes segons la cobertura desitjada i verifica l’autenticació per separat. Consulta la [Recomanacions de seguretat de la Wi-Fi Alliance](https://www.wi-fi.org/beacon/the-beacon/whats-new-in-wi-fi-security).

Situa les antenes segons els obstacles i l’àrea que vols cobrir. Mesura el senyal al límit de l’àrea i comprova l’autenticació per separat.

## Ajustar la potència d’emissió

Una potència massa alta estén el senyal més enllà de la zona prevista i deixa la xarxa a l’abast des de llocs no desitjats. Una potència massa baixa redueix la cobertura i pot empitjorar la qualitat de les connexions.

Fes un **estudi de cobertura in situ** abans d’ajustar la potència. Defineix les zones que han de tenir senyal, mesura la cobertura i tria la potència adequada segons l’abast i la capacitat necessaris.

## Aïllar els clients Wi-Fi i la xarxa de convidats

L’aïllament de clients limita la comunicació directa entre dispositius connectats al mateix punt d’accés o segment. Redueix algunes vies d’atac entre clients. Comprova on s’aplica i prova si els clients encara poden accedir a passarel·les compartides o a altres segments.

Una xarxa de convidats aïllada dona accés a Internet als visitants i els separa dels recursos interns. Comprova des de la xarxa de convidats que només siguin accessibles els serveis autoritzats.

## Entendre les claus precompartides i EAP

Una **clau precompartida** (PSK) és un secret que comparteixen el punt d’accés i els dispositius client. En una xarxa personal, és habitual configurar la mateixa contrasenya als dispositius autoritzats. **EAP** és el protocol d’autenticació extensible que admet diversos mètodes per comprovar les identitats.

EAP dona suport a mètodes com EAP-TLS, EAP-TTLS i PEAP. Un mètode adequat i ben configurat ajuda a comprovar les identitats i a protegir les dades d’autenticació.

## Aplicar límits geogràfics i valorar els portals captius

El geofencing estableix un perímetre virtual i limita l’accés segons la ubicació dels dispositius. És útil si una política només autoritza connexions dins d’una zona física determinada.

Un portal captiu mostra una pàgina d’inici de sessió, de pagament o d’acceptació de les condicions abans de concedir un accés més ampli. L’acceptació de les condicions deixa la identitat de l’usuari sense verificar. Combina el portal amb autenticació Wi-Fi adequada, segmentació de xarxa i restriccions d’accés per als visitants.

## Protegir els dispositius IoT i limitar-ne l’accés

Els dispositius IoT solen tenir recursos limitats i poques funcions de protecció incorporades. Limita l’accés de cada dispositiu a les comunicacions indispensables per a la seva funció.

Aplica les mesures següents als dispositius IoT:

1. **Credencials pròpies**: configura un nom d’usuari i una contrasenya diferents per a cada dispositiu.
2. **Actualitzacions del microprogramari**: instal·la actualitzacions periòdicament per corregir vulnerabilitats.
3. **Segmentació de xarxa**: separa els dispositius IoT dels recursos crítics per limitar l’impacte d’un incident.
4. **Regles de tallafoc**: permet només el trànsit d’entrada i sortida imprescindible per al funcionament del dispositiu.

Aquestes mesures limiten els accessos indeguts als dispositius IoT i redueixen l’abast dels incidents en altres segments.

______

Avalua conjuntament el **filtratge MAC**, la potència d’emissió, l’aïllament de clients i convidats i l’ús de PSK i EAP. Valora les necessitats dels dispositius quan configuris un portal captiu o límits geogràfics. Respecta les **normes aplicables**, com les de la **Federal Communications Commission (FCC)** als Estats Units.

Revisa regularment la configuració del Wi-Fi i dels dispositius IoT. Actualitza els dispositius i les polítiques quan canviï la tecnologia o les necessitats d’accés.

## Referències

- [NIST SP 800-48 rev. 1 (retirada, referència històrica)](https://csrc.nist.gov/publications/detail/sp/800-48/rev-1/final)
- [Examen de certificació CompTIA Network+](https://www.comptia.org/certifications/network)

## Objectius de l’examen sobre amenaces i accés sense fil

Una xarxa bessona maliciosa imita una xarxa sense fil de confiança per atreure clients. Un punt d’accés no autoritzat es connecta a l’entorn gestionat o funciona a prop seu. Una xarxa de convidats separa l’accés dels visitants dels recursos del personal. Un portal captiu organitza els passos per accedir-hi. Preveu el xifratge i la verificació de les identitats per separat. Per als dispositius personals (BYOD), defineix com es registren, quins accessos reben i com es retiren. Limita les rutes i els serveis dels dispositius IoT als que necessiten per funcionar.

Reconeix els atacs habituals pels seus efectes. La saturació de la taula MAC d’un commutador altera el reenviament. La manipulació d’ARP provoca una correspondència falsa entre les capes 3 i 2. La manipulació de DNS altera el resultat de la resolució de noms. L’enginyeria social intenta convèncer una persona perquè reveli una credencial o autoritzi una connexió. Contrasta les proves del commutador, DHCP, ARP, DNS, l’autenticació i el controlador sense fil abans d’atribuir-ne una causa. La segmentació, l’accés autenticat, l’administració protegida i les alertes redueixen l’exposició. Assigna una prova i una persona responsable a cada mesura.

### Classificar els avisos segons l’impacte (objectiu 4.2)

Tria una resposta per a cada avís fictici. Tracta les causes proposades com a hipòtesis fins que les proves hi concordin.

| Avís | Impacte i primera comprovació defensiva |
|---|---|
| El servei deixa de respondre durant un pic de peticions. | Una **denegació de servei (DoS)** afecta la disponibilitat. Un atac distribuït (DDoS) implica diverses fonts. Compara el trànsit d’entrada, la càrrega del servidor i la demanda esperada abans de concloure que hi ha un atac. |
| Després de connectar-se al Wi-Fi, diversos usuaris veuen un avís de certificat inesperat. | Un **atac d’interposició** posa en risc la confidencialitat o la integritat quan un intermediari observa o altera el trànsit. Interromp les sessions afectades. Comprova el certificat esperat, l’inventari de punts d’accés gestionats i els canvis de servidor intermediari autoritzats. |
| Un resolutor retorna una adreça inesperada a diversos clients. | La **falsificació de DNS** dona una resposta falsa. L’**emmetzinament de la memòria cau** manté dades incorrectes que afecten consultes futures. Compara els registres autoritatius de confiança, els temps de vida (TTL) i els registres del resolutor. |
| Un dispositiu genera una alerta després d’un missatge d’inici de sessió enganyós. | La **pesca de credencials** pressiona una persona perquè divulgui dades o aprovi una acció. El **programari maliciós** executa accions perjudicials. Conserva el missatge i les proves del dispositiu, segueix la política de contenció i cerca els mateixos indicis en altres equips. |
| Un visitant segueix un treballador per una porta controlada sense presentar l’acreditació. | El **pas darrere d’una altra persona** eludeix la comprovació individual d’accés. Avisa el servei de seguretat física i conserva els registres d’accés. |

### Distingir dues avaries d’assignació d’adreces (objectiu 4.2)

Un **servidor DHCP no autoritzat** distribueix concessions al marge de la gestió prevista. Un client pot rebre una adreça funcional amb una passarel·la o un resolutor inesperats. Contrasta l’origen i les opcions de la concessió amb l’inventari DHCP autoritzat. Conserva la concessió com a prova i comunica la discrepància. Si el conjunt d’adreces s’ha exhaurit, el servidor legítim es queda sense adreces disponibles per als clients nous. Comprova quantes adreces queden abans d’atribuir l’avaria a un servidor no autoritzat.

### Detectar una hipòtesi de reenviament incorrecta (objectiu 4.2)

Si se satura la **taula MAC**, el commutador pot deixar d’aprendre destinacions noves. El trànsit unicast amb destinació desconeguda pot arribar a altres ports de la mateixa VLAN, segons la configuració. L’**emmetzinament d’ARP** deixa una associació de veïnatge errònia en un dispositiu. Compara els esdeveniments d’aprenentatge del commutador amb l’entrada de la passarel·la en el dispositiu afectat. Una associació falsa pot desviar el trànsit o provocar pèrdua de connectivitat. Comprova si hi ha cap canvi autoritzat de dispositiu actiu abans de comunicar l’incident.

## Passos següents

Continua amb els [mètodes de detecció i prevenció (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) o torna al [curs Network+](/network-plus-start/).

## Etapa 10 del laboratori progressiu: seguretat sense fil

Aquesta etapa amplia la [topologia compartida del curs](/network-plus-start/#laboratori-progressiu-n10-009). Treballa en una còpia aïllada del simulador. Desa l’estat inicial amb el nom `10-before`.

**Crea i comprova:** prepara un diagrama, una configuració, una captura, un registre, un tiquet o una fitxa de prova que cobreixi WPA2, WPA3, PSK, 802.1X, certificats EAP, trames protegides, segmentació de convidats i IoT, aïllament i rotació de claus. Relaciona cada decisió amb R1, R2, SW1, SW2, AP1, SRV1 o un dispositiu final de la topologia compartida. Anota el resultat esperat i l’observat.

### Provocar l’avaria i recuperar el servei

Situa IOT1 a la VLAN del personal o fes servir una clau de prova feble. Restableix la segmentació i elimina la credencial de prova.

### Lliurament i criteri de superació

Lliura **`10-network-plus-course-wireless-security-iot-access.md`** amb la finalitat, els nodes afectats, el risc i el procediment per desfer els canvis. Afegeix les proves de l’estat inicial, l’avaria, la recuperació i la neteja.

**Superat:** el document cobreix els temes indicats, justifica el diagnòstic, acredita la recuperació del servei requerit i confirma la neteja.

[Etapa anterior (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-wireless-standards-technologies/) | [Etapa següent (en anglès)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/)

### Recorregut reproduïble i exemple complet

Utilitza AP1 i AP2 per segmentar amb WPA2-PSK. Prova la connexió de LAP1 a SRV1 i la de IOT1 al servei DNS necessari. Denega la resta de destinacions IoT amb una ACL a R1. Registra un flux permès i un de blocat. Els punts d’accés integrats del Packet Tracer no reprodueixen una cadena completa de certificats EAP d’empresa. Fes servir l’exemple de resultat esperat: `identity device01, server certificate valid, EAP success, VLAN 10, RADIUS Access-Accept`. Identifica’l com a exemple de registre facilitat.

### Font principal

- [Objectius de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectius vigents del N10-009, versió 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
