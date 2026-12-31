---
title: "Comparació entre Tailscale i Headscale"
date: 2026-05-24
lastmod: 2026-12-31
toc: true
draft: false
description: "Compara Tailscale i Headscale segons el model d'allotjament, la identitat, les funcions, el cost, les operacions i l'assistència per triar una VPN de malla basada en WireGuard que s'adapti a les teves necessitats."
genre: ["VPN", "Seguretat de xarxa", "Allotjament propi", "WireGuard", "Confiança zero", "Xarxes de malla", "Codi obert", "Infraestructura al núvol", "Accés remot", "Gestió de xarxes"]
tags: ["tailscale en comparació amb headscale", "headscale en comparació amb tailscale", "vpn amb allotjament propi", "vpn amb wireguard", "vpn de malla", "xarxes de confiança zero", "alternativa a tailscale", "configuració de headscale", "comparació de vpn", "vpn de codi obert", "preus de tailscale", "funcions de headscale", "malla amb wireguard", "xarxa privada", "rendiment de la vpn", "funcions de tailscale", "instal·lació de headscale", "xarxes de malla", "accés remot segur", "seguretat de la vpn", "coordinació de xarxa", "tailnet", "desplegament de vpn", "vpn empresarial", "vpn per a laboratoris domèstics", "xarxes amb allotjament propi", "cost de tailscale", "headscale amb docker", "gestió de vpn", "servidor de coordinació de wireguard"]
cover: "/img/cover/tailscale-vs-headscale-comparison-guide.webp"
coverAlt: "Il·lustració d'una xarxa de malla amb dispositius interconnectats per línies lluminoses sobre un fons fosc. Els dispositius són icones estilitzades de colors vius que representen connexions segures."
coverCaption: ""
---

## Introducció

**Tailscale** gestiona el servei de coordinació de la teva VPN mallada amb [WireGuard](https://www.wireguard.com/). **Headscale** et permet allotjar un servidor de coordinació compatible i continuar fent servir els clients de Tailscale als teus dispositius. Tria entre un servei gestionat i assumir la responsabilitat directa del servidor, les dades i la recuperació.

Totes dues configuracions admeten connexions directes entre iguals. Si els dispositius necessiten un repetidor, el recorregut del trànsit depèn de com estiguin configurats els repetidors i de quins servidors siguin accessibles per a tots dos dispositius.

______

## Com funcionen les VPN de malla i WireGuard

Abans de comparar les dues opcions, convé entendre la tecnologia en què es basen:

### Què és WireGuard?

**WireGuard** és un protocol VPN modern i d'alt rendiment que ofereix:
- **Rendiment excepcional:** Fins a 10 vegades més ràpid que OpenVPN
- **Superfície d'atac mínima:** Només unes 4.000 línies de codi (davant de més de 100.000 d'OpenVPN)
- **Criptografia moderna:** Curve25519, ChaCha20, Poly1305
- **Integrat al nucli de Linux:** Des de Linux 5.6 (2020)

### Què és una VPN de malla?

Una **VPN de malla** estableix connexions directes entre dispositius en comptes d'encaminar tot el trànsit a través d'un servidor central:
- **Connexions directes:** Els dispositius es connecten directament entre si quan és possible
- **Pas a través de NAT:** Travessa automàticament tallafocs i dispositius NAT
- **Menys latència:** Evita salts innecessaris per servidors centrals
- **Millor rendiment:** Aprofita tota l'amplada de banda entre iguals

### La funció dels servidors de coordinació

WireGuard, per si sol, és un protocol. Per crear una VPN de malla, necessites un **servidor de coordinació** (o pla de control) que:
- Gestioni l'autenticació i l'autorització dels dispositius
- Distribueixi les claus públiques dels dispositius de la xarxa
- Faciliti el pas a través de NAT i el descobriment d'iguals
- Gestioni les polítiques de control d'accés
- Proporcioni resolució DNS dins de la xarxa

Tant **Tailscale** com **Headscale** són servidors de coordinació que s'encarreguen d'aquestes tasques.

______

## Comparació entre Tailscale i Headscale: visió general

| Aspecte | Tailscale | Headscale |
| --- | --- | --- |
| **Pla de control** | Tailscale allotja i manté el servei | Tu allotges i mantens el servidor |
| **Llicència** | Servei allotjat amb components de client de codi obert | Servidor amb llicència BSD de 3 clàusules |
| **Programari client** | Clients de Tailscale | Clients compatibles de Tailscale |
| **Abast de la xarxa** | Tailnet gestionada des de la consola d'administració | Una tailnet per cada servidor Headscale |
| **Costos** | Quotes del pla i càrrecs per ús, si escau | Allotjament, amplada de banda i temps del personal |

______

{{< section-alias "full-de-ruta-i-desenvolupament-futur" "full-de-ruta-de-tailscale-2026" "estat-de-headscale-2026" >}}

## Comparació detallada de funcions

Aquesta comparativa cobreix el servei allotjat de Tailscale i **Headscale v0.29.9**. Consulta els límits del teu pla de Tailscale i de la plataforma del client. Quan despleguis Headscale, consulta la documentació de la versió del teu servidor i prova els clients i les polítiques que preveus fer servir. [Documentació de les funcions de Tailscale](https://tailscale.com/docs/features) · [Llista de funcions de Headscale v0.29.9](https://github.com/juanfont/headscale/blob/v0.29.9/docs/about/features.md)

### Funcions bàsiques de xarxa

| Funció | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Malla WireGuard i travessament de NAT** | Compatible | Compatible mitjançant els clients de Tailscale |
| **Encaminadors de subxarxa i nodes de sortida** | Compatibles | Compatibles |
| **Commutació per error de rutes** | Encaminadors redundants que anuncien el mateix prefix | Commutació per error entre rutes amb el mateix prefix. Planifica per separat la recuperació del servidor de control |
| **MagicDNS i DNS dividit** | Compatibles | Compatibles, amb registres DNS addicionals opcionals |
| **IPv4 i IPv6** | Compatibles | Compatibles |

Consulta la [commutació per error de rutes a Headscale](https://headscale.net/stable/ref/routes/#high-availability).

### Control d'accés i seguretat

| Funció | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **ACL, Grants i etiquetes** | Compatibles | Compatibles amb límits en la sintaxi de les polítiques |
| **Proveïdor d'identitat** | Inici de sessió gestionat amb proveïdors compatibles | Registre amb OIDC. Els atributs de grup d'OIDC no omplen els grups de les ACL |
| **Regles d'estat de seguretat dels dispositius** | Els atributs depenen del pla | No compatibles |
| **Tailnet Lock** | Compatible | No compatible |

Consulta els [límits de les polítiques de Headscale](https://headscale.net/stable/ref/policy/), l'[ús d'OIDC a Headscale](https://headscale.net/stable/ref/oidc/) i la [funció Tailnet Lock de Tailscale](https://tailscale.com/docs/features/tailnet-lock).

### Gestió i administració

| Funció | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Administració** | Consola d'administració allotjada i API REST | Interfície de línia d'ordres del servidor i API REST i gRPC. Les interfícies web de la comunitat són projectes independents |
| **Clients mòbils** | Tailscale per a Android i iOS | Les mateixes aplicacions configurades per a un servidor de coordinació personalitzat |
| **Registres de fluxos de xarxa** | Disponibles als plans que inclouen la funció | No compatibles. Fes servir els registres del servidor i del client per al diagnòstic |

Consulta la [documentació de les API de Headscale](https://headscale.net/stable/ref/api/) i els [registres de fluxos de xarxa de Tailscale](https://tailscale.com/docs/features/logging/network-flow-logs).

### Funcions avançades

| Funció | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Tailscale SSH** | Disponible en clients compatibles | Compatible. Comprova la plataforma del client i la política SSH |
| **Taildrop i Taildrive** | Compatibles | Compatibles |
| **Serve i Funnel** | Compartició privada amb Serve i pública amb Funnel | Aquesta versió no admet cap de les dues funcions |
| **DERP** | Mapa de repetidors de Tailscale amb opcions per a repetidors personalitzats | Mapa de repetidors de Tailscale per defecte, amb DERP integrat o personalitzat com a opció |
| **Peer Relay** | Requereix un dispositiu repetidor configurat i accessible | Compatible amb clients compatibles i una política de repetidors |

______

## Comparació de preus (2026)

### Preus de Tailscale

Consulta el pla vigent per saber els límits d'usuaris i recursos, quines funcions inclou i com es factura. El pla **Personal** és gratuït per a ús personal i inclou fins a sis usuaris, dispositius d'usuari il·limitats i una quota independent per als recursos etiquetats. Dimensiona els desplegaments de pagament segons el pla aplicable. [Preus de Tailscale](https://tailscale.com/pricing)

### Costos de Headscale

Headscale no cobra cap quota de llicència de programari. Preveu els costos d'**allotjament, amplada de banda dels repetidors, monitoratge, còpies de seguretat i temps del personal**. Inclou les tasques de recuperació i qualsevol infraestructura d'identitat o de repetidors independent quan comparis el cost total.

______

## Comparació del rendiment

{{< section-alias "proves-de-rendiment-en-condicions-reals-2026" "proves-de-taxa-de-transferència-entre-iguals" "proves-de-latència" >}}

### Latència i taxa de transferència

Les **connexions directes** transporten trànsit WireGuard entre iguals per UDP. Amb els mateixos dispositius finals, versions del client i condicions de xarxa, un canvi de servidor de coordinació per si sol no permet predir una diferència de velocitat. La CPU dels dispositius finals, la capacitat del camí i les condicions de xarxa també influeixen en el resultat. Els camins directes solen oferir menys latència i més cabal perquè eviten el pas pel relé. [Tipus de connexió de Tailscale](https://tailscale.com/docs/reference/connection-types)

Les **connexions amb repetidor** transporten el mateix trànsit xifrat d'extrem a extrem a través d'un altre dispositiu. Els clients de Tailscale normalment comencen amb **DERP** i després proven un camí directe per UDP. Si la connexió directa falla, fan servir un **Peer Relay** configurat i accessible, si n'hi ha cap de disponible. Si no, continuen fent servir DERP. La distància, l'amplada de banda disponible i la càrrega del repetidor influeixen en la latència i la taxa de transferència. Headscale fa servir per defecte el mapa DERP de Tailscale. També pots afegir repetidors integrats o personalitzats. Si elimines tots els altres repetidors, un únic servidor DERP integrat es converteix en un punt únic de fallada. [Configuració de DERP a Headscale](https://headscale.net/stable/ref/derp/)

Per comparar els teus camins de xarxa, executa `tailscale ping <peer>` i consulta `tailscale status` durant la transferència. Una resposta inicial per DERP seguida d'una resposta directa indica un canvi de camí. Repeteix la mateixa transferència amb els mateixos dispositius finals, versions del client i sentit de transferència. Registra el temps d'anada i tornada i la taxa de transferència per separat per a cada camí confirmat. Executa `tailscale netcheck` als dos dispositius finals si el trànsit continua passant per un repetidor. [Referència de la línia d'ordres de Tailscale](https://tailscale.com/docs/reference/tailscale-cli)

{{< section-alias "ús-de-recursos" >}}

### Escalabilitat

Headscale recomana **SQLite**. El suport per a PostgreSQL està en mode de manteniment. Dimensiona el desplegament amb una prova pilot que reflecteixi el nombre de nodes, els canvis de rutes, la rotació de dispositius i el trànsit dels repetidors. [Preguntes freqüents de Headscale](https://headscale.net/stable/about/faq/)

______

## Comparació de la seguretat

### Seguretat de la infraestructura

| Aspecte | Tailscale | Headscale |
| --- | --- | --- |
| **Seguretat del servidor de control** | Tailscale manté el servei allotjat | Tu protegeixes el servidor amfitrió, TLS, la configuració i l'accés administratiu |
| **Trànsit entre iguals** | WireGuard xifra les dades de càrrega útil d'extrem a extrem | Mateix xifratge WireGuard al client |
| **Autorització dels nodes** | Si actives Tailnet Lock, la funció afegeix signatures de nodes de confiança | No admet Tailnet Lock |

### Consideracions sobre la privadesa

Headscale et permet triar on deses la **base de dades de coordinació**. Tingues en compte les metadades que també tracten el proveïdor d'identitat, el proveïdor d'infraestructura i qualsevol repetidor de tercers que facis servir. Per exemple, el mapa DERP per defecte encara dirigeix els clients als repetidors de Tailscale quan necessiten DERP. Els dispositius xifren les dades de càrrega útil d'extrem a extrem tant en connexions directes com en connexions amb repetidor. [Configuració de DERP a Headscale](https://headscale.net/stable/ref/derp/) · [Tipus de connexió de Tailscale](https://tailscale.com/docs/reference/connection-types)

______

## Comparació de la configuració i el desplegament

### Com configurar Tailscale

**Temps necessari:** 5-10 minuts

1. **Crea un compte** a [tailscale.com](https://tailscale.com/)
2. **Instal·la el client** a cada dispositiu (amb una ordre o baixant l'aplicació)
3. **Autentica't** amb OAuth (Google, Microsoft, GitHub, etc.)
4. **Configura les ACL** (opcional, ho pots fer més endavant)
5. **Fet!** La xarxa funciona immediatament

**Exemple d'instal·lació (Linux):**

> **Revisa l'instal·lador abans d'executar-lo.** Baixa'l en un fitxer temporal, inspecciona'l i confirma la distribució del sistema i l'origen del paquet. Després de la instal·lació, executa `tailscale version` i `tailscale status` per verificar el resultat. Si la instal·lació falla, elimina el paquet amb el gestor de paquets de la teva distribució i restaura l'estat anterior del paquet a partir de la còpia de seguretat del sistema.

```bash
curl -fsSL https://tailscale.com/install.sh -o /tmp/tailscale-install.sh
less /tmp/tailscale-install.sh
sh /tmp/tailscale-install.sh
sudo tailscale up
```

### Com configurar Headscale

**Temps necessari:** 30-90 minuts (la primera vegada)

1. **Prepara el servidor** (es recomana un VPS amb IP pública i 1 GB de RAM o més)
2. **Configura el DNS** (un registre A que apunti al servidor)
3. **Instal·la Headscale** (amb el gestor de paquets o Docker)
4. **Configura Headscale** (config.yaml amb l'URL del servidor, la base de dades, etc.)
5. **Configura els certificats TLS** (es recomana Let's Encrypt)
6. **Inicia el servei de Headscale**
7. **Crea usuaris** amb la CLI: `headscale users create alice`
8. **Instal·la el client de Tailscale** a cada dispositiu
9. **Configura els clients** perquè facin servir el servidor de coordinació personalitzat
10. **Registra els nodes** amb autenticació web o claus de preautenticació
11. **Configura les ACL** (fitxer policy.json)

**Exemple d'instal·lació de Headscale (Ubuntu):**
```bash
# Instal·la Headscale
curl -fsSL https://github.com/juanfont/headscale/releases/download/v0.29.9/headscale_0.29.9_linux_amd64.deb -o headscale.deb
sudo apt install ./headscale.deb

# Configura Headscale
sudo nano /etc/headscale/config.yaml
# Defineix server_url com https://headscale.example.com

# Inicia el servei
sudo systemctl enable --now headscale

# Crea un usuari
headscale users create myuser

# Al dispositiu client
sudo tailscale up --login-server=https://headscale.example.com
```

Per registrar un dispositiu sense OIDC, obre l'URL de registre que mostra el client i aprova el dispositiu al servidor. [Autenticació web de Headscale](https://headscale.net/stable/ref/registration/#web-authentication)

**Opció més fàcil de configurar:** La configuració inicial és molt més senzilla amb **Tailscale**.

______

## Complexitat operativa

### Gestió diària

| Tasca | Tailscale | Headscale |
| --- | --- | --- |
| **Actualitzacions** | Tailscale actualitza el pla de control allotjat. Tu gestiones les actualitzacions dels clients i dispositius | Tu actualitzes Headscale, el servidor amfitrió i els clients |
| **Còpies de seguretat** | Tailscale s'encarrega de les còpies de seguretat de la seva plataforma. Tu conserves còpies de la política de la tailnet i dels paràmetres del desplegament | Tu fas còpies de seguretat de la base de dades, la configuració, les polítiques i les claus del servidor |
| **Recuperació** | Tailscale restaura el seu servei. Tu recuperes l'accés al sistema d'identitat i els dispositius, i comproves les rutes i polítiques | Tu restaures l'estat de coordinació i els repetidors que allotgis i després comproves els clients, les rutes i les polítiques |

### Feina de manteniment

**Tailscale.** Conserva una còpia de la política de la tailnet i un pla de recuperació per al proveïdor d'identitat, els dispositius finals, els encaminadors de subxarxa i els nodes de sortida. Durant una interrupció del servei de coordinació, els dispositius en funcionament amb un estat desat a la memòria cau i claus vàlides encara poden arribar a altres dispositius coneguts. El registre de dispositius nous i els canvis de política depenen del servei de coordinació. [Documentació de la política de la tailnet](https://tailscale.com/docs/features/tailnet-policy-file) · [Comportament de Tailscale quan falla la coordinació](https://tailscale.com/docs/reference/coordination-server-down) · [Seguretat de la plataforma Tailscale](https://tailscale.com/security)

**Headscale.** Abans d'actualitzar, atura el servei i desa una còpia de seguretat de la base de dades i la configuració en un altre equip. Inclou els fitxers de política que es desen per separat, les claus del servidor i els secrets TLS o OIDC que tinguis fora dels directoris estàndard. Passa per les versions menors estables en l'ordre documentat, fes servir l'última revisió de cada versió i consulta les notes de versió per saber si hi ha canvis de configuració. Prova de restaurar conjuntament la base de dades i la configuració corresponent abans de confiar en la còpia. Després de la recuperació, comprova el registre de dispositius, les regles d'accés, les rutes, el DNS i una connexió amb repetidor. [Guia d'actualització i còpies de seguretat de Headscale](https://headscale.net/stable/setup/upgrade/)

Si t'encarregues del pla de control, practica la [còpia de seguretat i la restauració de Headscale en un servidor de substitució](/articles/headscale-backup-restore-drill/).

**Monitoratge.** Assigna a una persona la comprovació de l'accessibilitat del pla de control, la caducitat dels certificats TLS i les còpies de seguretat fallides. Envia els avisos per un canal independent del servidor Headscale. Mantén en privat el [punt d'accés a les mètriques de Headscale](https://headscale.net/stable/ref/debug/).

______

## Recomanacions segons el cas d'ús

### Tria Tailscale si:

Tria **Tailscale** si vols que el proveïdor gestioni el pla de control, si necessites funcions com Tailnet Lock o Funnel o si et cal un contracte de suport comercial. Comprova què inclou el pla i assigna un responsable de les actualitzacions dels clients i de la recuperació dels dispositius finals.

### Tria Headscale si:

Tria **Headscale** si vols allotjar la base de dades de coordinació i tens una persona que aplicarà els pedaços al servidor, mantindrà l'accés als repetidors i provarà la recuperació. Abans de migrar, prova en un desplegament pilot totes les funcions i plataformes de client que necessitis.

### Enfocament híbrid: fes servir totes dues opcions

Algunes organitzacions fan servir **totes dues solucions**:

1. **Tailscale per a producció** - Infraestructura crítica amb SLA i assistència
2. **Headscale per al desenvolupament i les proves** - Entorns de desenvolupament de baix cost
3. **Tailscale per a usuaris sense perfil tècnic** - Incorporació senzilla del personal
4. **Headscale per als equips tècnics** - Personal d'enginyeria familiaritzat amb l'allotjament propi

______

## Escenaris de migració

### Migrar de Tailscale a Headscale

**Motivació:** Reduir costos, guanyar sobirania sobre les dades i augmentar el control

**Procés:**
1. Desplega el servidor de Headscale i comprova que funcioni
2. Prova Headscale amb un subconjunt de dispositius no crítics
3. Exporta les ACL de Tailscale i adapta-les a Headscale
4. Migra els dispositius gradualment al servidor de coordinació de Headscale
5. Actualitza la configuració DNS i les rutes de subxarxa
6. Cancel·la la subscripció a Tailscale

**Reptes:**
- No hi ha cap eina de migració automatitzada
- Cal tornar a autenticar tots els dispositius
- La sintaxi de les ACL és compatible, però cal provar-la

**Temps necessari:** 5-20 hores, segons la complexitat

### Migrar de Headscale a Tailscale

**Motivació:** Reduir la feina operativa, obtenir funcions empresarials i disposar de més assistència

**Procés:**
1. Crea un compte de Tailscale i configura les ACL
2. Instal·la els clients de Tailscale (poden substituir els clients existents si són al mateix dispositiu)
3. Connecta cada dispositiu a la tailnet allotjada de destinació. Si la interfície de línia d'ordres ho admet, executa `tailscale login --login-server=https://controlplane.tailscale.com`
4. Verifica la connectivitat i els controls d'accés
5. Retira el servidor de Headscale

**Reptes:**
- Cal tornar a autenticar tots els dispositius
- Alguns usuaris podrien necessitar comptes de Tailscale (correu electrònic o SSO)
- Cal gestionar el canvi i comunicar-lo als usuaris

**Temps necessari:** 2-8 hores, segons la mida del desplegament

______

## Comunitat i ecosistema

### Ecosistema de Tailscale

| Recurs | Disponibilitat |
|----------|--------------|
| **Documentació oficial** | ✅ Completa i ben mantinguda |
| **Fòrum de la comunitat** | ✅ Fòrum actiu amb participació del personal de Tailscale |
| **Servidor de Discord** | ✅ Molt actiu, amb personal que respon |
| **Incidències a GitHub** | ❌ Codi tancat (les aportacions es fan al fòrum) |
| **Stack Overflow** | ✅ Etiqueta activa amb més de 2.000 preguntes |
| **Tutorials de YouTube** | ✅ Contingut oficial i de la comunitat |
| **Integracions** | ✅ Docker, Kubernetes, Terraform, Synology, QNAP, etc. |

### Ecosistema de Headscale

| Recurs | Disponibilitat |
|----------|--------------|
| **Documentació oficial** | ✅ Bona, mantinguda per la comunitat |
| **Fòrum de la comunitat** | ⚠️ GitHub Discussions fa de fòrum |
| **Servidor de Discord** | ✅ Servidor actiu de la comunitat |
| **Incidències a GitHub** | ✅ Codi obert, seguiment actiu d'incidències (més de 38.900 estrelles) |
| **Stack Overflow** | ⚠️ Comunitat més petita (unes 100 preguntes) |
| **Tutorials de YouTube** | ⚠️ Contingut creat per la comunitat |
| **Interfícies web** | ⚠️ Diverses opcions de la comunitat (Headscale-UI, Headplane, ouroboros) |
| **Operador de Kubernetes** | ⚠️ Operador mantingut per la comunitat |

**Mida de la comunitat (2026):**
- **Tailscale:** Més de 100.000 membres actius a la comunitat, amb el suport d'una empresa ben finançada
- **Headscale:** Més de 10.000 membres actius a la comunitat, projecte de codi obert

______

## Exemples de configuració avançada

### Headscale amb Docker Compose

```yaml
version: '3'
services:
  headscale:
    image: headscale/headscale:0.29.9
    container_name: headscale
    restart: unless-stopped
    ports:
      - "127.0.0.1:8080:8080"  # API/web
      - "443:443"              # HTTPS
      - "3478:3478/udp"        # STUN
    volumes:
      - ./config:/etc/headscale
      - ./data:/var/lib/headscale
    command: serve
    environment:
      - TZ=UTC
```

### Exemple d'ACL de Headscale

```json
{
  "groups": {
    "group:admin": ["alice@", "bob@"],
    "group:developers": ["charlie@", "diana@"]
  },
  "hosts": {
    "production-db": "100.64.0.10/32",
    "staging-db": "100.64.0.20/32"
  },
  "acls": [
    {
      "action": "accept",
      "src": ["group:admin"],
      "dst": ["*:*"]
    },
    {
      "action": "accept",
      "src": ["group:developers"],
      "dst": ["staging-db:5432", "autogroup:self:*"]
    }
  ]
}
```

### Configuració del client de Tailscale (amb Headscale)

```bash
# Linux
sudo tailscale up \
  --login-server=https://headscale.example.com \
  --accept-routes \
  --advertise-tags=tag:server

# Amb una clau de preautenticació
headscale preauthkeys create --user engineering --expiration 1h

sudo tailscale up \
  --login-server=https://headscale.example.com \
  --authkey=<YOUR_AUTH_KEY>
```

______

## Resolució d'incidències habituals

### Incidències de Tailscale

| Problema | Solució |
|---------|----------|
| **No es pot connectar al servidor de coordinació** | Revisa el tallafoc i comprova la connexió a internet |
| **La connexió directa falla** | Comprova els dos dispositius amb `tailscale netcheck`. Fes servir `tailscale status` per saber quin camí amb relé s’utilitza |
| **Latència alta** | Comprova que s'hagi establert una connexió directa (sense retransmissió) |
| **La clau ha caducat** | Torna a autenticar-te o desactiva la caducitat de les claus a la consola d'administració |
| **Una ACL bloqueja el trànsit** | Revisa les regles de les ACL i prova la configuració |

### Incidències de Headscale

| Problema | Solució |
|---------|----------|
| **Els nodes no es registren** | Comprova que es pugui accedir a l'URL de Headscale i revisa el certificat TLS |
| **La resolució DNS falla** | Comprova que MagicDNS estigui ben configurat a config.yaml |
| **El retransmissor DERP no funciona** | Comprova que el port STUN (3478/udp) estigui obert i revisa la configuració de DERP |
| **Els nodes queden fora de línia després de reiniciar** | Comprova que els clients estiguin configurats per executar-se a l'inici del sistema |
| **Els canvis de les ACL no s'apliquen** | Torna a carregar Headscale amb `systemctl reload headscale` |
| **La base de dades s'ha corromput** | Restaura la base de dades i la configuració corresponent a partir d’una còpia de seguretat verificada |

### Ordres de diagnòstic

```bash
# Diagnòstics de Tailscale
tailscale status
tailscale netcheck
tailscale ping <hostname>
tailscale debug derp

# Diagnòstics de Headscale
headscale nodes list
headscale nodes list-routes
journalctl -u headscale -f  # Mostra els registres
```

______

## Bones pràctiques de seguretat

### Per a totes dues solucions

1. **Activa la caducitat de les claus** - Obliga els usuaris a tornar-se a autenticar periòdicament
2. **Aplica el principi del mínim privilegi** - Concedeix només els permisos d'accés necessaris a les ACL
3. **Etiqueta els nodes d'infraestructura** - Separa els dispositius dels usuaris dels servidors
4. **Activa l'MFA** - Exigeix autenticació multifactor quan els usuaris iniciïn sessió
5. **Revisa els registres** - Consulta els registres d'auditoria i de diagnòstic disponibles a la teva instal·lació
6. **Mantén els clients actualitzats** - Aplica els pedaços de seguretat de seguida

### Seguretat específica de Headscale

1. **Reforça el sistema operatiu del servidor** - Segueix les guies CIS Benchmarks i desactiva els serveis innecessaris
2. **Fes servir Let's Encrypt** - Automatitza la gestió dels certificats TLS
3. **Implementa fail2ban** - Evita els intents d'accés per força bruta
4. **Fes còpies de seguretat periòdiques** - Automatitza les còpies de seguretat de la base de dades i desa-les en una ubicació separada
5. **Actualitza de seguida** - Fes el seguiment de les versions de Headscale per detectar pedaços de seguretat
6. **Segmenta la xarxa** - Aïlla el servidor de Headscale en una VLAN de gestió
7. **Activa el tallafoc** - Exposa només els ports necessaris (443, 3478/udp)

______

## Conclusió

Tria **Tailscale** si vols un servei de coordinació gestionat o **Headscale** si vols responsabilitzar-te de la coordinació i la recuperació. Basa la decisió en les funcions que necessites i en els camins de xarxa que fan servir els teus dispositius. Prova una connexió representativa des de cada xarxa abans de fer el canvi.

______

## Referències i recursos

1. [Lloc web oficial de Tailscale](https://tailscale.com/)
2. [Documentació de Tailscale](https://tailscale.com/kb/)
3. [Documentació oficial de Headscale](https://headscale.net/)
4. [Repositori de Headscale a GitHub](https://github.com/juanfont/headscale)
5. [Lloc web oficial de WireGuard](https://www.wireguard.com/)
6. [Blog de Tailscale - Com funciona Tailscale](https://tailscale.com/blog/how-tailscale-works/)
7. [Arquitectura de confiança zero del NIST](https://csrc.nist.gov/publications/detail/sp/800-207/final)
8. [Llibre blanc tècnic de WireGuard](https://www.wireguard.com/papers/wireguard.pdf)
