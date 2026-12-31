---
title: "Tailscale versus Headscale"
date: 2026-05-24
lastmod: 2026-12-31
toc: true
draft: false
description: "Vergelijk Tailscale en Headscale op hostingmodel, identiteitsbeheer, functies, kosten, beheer en ondersteuning om een WireGuard-mesh-VPN te kiezen die bij je past."
genre: ["VPN", "Netwerkbeveiliging", "Zelfgehost", "WireGuard", "Zero Trust", "Meshnetwerken", "Openbronsoftware", "Cloudinfrastructuur", "Externe toegang", "Netwerkbeheer"]
tags: ["tailscale versus headscale", "headscale versus tailscale", "zelfgehoste vpn", "VPN op basis van WireGuard", "VPN in een meshnetwerk", "zero-trustnetwerken", "alternatief voor tailscale", "headscale instellen", "vpn-vergelijking", "VPN met openbroncode", "tailscale-prijzen", "headscale-functies", "WireGuard-meshnetwerk", "privénetwerk", "vpn-prestaties", "tailscale-functies", "headscale installeren", "meshnetwerken", "beveiligde externe toegang", "vpn-beveiliging", "netwerkcoördinatie", "tailnet", "vpn-implementatie", "bedrijfs-vpn", "vpn voor thuislabs", "zelfgehoste netwerken", "tailscale-kosten", "headscale met docker", "vpn-beheer", "wireguard-coördinatieserver"]
cover: "/img/cover/tailscale-vs-headscale-comparison-guide.webp"
coverAlt: "Een illustratie van een meshnetwerk waarin apparaten via oplichtende lijnen met elkaar verbonden zijn tegen een donkere achtergrond. De apparaten zijn afgebeeld als gestileerde pictogrammen in levendige kleuren die beveiligde verbindingen voorstellen."
coverCaption: ""
---

## Inleiding

**Tailscale** beheert de coördinatiedienst voor je mesh-VPN op basis van [WireGuard](https://www.wireguard.com/). Met **Headscale** draai je zelf een compatibele coördinatieserver en gebruik je op je apparaten de Tailscale-clients. Kies tussen een beheerde dienst en eigen verantwoordelijkheid voor de server, de gegevens en het herstel.

Beide opstellingen ondersteunen directe verbindingen tussen apparaten. Als de apparaten een relay nodig hebben, hangt de route van het verkeer af van de relayconfiguratie en welke servers beide apparaten bereiken.

______

## Mesh-VPN's en WireGuard begrijpen

Voor de vergelijking is het belangrijk om de onderliggende technologie te begrijpen:

### Wat is WireGuard?

**WireGuard** is een modern VPN-protocol dat hoge prestaties levert en het volgende biedt:
- **Uitzonderlijke prestaties:** Tot 10 keer sneller dan OpenVPN
- **Minimaal aanvalsoppervlak:** Slechts ~4,000 regels code (tegenover 100,000+ voor OpenVPN)
- **Moderne cryptografie:** Curve25519, ChaCha20, Poly1305
- **Ingebouwd in de Linux-kernel:** Sinds Linux 5.6 (2020)

### Wat is een mesh-VPN?

Een **mesh-VPN** zet peer-to-peerverbindingen tussen apparaten op in plaats van al het verkeer via een centrale server te leiden:
- **Directe verbindingen:** Apparaten maken waar mogelijk rechtstreeks verbinding met elkaar
- **NAT-traversal:** Passeert automatisch firewalls en NAT
- **Lagere latentie:** Geen onnodige tussenstappen via centrale servers
- **Betere prestaties:** Gebruikt de volledige bandbreedte tussen peers

### De rol van coördinatieservers

WireGuard zelf is alleen een protocol. Voor een mesh-VPN heb je een **coördinatieserver** (of besturingsvlak) nodig die:
- Authenticatie en autorisatie van apparaten beheert
- Openbare sleutels van de deelnemende apparaten verspreidt
- NAT-traversal ondersteunt en helpt peers te vinden
- Toegangsbeleid beheert
- DNS-naamomzetting binnen het netwerk verzorgt

**Tailscale** en **Headscale** zijn beide coördinatieservers die deze taken uitvoeren.

______

## Tailscale versus Headscale: overzicht

| Aspect | Tailscale | Headscale |
| --- | --- | --- |
| **Besturingslaag** | Tailscale host en onderhoudt de dienst | Je host en onderhoudt de server zelf |
| **Licentie** | Gehoste dienst met opensourceonderdelen voor de client | Server met een BSD-licentie met drie clausules |
| **Clientsoftware** | Tailscale-clients | Compatibele Tailscale-clients |
| **Netwerkbereik** | Tailnet onder beheer via de beheerconsole | Eén tailnet per Headscale-server |
| **Kosten** | Abonnements- en gebruikskosten, indien van toepassing | Hosting, bandbreedte en personeelsuren |

______

{{< section-alias "toekomstplannen-en-ontwikkeling" "ontwikkelplannen-van-tailscale-2026" "stand-van-zaken-bij-headscale-2026" >}}

## Uitgebreide functievergelijking

Deze vergelijking gaat over de gehoste dienst van Tailscale en **Headscale v0.29.9**. Controleer de limieten van je Tailscale-abonnement en clientplatform. Raadpleeg bij de installatie van Headscale de documentatie voor jouw serverversie en test de clients en beleidsregels die je wilt gebruiken. [Documentatie over Tailscale-functies](https://tailscale.com/docs/features) · [Functieoverzicht van Headscale v0.29.9](https://github.com/juanfont/headscale/blob/v0.29.9/docs/about/features.md)

### Basisnetwerkfuncties

| Functie | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **WireGuard-meshnetwerk en verbindingen door NAT** | Ondersteund | Ondersteund via Tailscale-clients |
| **Subnetrouters en uitgangsknooppunten** | Ondersteund | Ondersteund |
| **Routeovername bij uitval** | Redundante routers kondigen dezelfde prefix aan | Overname tussen routes met dezelfde prefix. Plan het herstel van de besturingsserver apart |
| **MagicDNS en gesplitste DNS** | Ondersteund | Ondersteund, met optionele extra DNS-records |
| **IPv4 en IPv6** | Ondersteund | Ondersteund |

Zie [routeovername bij uitval in Headscale](https://headscale.net/stable/ref/routes/#high-availability).

### Toegangsbeheer en beveiliging

| Functie | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **ACL's, Grants en tags** | Ondersteund | Ondersteund met beperkingen in de beleidssyntaxis |
| **Identiteitsprovider** | Beheerde aanmelding via ondersteunde providers | Registratie via OIDC. OIDC-groepsclaims vullen ACL-groepen niet |
| **Regels voor de beveiligingsstatus van apparaten** | Attributen verschillen per abonnement | Niet ondersteund |
| **Tailnet Lock** | Ondersteund | Niet ondersteund |

Zie [beperkingen van het Headscale-beleid](https://headscale.net/stable/ref/policy/), [OIDC in Headscale](https://headscale.net/stable/ref/oidc/) en [Tailnet Lock van Tailscale](https://tailscale.com/docs/features/tailnet-lock).

### Beheer en administratie

| Functie | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Beheer** | Gehoste beheerconsole en REST-API | Opdrachtregelinterface van de server en REST- en gRPC-API's. Webinterfaces van de community zijn aparte projecten |
| **Mobiele clients** | Tailscale voor Android en iOS | Dezelfde apps, ingesteld voor een eigen coördinatieserver |
| **Logboeken van netwerkstromen** | Beschikbaar bij abonnementen die deze functie bieden | Niet ondersteund. Gebruik server- en clientlogboeken voor diagnose |

Zie de [API-documentatie van Headscale](https://headscale.net/stable/ref/api/) en de [logboeken van netwerkstromen in Tailscale](https://tailscale.com/docs/features/logging/network-flow-logs).

### Geavanceerde functies

| Functie | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Tailscale SSH** | Ondersteund op compatibele clients | Ondersteund. Controleer het clientplatform en het SSH-beleid |
| **Taildrop en Taildrive** | Ondersteund | Ondersteund |
| **Serve en Funnel** | Privé delen met Serve en openbaar delen met Funnel | Deze versie ondersteunt geen van beide functies |
| **DERP** | Relaykaart van Tailscale met opties voor eigen relays | Standaard de relaykaart van Tailscale, met optioneel ingebouwde of eigen DERP |
| **Peer Relay** | Vereist een bereikbaar apparaat dat als relay is ingesteld | Ondersteund met compatibele clients en beleid voor relays |

______

## Prijsvergelijking (2026)

### Tailscale-prijzen

Controleer het huidige abonnement op limieten voor gebruikers en resources, beschikbare functies en facturering. Het abonnement **Personal** is gratis voor persoonlijk gebruik en vermeldt maximaal zes gebruikers, onbeperkt gebruikersapparaten en een afzonderlijk quotum voor resources met tags. Stem betaalde installaties af op het toepasselijke abonnement. [Tarieven van Tailscale](https://tailscale.com/pricing)

### Kosten van Headscale

Voor Headscale betaal je geen softwarelicentie. Reserveer budget voor **hosting, relaybandbreedte, monitoring, back-ups en personeelsuren**. Neem herstelwerk en eventuele aparte infrastructuur voor identiteit of relays mee in de vergelijking van de totale kosten.

______

## Prestatievergelijking

{{< section-alias "prestatiemetingen-in-de-praktijk-2026" "doorvoertests-peer-to-peer" "latentietests" >}}

### Latentie en doorvoersnelheid

**Directe verbindingen** voeren WireGuard-verkeer rechtstreeks tussen de apparaten via UDP. Bij dezelfde eindpunten, clientversies en netwerkomstandigheden biedt een andere coördinatieserver op zichzelf geen basis voor een snelheidsvoorspelling. De CPU van de eindpunten, de capaciteit van het netwerkpad en de netwerkomstandigheden beïnvloeden het resultaat ook. Directe paden hebben doorgaans minder vertraging en een hogere doorvoersnelheid doordat ze geen tussenstop bij een relay maken. [Verbindingstypen in Tailscale](https://tailscale.com/docs/reference/connection-types)

**Verbindingen via een relay** voeren hetzelfde eind-tot-eind versleutelde verkeer via een ander apparaat. Tailscale-clients beginnen normaal via **DERP** en proberen daarna een direct pad via UDP. Mislukt de directe verbinding, dan gebruiken ze een bereikbare, ingestelde **Peer Relay** als die beschikbaar is. Anders blijven ze DERP gebruiken. Afstand, beschikbare bandbreedte en belasting van de relay beïnvloeden de vertraging en doorvoersnelheid. Headscale gebruikt standaard de DERP-kaart van Tailscale. Je kunt ook ingebouwde of eigen relays toevoegen. Als je alle andere relays verwijdert, valt al het doorgestuurde verkeer weg zodra die ene ingebouwde DERP-server uitvalt. [DERP-configuratie in Headscale](https://headscale.net/stable/ref/derp/)

Voer `tailscale ping <peer>` uit en bekijk `tailscale status` tijdens de overdracht om je eigen netwerkpaden te vergelijken. Een eerste antwoord via DERP gevolgd door een direct antwoord wijst op een verandering van pad. Herhaal dezelfde overdracht met dezelfde eindpunten, clientversies en overdrachtsrichting. Noteer de heen-en-terugtijd en doorvoersnelheid apart voor elk bevestigd pad. Voer `tailscale netcheck` uit op beide eindpunten als het verkeer via een relay blijft lopen. [Naslag voor de Tailscale-opdrachtregel](https://tailscale.com/docs/reference/tailscale-cli)

{{< section-alias "verbruik-van-systeembronnen" >}}

### Schaalbaarheid

Headscale raadt **SQLite** aan. Ondersteuning voor PostgreSQL staat in onderhoudsmodus. Bepaal de benodigde capaciteit met een proefopstelling die het aantal knooppunten, routewijzigingen, de wisseling van apparaten en het relayverkeer weerspiegelt. [Veelgestelde vragen over Headscale](https://headscale.net/stable/about/faq/)

______

## Beveiligingsvergelijking

### Infrastructuurbeveiliging

| Aspect | Tailscale | Headscale |
| --- | --- | --- |
| **Beveiliging van de besturingsserver** | Tailscale onderhoudt de gehoste dienst | Je beveiligt zelf de host, TLS, de configuratie en de beheertoegang |
| **Verkeer tussen apparaten** | WireGuard versleutelt de verzonden gegevens van eind tot eind | Dezelfde WireGuard-versleuteling aan de clientzijde |
| **Autorisatie van knooppunten** | Tailnet Lock voegt handtekeningen van vertrouwde knooppunten toe als je de functie inschakelt | Tailnet Lock wordt niet ondersteund |

### Privacyoverwegingen

Met Headscale kies je zelf waar je de **coördinatiedatabase** opslaat. Houd ook rekening met de metadata die je identiteitsprovider, infrastructuurprovider en eventuele relays van derden verwerken. De standaard DERP-kaart verwijst clients bijvoorbeeld nog steeds naar Tailscale-relays als ze DERP nodig hebben. Deelnemende apparaten versleutelen hun verzonden gegevens van eind tot eind, zowel op directe paden als via een relay. [DERP-configuratie in Headscale](https://headscale.net/stable/ref/derp/) · [Verbindingstypen in Tailscale](https://tailscale.com/docs/reference/connection-types)

______

## Vergelijking van installatie en implementatie

### Tailscale instellen

**Benodigde tijd:** 5-10 minuten

1. **Maak een account aan** op [tailscale.com](https://tailscale.com/)
2. **Installeer de client** op elk apparaat (met één opdracht of door de app te downloaden)
3. **Meld je aan** via OAuth (Google, Microsoft, GitHub enz.)
4. **Configureer ACL's** (optioneel, dit kan ook later)
5. **Klaar!** Het netwerk werkt meteen

**Voorbeeldinstallatie (Linux):**

> **Controleer het installatiescript voordat je het uitvoert.** Download het naar een tijdelijk bestand, lees de inhoud en controleer de distributie van de host en de herkomst van het pakket. Voer na installatie `tailscale version` en `tailscale status` uit om het resultaat te controleren. Als de installatie mislukt, verwijder je het pakket met de pakketbeheerder van je distributie en herstel je de vorige pakketstatus vanuit je systeemback-up.

```bash
curl -fsSL https://tailscale.com/install.sh -o /tmp/tailscale-install.sh
less /tmp/tailscale-install.sh
sh /tmp/tailscale-install.sh
sudo tailscale up
```

### Headscale instellen

**Benodigde tijd:** 30-90 minuten (eerste keer)

1. **Richt een server in** (VPS met openbaar IP-adres, 1GB+ RAM aanbevolen)
2. **Configureer DNS** (A-record dat naar de server verwijst)
3. **Installeer Headscale** (via een pakketbeheerder of Docker)
4. **Configureer Headscale** (config.yaml met server-URL, database enz.)
5. **Stel TLS-certificaten in** (Let's Encrypt aanbevolen)
6. **Start de Headscale-dienst**
7. **Maak gebruikers aan** via de CLI: `headscale users create alice`
8. **Installeer de Tailscale-client** op elk apparaat
9. **Configureer clients** voor gebruik met je eigen coördinatieserver
10. **Registreer knooppunten** via webauthenticatie of vooraf aangemaakte authenticatiesleutels
11. **Configureer ACL's** (bestand policy.json)

**Voorbeeldinstallatie van Headscale (Ubuntu):**
```bash
# Headscale installeren
curl -fsSL https://github.com/juanfont/headscale/releases/download/v0.29.9/headscale_0.29.9_linux_amd64.deb -o headscale.deb
sudo apt install ./headscale.deb

# Headscale configureren
sudo nano /etc/headscale/config.yaml
# Stel server_url in op https://headscale.example.com

# Start de service
sudo systemctl enable --now headscale

# Maak een gebruiker aan
headscale users create myuser

# Op de clientcomputer
sudo tailscale up --login-server=https://headscale.example.com
```

Meld je een apparaat aan zonder OIDC, open dan de registratie-URL die de client toont en keur het apparaat goed op de server. [Webauthenticatie in Headscale](https://headscale.net/stable/ref/registration/#web-authentication)

**Eenvoudigste installatie:** **Tailscale** is bij de eerste installatie veel eenvoudiger.

______

## Complexiteit van het beheer

### Dagelijks beheer

| Taak | Tailscale | Headscale |
| --- | --- | --- |
| **Updates** | Tailscale werkt de gehoste besturingslaag bij. Je beheert updates van clients en apparaten | Je werkt Headscale, de host en je clients bij |
| **Back-ups** | Tailscale zorgt voor back-ups van zijn platform. Je bewaart kopieën van je tailnetbeleid en installatie-instellingen | Je maakt back-ups van de database, configuratie, beleidsregels en serversleutels |
| **Herstel** | Tailscale herstelt zijn dienst. Je herstelt de toegang via je identiteitssysteem en je apparaten en controleert routes en beleidsregels | Je herstelt de coördinatiestatus en eventueel zelf gehoste relays. Daarna controleer je de clients, routes en beleidsregels |

### Onderhoudswerk

**Tailscale.** Bewaar een kopie van het tailnetbeleid en een herstelplan voor je identiteitsprovider, eindpunten, subnetrouters en uitgangsknooppunten. Bij uitval van de coördinatiedienst bereiken actieve apparaten met gecachte status en geldige sleutels mogelijk nog bekende andere apparaten. Nieuwe registraties en beleidswijzigingen zijn afhankelijk van de coördinatiedienst. [Documentatie over tailnetbeleid](https://tailscale.com/docs/features/tailnet-policy-file) · [Gedrag van Tailscale bij uitval van de coördinatiedienst](https://tailscale.com/docs/reference/coordination-server-down) · [Beveiliging van het Tailscale-platform](https://tailscale.com/security)

**Headscale.** Stop voor een update de dienst en maak op een andere host een back-up van de database en configuratie. Neem apart opgeslagen beleidsbestanden, serversleutels en eventuele TLS- of OIDC-geheimen buiten de standaardmappen mee. Doorloop de gedocumenteerde stabiele tussenversies in volgorde, gebruik de nieuwste patch van elke versie en lees de releaseopmerkingen voor configuratiewijzigingen. Test het herstel van de databasestatus en bijbehorende configuratie voordat je op de back-up vertrouwt. Controleer na herstel de registratie, toegangsregels, routes, DNS en een verbinding via een relay. [Handleiding voor updates en back-ups van Headscale](https://headscale.net/stable/setup/upgrade/)

Beheer je Headscale zelf, oefen dan een serveruitval met de [handleiding voor back-up en herstel van Headscale](/articles/headscale-backup-restore-drill/).

**Bewaking.** Wijs iemand aan om de bereikbaarheid van het besturingsvlak, het verlopen van TLS-certificaten en mislukte back-ups te controleren. Stuur meldingen via een kanaal dat onafhankelijk is van de Headscale-server. Houd het [Headscale-eindpunt voor meetgegevens](https://headscale.net/stable/ref/debug/) privé.

______

## Aanbevelingen per gebruikssituatie

### Kies Tailscale als:

Kies **Tailscale** als je wilt dat de provider de besturingslaag beheert, als je functies zoals Tailnet Lock of Funnel nodig hebt of als je een commercieel ondersteuningscontract nodig hebt. Controleer welke functies je abonnement biedt en wijs iemand aan voor clientupdates en herstel van eindpunten.

### Kies Headscale als:

Kies **Headscale** als je de coördinatiedatabase zelf wilt hosten en iemand hebt die updates op de server installeert, toegang tot de relays onderhoudt en herstel test. Test elk benodigd clientplatform en elke benodigde functie in een proefopstelling voordat je migreert.

### Hybride aanpak: gebruik beide

Sommige organisaties gebruiken **beide oplossingen**:

1. **Tailscale voor productie** - Kritieke infrastructuur met SLA en ondersteuning
2. **Headscale voor ontwikkeling en tests** - Voordelige ontwikkelomgevingen
3. **Tailscale voor niet-technische gebruikers** - Medewerkers kunnen eenvoudig aan de slag
4. **Headscale voor technische teams** - Technici die gewend zijn zelf diensten te hosten

______

## Migratiescenario's

### Migreren van Tailscale naar Headscale

**Motivatie:** Lagere kosten, datasoevereiniteit, meer zeggenschap

**Stappen:**
1. Richt een Headscale-server in en controleer of die werkt
2. Test Headscale met een deel van de niet-kritieke apparaten
3. Exporteer ACL's uit Tailscale en pas ze aan voor Headscale
4. Zet apparaten geleidelijk over naar de Headscale-coördinatieserver
5. Werk de DNS-configuratie en subnetroutes bij
6. Zeg het Tailscale-abonnement op

**Uitdagingen:**
- Geen geautomatiseerd migratiehulpmiddel
- Alle apparaten moeten zich opnieuw authenticeren
- De ACL-syntaxis is compatibel, maar je moet de regels testen

**Tijdsinvestering:** 5-20 uur, afhankelijk van de complexiteit

### Migreren van Headscale naar Tailscale

**Motivatie:** Minder beheerwerk, bedrijfsfuncties, betere ondersteuning

**Stappen:**
1. Maak een Tailscale-account aan en configureer ACL's
2. Installeer Tailscale-clients (op hetzelfde apparaat kan de nieuwe installatie de bestaande vervangen)
3. Meld elk apparaat aan bij het beoogde gehoste tailnet. Gebruik op ondersteunde opdrachtregelinterfaces `tailscale login --login-server=https://controlplane.tailscale.com`
4. Controleer de verbindingen en toegangsregels
5. Stel de Headscale-server buiten gebruik

**Uitdagingen:**
- Alle apparaten moeten zich opnieuw authenticeren
- Sommige gebruikers hebben mogelijk Tailscale-accounts nodig (e-mail of SSO)
- Begeleiding van de overgang en communicatie met gebruikers

**Tijdsinvestering:** 2-8 uur, afhankelijk van de omvang

______

## Community en ecosysteem

### Tailscale-ecosysteem

| Bron | Beschikbaarheid |
|----------|--------------|
| **Officiële documentatie** | ✅ Uitgebreid en goed onderhouden |
| **Communityforum** | ✅ Actief forum met medewerkers van Tailscale |
| **Discord-community** | ✅ Zeer actief, medewerkers reageren op vragen |
| **GitHub Issues** | ❌ Gesloten broncode (feedback via het forum) |
| **Stack Overflow** | ✅ Actieve tag met 2,000+ vragen |
| **YouTube-handleidingen** | ✅ Officiële video's en video's van de community |
| **Integraties** | ✅ Docker, Kubernetes, Terraform, Synology, QNAP enz. |

### Headscale-ecosysteem

| Bron | Beschikbaarheid |
|----------|--------------|
| **Officiële documentatie** | ✅ Goed, de community onderhoudt de documentatie |
| **Communityforum** | ⚠️ GitHub Discussions dient als forum |
| **Discord-community** | ✅ Actieve communityserver |
| **GitHub Issues** | ✅ Open source, actief systeem voor het bijhouden van meldingen (38.9k+ sterren) |
| **Stack Overflow** | ⚠️ Kleinere community (~100 vragen) |
| **YouTube-handleidingen** | ⚠️ Video's van de community |
| **Webinterfaces** | ⚠️ Meerdere opties van de community (Headscale-UI, Headplane, ouroboros) |
| **Kubernetes-operator** | ⚠️ De community onderhoudt de operator |

**Omvang van de community (2026):**
- **Tailscale:** 100,000+ actieve leden, gesteund door een bedrijf met ruime financiering
- **Headscale:** 10,000+ actieve leden, opensourceproject

______

## Geavanceerde configuratievoorbeelden

### Headscale met Docker Compose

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

### ACL-voorbeeld voor Headscale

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

### Tailscale-client configureren voor Headscale

```bash
# Linux
sudo tailscale up \
  --login-server=https://headscale.example.com \
  --accept-routes \
  --advertise-tags=tag:server

# Met een vooraf geauthenticeerde sleutel
headscale preauthkeys create --user engineering --expiration 1h

sudo tailscale up \
  --login-server=https://headscale.example.com \
  --authkey=<YOUR_AUTH_KEY>
```

______

## Veelvoorkomende problemen oplossen

### Problemen met Tailscale

| Probleem | Oplossing |
|---------|----------|
| **Geen verbinding met de coördinatieserver** | Controleer de firewall en de internetverbinding |
| **Directe verbinding mislukt** | Controleer beide apparaten met `tailscale netcheck`. Gebruik `tailscale status` om te zien welk pad via een relay in gebruik is |
| **Hoge latentie** | Controleer of de verbinding rechtstreeks loopt en geen relay gebruikt |
| **Sleutel verlopen** | Meld je opnieuw aan of schakel het verlopen van sleutels uit in de beheerconsole |
| **ACL blokkeert verkeer** | Controleer de ACL-regels en test de configuratie |

### Problemen met Headscale

| Probleem | Oplossing |
|---------|----------|
| **Knooppunten registreren zich niet** | Controleer of de Headscale-URL bereikbaar is en controleer het TLS-certificaat |
| **DNS-naamomzetting mislukt** | Controleer of MagicDNS correct is ingesteld in config.yaml |
| **DERP-relay werkt niet** | Controleer of de STUN-poort (3478/udp) openstaat en controleer de DERP-configuratie |
| **Knooppunten zijn offline na een herstart** | Stel clients zo in dat ze opstarten met het systeem |
| **ACL-wijzigingen worden niet toegepast** | Laad Headscale opnieuw met `systemctl reload headscale` |
| **Database beschadigd** | Herstel de database en bijbehorende configuratie vanuit een gecontroleerde back-up |

### Diagnoseopdrachten

```bash
# Tailscale-diagnostiek
tailscale status
tailscale netcheck
tailscale ping <hostname>
tailscale debug derp

# Headscale-diagnostiek
headscale nodes list
headscale nodes list-routes
journalctl -u headscale -f  # Bekijk logboeken
```

______

## Aanbevolen beveiligingsmaatregelen

### Voor beide oplossingen

1. **Laat sleutels verlopen** - Vereis dat gebruikers zich regelmatig opnieuw authenticeren
2. **Pas het principe van minimale rechten toe** - Verleen via ACL's alleen de noodzakelijke toegang
3. **Geef infrastructuurknooppunten tags** - Onderscheid gebruikersapparaten van servers
4. **Schakel MFA in** - Vereis multifactorauthenticatie bij het aanmelden
5. **Controleer de logboeken** - Bekijk de audit- en diagnoselogboeken die beschikbaar zijn in je opstelling
6. **Houd clients up-to-date** - Installeer beveiligingspatches snel

### Beveiliging specifiek voor Headscale

1. **Versterk de beveiliging van het serverbesturingssysteem** - Volg de CIS-benchmarks en schakel overbodige diensten uit
2. **Gebruik Let's Encrypt** - Automatiseer het beheer van TLS-certificaten
3. **Gebruik fail2ban** - Voorkom bruteforcepogingen
4. **Maak regelmatig back-ups** - Automatiseer databaseback-ups naar een aparte locatie
5. **Installeer updates snel** - Houd Headscale-releases in de gaten voor beveiligingspatches
6. **Segmenteer het netwerk** - Isoleer de Headscale-server op een beheer-VLAN
7. **Schakel de firewall in** - Stel alleen de nodige poorten open (443, 3478/udp)

______

## Conclusie

Kies **Tailscale** voor beheerde coördinatie of **Headscale** als je zelf verantwoordelijk wilt zijn voor coördinatie en herstel. Baseer je keuze op de functies die je nodig hebt en de netwerkpaden die je apparaten gebruiken. Test één representatieve verbinding vanuit elk netwerk voordat je overstapt.

______

## Bronnen en naslagmateriaal

1. [Officiële website van Tailscale](https://tailscale.com/)
2. [Tailscale-documentatie](https://tailscale.com/kb/)
3. [Officiële documentatie van Headscale](https://headscale.net/)
4. [GitHub-repository van Headscale](https://github.com/juanfont/headscale)
5. [Officiële website van WireGuard](https://www.wireguard.com/)
6. [Tailscale-blog - Hoe Tailscale werkt](https://tailscale.com/blog/how-tailscale-works/)
7. [Zero-trustarchitectuur van NIST](https://csrc.nist.gov/publications/detail/sp/800-207/final)
8. [Technische whitepaper van WireGuard](https://www.wireguard.com/papers/wireguard.pdf)
