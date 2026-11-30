---
title: "SSH-gids: Veilige toegang op afstand, sleutels en bestandsoverdracht"
date: 2023-06-14
lastmod: 2026-11-29
toc: true
draft: false
description: "Lees wat SSH doet, hoe je sleutels maakt, host-sleutels controleert, bestanden overdraagt en client- en serverinstellingen beheert."
tags: ["SSH", "Secure Shell", "toegang op afstand", "beheer op afstand", "versleuteling", "authenticatie", "gegevensintegriteit", "portabiliteit", "bestandsoverdracht", "SCP", "SFTP", "SSH-sleutels", "Ed25519", "SSH-configuratie", "bekende hosts", "netwerkprotocol", "opdrachtuitvoering op afstand", "OpenSSH", "tweestapsverificatie", "cryptografie met publieke sleutels", "IP-adres", "domeinnaam", "terminal", "opdrachtprompt", "beveiliging", "systeembeheerders", "ontwikkelaars", "authenticatiemethoden", "tunneling"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_securely_connecting.webp"
coverAlt: "Een illustratie van iemand die via SSH veilig verbinding maakt met een server."
coverCaption: ""
---

**Wat is SSH en hoe gebruik je het?**

**SSH** (Secure Shell) is een netwerkprotocol voor versleuteld inloggen op afstand, het uitvoeren van opdrachten, port forwarding en bestandsoverdracht. Een SSH-client verbindt via een niet-vertrouwd netwerk met een SSH-server. De server bewijst zijn identiteit met een host-sleutel. Daarna meldt de gebruiker zich aan met een wachtwoord, publieke sleutel of andere ingestelde methode.

De [OpenBSD-handleiding voor `ssh(1)`](https://man.openbsd.org/ssh) beschrijft de client als een hulpmiddel voor veilige, versleutelde communicatie tussen niet-vertrouwde hosts. Deze gids behandelt **OpenSSH**, de implementatie op veel Linux-, macOS-, BSD- en Windows-systemen.

{{< youtube id="Atbl7D_yPug" enable="true" >}}

**Niveau:** Beginner. **Tijd:** 15 minuten.

## Belangrijkste punten

- SSH controleert de host-sleutel van de server voordat de gebruiker zich aanmeldt.
- Een Ed25519-sleutel met wachtwoordzin is het aanbevolen startpunt voor nieuwe gebruikers.
- Gebruik `ssh` voor opdrachten op afstand, `scp` voor bestandsoverdracht en `sftp` voor interactieve overdracht.
- Test een nieuwe sleutel in een aparte sessie voordat je wachtwoordauthenticatie uitschakelt.

## Voor je begint

- Installeer een OpenSSH-client op je lokale computer.
- Verzamel de hostnaam of het IP-adres van de server, de accountnaam, de SSH-poort en een goedgekeurde aanmeldmethode.
- Vraag de host-sleutelvingerafdruk op via een vertrouwde console, beheerregistratie of andere onafhankelijke bron.
- Houd een bestaande aanmelding met wachtwoord of lokale consolesessie beschikbaar wanneer je een publieke sleutel installeert of serverinstellingen wijzigt.

De shell-opdrachten in deze gids gebruiken POSIX-syntaxis op Linux, macOS, BSD of een vergelijkbare omgeving. Windows OpenSSH-gebruikers passen bestandspaden en rechtenopdrachten aan voor PowerShell of WSL. Voer clientopdrachten uit op je lokale computer. Voer serveropdrachten, waaronder `sshd -t`, uit op de SSH-server met toegang tot de configuratie en host-sleutels.

## SSH in één oogopslag

| Taak | Hulpmiddel | Resultaat |
|------|------------|-----------|
| **Aanmelden op afstand** | `ssh` | Een shell openen of een opdracht uitvoeren op een externe host |
| **Sleutel maken** | `ssh-keygen` | Een privésleutel en bijbehorende publieke sleutel maken |
| **Bestanden kopiëren** | `scp` | Bestanden via een SSH-verbinding kopiëren |
| **Interactieve overdracht** | `sftp` | Bestanden bekijken en overdragen via SFTP |
| **Clientinstellingen** | `~/.ssh/config` | Verbindingsopties per host opslaan |
| **Serverinstellingen** | `/etc/ssh/sshd_config` | De OpenSSH-daemon configureren |

*Het versleutelde kanaal beschermt het transport. Controleer ook de bestemming, beperk sleutels en beoordeel iedere opdracht op afstand.*

## Voordelen van SSH

SSH scheidt **hostauthenticatie** van **gebruikersauthenticatie**. De client controleert de host-sleutel van de server, de cryptografische identiteit van die server. De server controleert daarna het wachtwoord, de publieke sleutel of een andere toegestane methode van de gebruiker.

1. **Beveiliging**: SSH versleutelt de sessie tussen client en server. Zo worden inloggegevens, opdrachten en ontvangen gegevens beschermd tijdens transport over een niet-vertrouwd netwerk.

2. **Authenticatie**: SSH ondersteunt wachtwoorden, publieke sleutels, keyboard-interactive en andere door de server goedgekeurde methoden. Bij authenticatie met publieke sleutels blijft de privésleutel op de client en bewijst die bij het aanmelden dat de gebruiker de sleutel bezit.

3. **Gegevensintegriteit**: Het SSH-transport beschermt berichten tegen onopgemerkte wijzigingen. Een geldige versleutelde sessie vereist nog steeds een juiste controle van de host-sleutel.

4. **Portabiliteit**: OpenSSH-clients en -servers zijn beschikbaar voor Linux, macOS, BSD en Windows. Dezelfde basisworkflow met `ssh`, `scp` en `sftp` werkt op die platforms.

5. **Flexibiliteit**: SSH ondersteunt opdrachten op afstand, bestandsoverdracht, port forwarding en andere verbindingsfuncties. Gebruik elke functie alleen voor een goedgekeurd doel en een gecontroleerde bestemming.

| Authenticatiemethode | Sterk punt | Operationele afweging |
|----------------------|------------|----------------------|
| **Wachtwoord** | Bekend en eenvoudig in te voeren | Kwetsbaar voor raden en hergebruik van inloggegevens |
| **Publieke sleutel** | De privésleutel blijft op de client | Vereist beheer van de sleutelcyclus en herstel |
| **Publieke sleutel met wachtwoordzin** | Beschermt extra wanneer iemand het sleutelbestand kopieert | Vereist invoer van de wachtwoordzin of een SSH-agent |
| **Keyboard-interactive of meervoudige verificatie (MFA)** | Voegt een door de server beheerde controle toe | Vereist ondersteuning van server en client |

***Een gebruikerssleutel met wachtwoordzin is de standaardkeuze voor interactief beheer.***

## SSH gebruiken

### SSH-sleutels maken

Maak vóór authenticatie met publieke sleutels een SSH-sleutelpaar. Het paar bestaat uit een **publieke sleutel** voor het externe account en een **privésleutel** voor de lokale client. Plaats de publieke sleutel in `~/.ssh/authorized_keys` van het externe account. Bewaar de privésleutel op de client en bescherm die met een wachtwoordzin.

1. Installeer **OpenSSH** op je lokale computer als het ontbreekt. Raadpleeg de officiële documentatie voor je besturingssysteem.

2. Open een terminal of opdrachtprompt en voer deze oorspronkelijke RSA-opdracht uit:

```shell

ssh-keygen -t rsa -b 4096

```

Gebruik voor een nieuwe gebruikerssleutel **Ed25519** op systemen met actuele OpenSSH-ondersteuning:

```shell
ssh-keygen -t ed25519 -C "reader@example.com"
```

De actuele OpenBSD-handleiding vermeldt Ed25519 als standaardtype wanneer `ssh-keygen` geen optie `-t` krijgt. De oorspronkelijke RSA-opdracht blijft bruikbaar voor oudere systemen of compatibiliteit. De vlag `-b` bepaalt de RSA-sleutelgrootte. Ed25519 heeft een vaste sleutelgrootte.

3. Voer een bestandsnaam en een sterk wachtwoordzin in wanneer daarom wordt gevraagd. Druk alleen op Enter voor de standaardbestandsnaam als die sleutel voor het bedoelde account wordt gebruikt. Een lege wachtwoordzin beschermt een gekopieerde privésleutel niet in rust.

4. Het sleutelpaar wordt gemaakt. De publieke sleutel eindigt op `.pub`. De privésleutel heeft geen extensie en moet geheim blijven.

Installeer de publieke sleutel via een bestaande aanmelding met wachtwoord of een lokale consolesessie. Voer op een systeem met `ssh-copy-id` uit:

```shell
ssh-copy-id -i ~/.ssh/id_ed25519.pub username@remote_server_ip
```

Gebruik `~/.ssh/id_ed25519.pub` bij de Ed25519-opdracht. De behouden RSA-opdracht maakt `~/.ssh/id_rsa.pub`. Gebruik dat RSA-pad dus bij installatie van een RSA-sleutel. Voer dit op de client uit via een bestaande aanmelding met wachtwoord als `ssh-copy-id` ontbreekt:

```shell
cat ~/.ssh/id_ed25519.pub | ssh username@remote_server_ip 'umask 077 && mkdir -p ~/.ssh && cat >> ~/.ssh/authorized_keys'
```

De opdracht maakt een afgeschermde externe map `.ssh` en voegt één regel met een publieke sleutel toe. Controleer of `~/.ssh/authorized_keys` op de server de bedoelde sleutel bevat. Dit bestand bevat alle publieke sleutels die mogen aanmelden. Als alleen een lokale console beschikbaar is, voeg de sleutelregel daar toe en stel daarna de rechten van `~/.ssh` in op `700` en die van `authorized_keys` op `600`.

Vervang ieder later pad `id_ed25519` door `id_rsa` als je het RSA-voorbeeld koos.

Open een nieuwe terminal en test de sleutel voordat je serverinstellingen voor authenticatie wijzigt:

```shell
ssh -o PreferredAuthentications=publickey -o PasswordAuthentication=no -i ~/.ssh/id_ed25519 username@remote_server_ip
```

Controleer of de nieuwe sessie het bedoelde account opent. Houd de bestaande sessie beschikbaar voor herstel als de test mislukt.

Controleer een publieke-sleutelvingerafdruk voordat je de sleutel installeert of controleert:

```shell
ssh-keygen -l -f ~/.ssh/id_ed25519.pub
```

*Plak nooit een privésleutel in een ticket, chat, shellgeschiedenis of externe opdracht. Vervang een sleutel na vermoede openbaarmaking en verwijder de bijbehorende publieke sleutel uit alle toegestane accounts.*

### Verbinding maken met een externe server

Volg deze stappen om via SSH verbinding te maken met een externe server:

1. Zoek het **IP-adres** of de domeinnaam van de server op.

2. Open een terminal of opdrachtprompt en start de SSH-verbinding met:

```shell
ssh username@remote_server_ip
```

Vervang `username` door je gebruikersnaam op de server en `remote_server_ip` door het echte IP-adres of de domeinnaam.

3. Bij de eerste verbinding toont SSH een waarschuwing over de host-sleutel. Vergelijk de vingerafdruk met een vertrouwde console, beheerregistratie of andere onafhankelijke bron voordat je de sleutel accepteert. De client bewaart geaccepteerde host-sleutels in `~/.ssh/known_hosts`.

4. Voer het wachtwoord van je account of de wachtwoordzin van de gekozen privésleutel in. Selecteer een benoemde sleutel met optie `-i`:

```shell
ssh -i ~/.ssh/id_ed25519 username@remote_server_ip
```

5. Bij succesvolle authenticatie opent SSH de externe shell. Onderzoek een gewijzigde host-sleutel voordat je opnieuw aanmeldt. Omzeil host-sleutelcontrole niet om een waarschuwing te verbergen.

Bekijk de vingerafdrukken die al voor bekende hosts zijn opgeslagen met:

```shell
ssh-keygen -l -f ~/.ssh/known_hosts
```

### Bestanden overdragen met SSH

SSH ondersteunt ook veilige bestandsoverdracht. **SCP** kopieert bestanden via een SSH-verbinding. **SFTP** biedt een interactieve sessie voor bestandsoverdracht.

1. Open een terminal of opdrachtprompt op je lokale computer.

2. Kopieer een bestand van je lokale computer naar de server met:

```shell

scp /path/to/local/file username@remote_server_ip:/path/to/remote/location

```

Vervang `/path/to/local/file` door het pad en de bestandsnaam op je lokale computer. Vervang ook `username@remote_server_ip:/path/to/remote/location` door de juiste gebruikersnaam, server en externe locatie.

Selecteer een benoemde privésleutel met `-i` als de clientconfiguratie niet de bedoelde sleutel kiest:

```shell
scp -i ~/.ssh/id_ed25519 /path/to/local/file username@remote_server_ip:/path/to/remote/location
```

3. De eerste verbinding toont vaak een waarschuwing over de echtheid van de host. Controleer de servervingerafdruk voordat je doorgaat.

4. Voer zo nodig het accountwachtwoord of de wachtwoordzin van de privésleutel in. Het bestand wordt via de SSH-verbinding gekopieerd.

Gebruik voor een interactieve sessie met het SSH File Transfer Protocol (SFTP):

```shell
sftp username@remote_server_ip
```

Sinds OpenSSH 9.0 gebruikt `scp` standaard SFTP voor overdrachten. Met optie `-O` kies je het oudere SCP-protocol voor compatibiliteit met een server of bestandsnaam die dat vereist. Gebruik de standaardmodus, tenzij een gedocumenteerde compatibiliteitsreden `-O` nodig maakt.

### SSH configureren

SSH-configuratiebestanden passen client- en servergedrag aan. Het belangrijkste serverbestand is meestal `/etc/ssh/sshd_config`. Het clientbestand per gebruiker is `~/.ssh/config`.

Maak een clientalias zodat herhaalde verbindingen dezelfde gecontroleerde instellingen gebruiken:

```sshconfig
Host lab-server
    HostName remote_server_ip
    User username
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

Verbind met de alias:

```shell
ssh lab-server
```

`IdentityFile` selecteert de sleutel. `IdentitiesOnly yes` beperkt de aangeboden authenticatiesleutels tot de geconfigureerde identiteiten. Bescherm de configuratiemap en het bestand van de client:

```shell
chmod 700 ~/.ssh
chmod 600 ~/.ssh/config
```

De OpenSSH-daemon leest publieke sleutels standaard uit `~/.ssh/authorized_keys`. Test op de server de syntaxis en beschikbaarheid van host-sleutels voordat je een wijziging toepast:

```shell
sshd -t
```

Voer deze controle uit op de server, met de rechten die nodig zijn om configuratie en host-sleutels te lezen. De controle test niet de toegestane sleutel van een gebruiker en bewijst niet dat aanmelden met een publieke sleutel werkt. Houd een bestaande sessie open wanneer je een nieuwe sleutel test. Stel `PasswordAuthentication no` pas in nadat een aparte aanmelding met publieke sleutel slaagt en er een herstelmogelijkheid bestaat.

| Configuratiegebied | Bestand of optie | Controlepunt |
|--------------------|------------------|--------------|
| **Clientalias** | `~/.ssh/config` | Verwijst de alias naar de bedoelde host en gebruiker? |
| **Clientidentiteit** | `IdentityFile` | Hoort de sleutel bij het bedoelde account? |
| **Identiteitsselectie** | `IdentitiesOnly` | Biedt de client alleen de gecontroleerde sleutel aan? |
| **Servertoestemming** | `~/.ssh/authorized_keys` | Heeft iedere sleutel een eigenaar en verwijderplan? |
| **Wachtwoordfallback** | `PasswordAuthentication` | Bestaat er een geteste herstelroute vóór de wijziging? |

## SSH-problemen oplossen

Begin met de geëvalueerde clientconfiguratie en uitgebreide uitvoer. Deze controles tonen verkeerde aliassen, gebruikers, sleutels en paden naar host-sleutelbestanden zonder serverinstellingen te wijzigen:

```shell
ssh -G lab-server
ssh -vvv lab-server
```

Controleer bij mislukte sleutelautenticatie het volgende in deze volgorde:

- **Hostidentiteit**: Vergelijk de getoonde vingerafdruk met een vertrouwde registratie.
- **Sleutelpaar**: Vergelijk de vingerafdruk van de lokale publieke sleutel met de sleutel die voor het externe account is geïnstalleerd.
- **Bestandsrechten**: Houd `~/.ssh` privé en bescherm `config`, privésleutels en `authorized_keys` tegen andere gebruikers.
- **Clientselectie**: Controleer `IdentityFile` en `IdentitiesOnly` in de geëvalueerde configuratie.
- **Serversyntaxis**: Voer `sshd -t` uit voordat je een gewijzigde serverconfiguratie herlaadt.
- **Herstelmogelijkheid**: Houd een aparte beheersessie open totdat een nieuwe aanmelding slaagt.

Scheid bij een verbindingsfout de netwerkcontrole van de authenticatiecontrole:

- **Naamomzetting**: Test de hostnaam met de DNS-hulpmiddelen van het besturingssysteem. Test het server-IP-adres alleen nadat je het via een vertrouwde bron hebt bevestigd.
- **Poort en firewall**: Gebruik de ingestelde SSH-poort. Controleer of de serverfirewall het clientnetwerk toestaat.
- **Verbinding geweigerd**: Controleer of de SSH-daemon draait en op het verwachte adres en de poort luistert.
- **Verbinding verlopen**: Controleer routering, beveiligingsgroepen, hostfirewalls en VPN-toegang voordat je sleutels wijzigt.
- **Serverlogboeken**: Bekijk de SSH-daemonlogboeken op de server voor de geweigerde gebruikersnaam, sleutel of beleidsregel.
- **Rechten van externe sleutel**: Controleer of het account eigenaar is van `~/.ssh`, `authorized_keys` beperkte rechten heeft en de bovenliggende homemap SSH toegang tot het pad geeft.

## Conclusie

SSH is een veilig protocol voor toegang op afstand en beheer van servers en computers. Versleuteling, host-sleutelcontrole, authenticatiemethoden en bestandsoverdracht ondersteunen beheerders, ontwikkelaars en andere bevoegde gebruikers.

Begin met een sleutel met wachtwoordzin, controleer de servervingerafdruk, gebruik een clientalias per host en houd een herstelsessie open tijdens serverwijzigingen. Zo krijg je een herhaalbare SSH-werkwijze zonder versleuteling als vervanging voor toegangsbeheer te zien.

Lees als volgende stap de [Linux-hardeninggids](/articles/dos-and-donts-for-hardening-linux/) voor controles op hostniveau. Bekijk voor herhaalbaar beheer [Ansible voor beginners](/articles/ansible-for-beginners/) en de SSH-verbindingsworkflow.

______

## Volgende stappen

- Vervang voorbeeldhosts, gebruikersnamen en paden door waarden die voor je omgeving zijn gecontroleerd.
- Leg host-sleutelvingerafdrukken en sleuteleigenaarschap vast in je beheerregistratie.
- Test een tweede beheerdersaanmelding voordat je wachtwoord- of firewallinstellingen wijzigt.
- Neem controle van de SSH-configuratie op in je systeemhardening en automatisering.

## Bronnen

- [SSH op Wikipedia](https://en.wikipedia.org/wiki/Secure_Shell)
- [SCP-documentatie](https://man.openbsd.org/scp)
- [Documentatie van het SSH-configuratiebestand](https://man.openbsd.org/sshd_config)
- [OpenSSH-handleiding voor `ssh-keygen(1)`](https://man.openbsd.org/ssh-keygen)
- [OpenSSH-handleiding voor `ssh(1)`](https://man.openbsd.org/ssh)
- [OpenSSH-handleiding voor `ssh_config(5)`](https://man.openbsd.org/ssh_config)
- [OpenSSH-handleiding voor `sshd(8)`](https://man.openbsd.org/sshd)
- [OpenSSH-uitgavenotities](https://www.openssh.org/releasenotes.html)
