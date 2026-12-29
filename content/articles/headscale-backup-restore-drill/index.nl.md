---
title: "Een back-up van Headscale maken en herstellen op een vervangende host"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Maak een back-up van Headscale met SQLite, herstel die op een geïsoleerde host en test verbindingen, DNS en routes."
genre: ["Netwerkbeveiliging", "Zelf gehost"]
tags: ["Headscale", "SQLite", "calamiteitenherstel", "subnetroutering"]
cover: "/img/cover/headscale-backup-restore-drill.webp"
coverAlt: "Twee serverbehuizingen met een beveiligde databasekopie die naar de vervangende server gaat."
coverCaption: ""
---

Je Headscale-server valt uit. Maken geregistreerde apparaten opnieuw verbinding nadat je de SQLite-back-up naar een andere host hebt overgezet? Herstel de database, de configuratie en de serversleutels samen. Maak daarna de oorspronkelijke URL van de coördinatieserver beschikbaar op een geïsoleerde vervangende host en vergelijk de apparaten met de nulmeting.

Deze oefening voor het maken en terugzetten van een Headscale-back-up levert een hersteltijd, een overzicht van geslaagde controles en het resultaat van de terugkeer naar de oorspronkelijke host op. Gebruik testgegevens en vooraf geregistreerde testclients zodat de oefening buiten je productietailnet blijft.

## Bereid de hersteloefening voor

Gebruik twee Linux-hosts of virtuele machines met dezelfde Headscale-versie, een hostnaam voor de coördinatieserver die je voor de test reserveert en een vertrouwd TLS-certificaat voor die naam. Zorg dat het dienstaccount op beide hosts dezelfde gebruikers- en groeps-ID's heeft als je het numerieke eigenaarschap wilt behouden. Noteer de versie en het installatietype. De opdrachten hieronder gaan uit van een standaard Linux-pakket met systemd. Stop bij een containerinstallatie de Headscale-container en maak op de host een back-up van de gekoppelde configuratie en gegevens. [Installatievereisten voor Headscale](https://headscale.net/stable/setup/requirements/)

Plaats beide servers, de clients, de subnetrouter en de testdienst in een geïsoleerde testomgeving. Plaats de testdienst op een subnet dat de clients alleen via de router bereiken. Beperk de toegang tot externe infrastructuur. Gebruik een relayserver in de testomgeving als je netwerktopologie daarom vraagt. Registreer eerst de twee testclients en de subnetrouter bij de oorspronkelijke host. Laat hun lokale Tailscale-status tijdens de hele oefening intact.

Noteer voordat je de oorspronkelijke host stilzet voor elk knooppunt de **ID en het IP-adres op het tailnet**. Noteer ook de MagicDNS-naam van een ander knooppunt en een goedgekeurde subnetroute. Controleer of de ene client de luisterende dienst bereikt en de andere wordt geweigerd. Voer vanaf de geweigerde client via de router een aparte toegestane controle uit naar dezelfde achterliggende dienst, bijvoorbeeld een verzoek op een tweede poort. Herhaal de drie controles na het omschakelen en het terugschakelen.

## Maak een back-up van SQLite en de serveridentiteit

Houd de **bij elkaar horende back-upbestanden** samen. Zoek de paden op in de configuratie van de actieve installatie voordat je het archief maakt.

| Wat je opneemt | Wat je controleert |
|---|---|
| SQLite en de gegevensmap | Het geconfigureerde databasepad, eventuele journaalbestanden en de Noise-sleutel. Neem ook de sleutel van de ingebouwde relayserver op als die is ingeschakeld. |
| Configuratie en beleid | Neem een beleidsbestand en een eventueel bestand met extra DNS-records mee. Beleid dat in de database staat, gaat mee met SQLite. Sla bestanden waarnaar de configuratie verwijst en die buiten de standaardmappen staan apart op. |
| Afhankelijkheden van het eindpunt | Bewaar de configuratie van de omgekeerde proxy, het vertrouwde TLS-materiaal of de uitgifteprocedure en het DNS-record voor de test. Documenteer aanpassingen aan de dienst, firewallregels en wie verantwoordelijk is voor elke afhankelijkheid. |

Volg de [back-upinstructies van Headscale](https://headscale.net/stable/setup/upgrade/). Stop de dienst en kopieer beide standaardmappen. Stop ook andere processen met schrijftoegang. Als SQLite write-ahead logging gebruikt, kan een vastgelegde wijziging nog in het WAL-bestand staan. Bewaar een overgebleven WAL-bestand naast de bijbehorende database. [Write-ahead logging in SQLite](https://sqlite.org/wal.html)

Gebruik op de oorspronkelijke host een account met sudo-rechten. De volgende opdrachten maken een afgeschermde map en archiveren de standaardpaden. Neem ook het doel op als een pad in de back-up een symbolische koppeling is. De back-upopdrachten stoppen bij een fout. Treedt de fout op nadat Headscale is gestopt, onderzoek dan de oorzaak en start Headscale opnieuw op de oorspronkelijke host voordat je een nieuw moment voor de oefening kiest.

```bash
(
  set -e
  umask 077
  backup_dir=$(mktemp -d)
  printf '%s\n' "$backup_dir"
  sudo systemctl stop headscale
  sudo tar --numeric-owner -C / -cpf - etc/headscale var/lib/headscale \
    > "$backup_dir/headscale.tar"
  cd "$backup_dir"
  sha256sum headscale.tar > headscale.tar.sha256
  tar -tf headscale.tar
)
```

Vergelijk de inhoud van het archief met je inventaris. Bewaar het archief, het controlegetal en eventuele aparte afhankelijkheden buiten de host, op versleutelde opslag met beperkte toegang. Als je een controlegetal vergelijkt met een vertrouwde kopie, merk je onbedoelde wijzigingen op. Het archief bevat privésleutels en mogelijk inloggegevens. Laat Headscale op de oorspronkelijke host gestopt tijdens de omschakeling en bewaar de oorspronkelijke gegevens voor de terugkeer.

## Herstel de dienst op de vervangende host

Start de tijdmeting wanneer je de oorspronkelijke host onbeschikbaar verklaart. Tel het ophalen van het archief en de voorbereiding van de vervangende host mee als die daarna plaatsvinden. Noteer of de vervangende host al was ingericht.

1. Kopieer de back-upbestanden naar een afgeschermde map op de geïsoleerde vervangende host. Installeer dezelfde Headscale-versie. Een upgrade van Headscale kan de database migreren. Plan een versiewijziging daarom als aparte oefening. [Volgorde voor Headscale-upgrades](https://headscale.net/stable/setup/upgrade/)
2. Stop Headscale op de vervangende host. Zet de oorspronkelijke mappen `/etc/headscale` en `/var/lib/headscale` op die host apart als ze bestaan. Herstel naar lege doelmappen, zodat oude database- of journaalbestanden zich niet met de herstelde bestanden vermengen.
3. Voer de volgende opdrachten op de vervangende host uit vanuit de afgeschermde map met de back-up. Het archief wordt alleen uitgepakt als de controle van het controlegetal slaagt.

   ```bash
   sha256sum -c headscale.tar.sha256 &&
     sudo tar --numeric-owner -C / -xpf headscale.tar
   ```

4. Herstel de externe afhankelijkheden. Controleer eigenaarschap en toegang voor het dienstaccount op de vervangende host, inclusief schrijftoegang tot de SQLite-map. Controleer of de geconfigureerde sleutels en het beleid beschikbaar zijn. In de [configuratiehandleiding van Headscale](https://headscale.net/stable/ref/configuration/) lees je hoe je de instellingen voor jouw versie vindt. Kopieer de herstelde databasemap terwijl Headscale stilstaat naar een aparte, beschrijfbare locatie. Voer op die kopie `PRAGMA quick_check;` uit met het opdrachtregelprogramma van SQLite. De verwachte uitvoer is `ok`.
5. Laat het **DNS-record voor de coördinatieserver in de testomgeving** naar de vervangende host verwijzen. Gebruik dezelfde `server_url` en houd de oorspronkelijke host buiten het eindpunt. Geef DNS-antwoorden in de cache van de testomgeving de tijd om te verlopen.
6. Valideer de configuratie op de vervangende host en start Headscale. Stop en onderzoek de oorzaak als een van beide opdrachten mislukt.

   ```bash
   sudo headscale configtest &&
     sudo systemctl start headscale
   ```

7. Controleer vanaf de clients of de hostnaam van de coördinatieserver naar de vervangende host leidt en of hun systemen het TLS-certificaat vertrouwen. Bekijk vervolgens de logboeken en lijsten van knooppunten en routes op de vervangende host. De integriteitscontrole van de database en deze serveropdrachten geven een eerste beeld. De tests vanaf de clients wijzen uit of het herstelde netwerk werkt.

   ```bash
   sudo journalctl -u headscale -n 50 --no-pager
   sudo headscale nodes list
   sudo headscale nodes list-routes
   ```

## Controleer herverbindingen, DNS, routes en beleid

Gebruik beide vooraf geregistreerde clients. Herstart indien nodig hun Tailscale-daemons om nieuwe sessies af te dwingen, zonder de clients af te melden of opnieuw te registreren. Noteer welke handelingen op de clients nodig waren. Bestaand verkeer tussen knooppunten en toegepast beleid kunnen een storing van de coördinatieserver overleven omdat clients de netwerkstatus in de cache bewaren. Controleer op de vervangende host of er nieuwe coördinatiesessies zijn voordat je herverbindingen meetelt. [Gedrag van Tailscale bij uitval van de coördinatieserver](https://tailscale.com/docs/reference/coordination-server-down)

| Controle | Wat je vastlegt |
|---|---|
| **Herverbinding** | Op de vervangende host is nieuwe clientactiviteit zichtbaar. Vergelijk de oorspronkelijke knooppunt-ID's en IP-adressen. Noteer hoeveel van alle clients opnieuw verbinding maakten en of iemand opnieuw moest inloggen. |
| **DNS** | Voer vanaf een Linux-client `getent ahostsv4` uit met de volledige MagicDNS-naam van het andere knooppunt. Vergelijk het antwoord met het genoteerde IP-adres. Gebruik je gesplitste DNS of extra records, voer dan per gebruikte variant één opvraging uit. [DNS in Headscale](https://headscale.net/stable/ref/dns/) |
| **Subnetroute** | Vergelijk goedgekeurde en daadwerkelijk aangeboden prefixen met `headscale nodes list-routes`. Stuur vanaf de toegestane client een verzoek naar de toepassing achter de router en controleer de inhoud van het antwoord. Linux-clients moeten routeacceptatie hebben ingeschakeld. [Subnetroutes in Headscale](https://headscale.net/stable/ref/routes/) |
| **Toegangsbeleid** | Maak vanaf elke client een nieuwe verbinding met dezelfde luisterende dienst. Het toegestane verzoek moet slagen en het geblokkeerde verzoek moet binnen de gekozen tijdslimiet mislukken. Verifieer de route voor de client zonder toegang en voer een afzonderlijke toegestane controle uit voordat je de mislukking aan het beleid toeschrijft. [Toegangsbeleid in Headscale](https://headscale.net/stable/ref/policy/) |

Gebruik om de dienst te controleren een test-URL achter de router met een bekend antwoord. Vervang het voorbeeldadres en de poort door de waarden uit je testomgeving. Voer de opdracht vanaf elke client uit en noteer het resultaat. Alleen een tijdsoverschrijding zegt niets over de oorzaak.

```bash
curl --fail --silent --show-error --max-time 5 http://192.0.2.10:8080/health
```

Stop de tijdmeting nadat alle vereiste controles zijn geslaagd. Noteer het tijdstip van het archief en de laatste bekende wijziging op de oorspronkelijke host. Bekijk wat er na de momentopname is gebeurd, met name verwijderde knooppunten, nieuwe registraties, goedgekeurde routes, beleidswijzigingen en sleutelrotaties. Voer de nodige correcties uit voordat je een herstelde productiedienst bereikbaar maakt.

## Schakel terug naar de oorspronkelijke host

Start een aparte tijdmeting wanneer je besluit terug te schakelen. Stop de vervangende host en verwijder die uit het testeindpunt. Laat het DNS-record of het proxydoel weer naar de oorspronkelijke host verwijzen en start de oorspronkelijke dienst met de bewaarde gegevens. Wacht tot DNS-antwoorden voor het eindpunt uit de cache zijn verlopen. Controleer of er nieuwe coördinatiesessies zijn op de oorspronkelijke instantie. Herhaal de tests van DNS, routes en beleid voordat je de tijdmeting stopt.

Als de oorspronkelijke host verloren is gegaan, werkt de dienst niet weer zodra je het DNS-record naar die host terugzet. Gebruik een andere schone host met de opgeslagen back-upbestanden en bijpassende software. Als de vervangende host na de omschakeling wijzigingen heeft aangenomen, verwerk die dan voordat je terugschakelt. Laat tijdens de overdracht slechts één server het coördinatie-eindpunt bedienen.

## Leg het resultaat van de oefening vast

Op 29 december 2026 voerde ik de oefening uit met Headscale v0.29.9, SQLite en Tailscale v1.106.6. Voor de oorspronkelijke en de vervangende instantie gebruikte ik aparte netwerknaamruimten en gegevensmappen in één offline Linux-VM. Met een verplaatsbaar IP-adres bleef de HTTP-URL van de coördinatieserver gelijk. Ik herstartte Tailscale op de geregistreerde knooppunten met behoud van hun lokale status.

| Controle | Waargenomen resultaat |
|---|---|
| Herverbindingen | In beide richtingen maakten 3 van de 3 knooppunten opnieuw verbinding. Beide clients en de subnetrouter behielden hun knooppunt-ID’s en IP-adressen op het tailnet zonder opnieuw in te loggen. |
| MagicDNS | Beide clients zetten na het herstel en na het terugschakelen de volledige MagicDNS-naam van de router om naar het oorspronkelijke IP-adres op het tailnet. |
| Subnetroute | Het herstelde prefix bleef goedgekeurd en actief. De toegestane client bereikte de toepassing achter de router na beide omschakelingen. |
| Toegangsbeleid | Bij de geweigerde client verliep de verbinding naar de afgeschermde poort door tijdsoverschrijding. Na beide omschakelingen bereikte die client wel een toegestane poort op dezelfde achterliggende dienst. |
| Hersteltijd | **36,01 seconden** vanaf het uitroepen van de storing tot alle controles op de vervangende instantie slaagden. Ook het controlegetal van het archief en de SQLite-integriteit zijn met succes gecontroleerd. |
| Resultaat van het terugschakelen | **72,12 seconden** om terug te keren naar de oorspronkelijke instantie en dezelfde controles te doorlopen. |

De tijden komen uit één volledige uitvoering met een vooraf ingerichte vervangende instantie en een lokaal archief. Een kortere tijdslimiet brak een eerdere uitvoering af tijdens de controles van TCP-verkeer via de route. De testomgeving stuurde DNS-vragen rechtstreeks naar MagicDNS. Integratie met de DNS-resolver van de host, DNS-wijzigingen voor het eindpunt, TLS en doorsturen via relayservers vereisen aparte controles.

Bewaar de herstel- en terugschakeltijd samen met de back-upinventaris en de testresultaten. Voer tijdens de volgende oefening dezelfde controles uit om tijden te vergelijken en gaten in de controles op te sporen. Wil je bepalen wie het best het beheer van de coördinatielaag op zich neemt, lees dan de [vergelijking van Tailscale en Headscale](/articles/tailscale-vs-headscale-comparison-guide/).
