---
title: "SSH-Leitfaden: Sicherer Fernzugriff, Schlüssel und Dateiübertragung"
date: 2023-06-14
lastmod: 2026-11-29
toc: true
draft: false
description: "Erfahre, was SSH leistet, wie du Schlüssel erstellst, Hostschlüssel prüfst, Dateien überträgst und Client- sowie Servereinstellungen verwaltest."
tags: ["SSH", "Secure Shell", "Fernzugriff", "Fernverwaltung", "Verschlüsselung", "Authentifizierung", "Datenintegrität", "Portabilität", "Dateiübertragung", "SCP", "SFTP", "SSH-Schlüssel", "Ed25519", "SSH-Konfiguration", "bekannte Hosts", "Netzwerkprotokoll", "Remote-Befehle", "OpenSSH", "Zwei-Faktor-Authentifizierung", "Kryptografie mit öffentlichen Schlüsseln", "IP-Adresse", "Domainname", "Terminal", "Eingabeaufforderung", "Sicherheit", "Systemadministratoren", "Entwickler", "Authentifizierungsmethoden", "Tunneling"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_securely_connecting.webp"
coverAlt: "Eine Illustration zeigt eine Person, die sich mit SSH sicher mit einem Server verbindet."
coverCaption: ""
---

**Was ist SSH und wie verwendest du es?**

**SSH** (Secure Shell) ist ein Netzwerkprotokoll für verschlüsselte Remote-Anmeldungen, Befehlsausführung, Portweiterleitung und Dateiübertragung. Ein SSH-Client verbindet sich über ein nicht vertrauenswürdiges Netzwerk mit einem SSH-Server. Der Server weist seine Identität mit einem Hostschlüssel nach. Danach authentifiziert sich der Benutzer mit einem Passwort, einem öffentlichen Schlüssel oder einer anderen konfigurierten Methode.

Das [OpenBSD-Handbuch zu `ssh(1)`](https://man.openbsd.org/ssh) beschreibt den Client als Werkzeug für sichere, verschlüsselte Kommunikation zwischen nicht vertrauenswürdigen Hosts. Dieser Leitfaden behandelt **OpenSSH**, die Implementierung auf vielen Linux-, macOS-, BSD- und Windows-Systemen.

{{< youtube id="Atbl7D_yPug" enable="true" >}}

**Niveau:** Anfänger. **Zeit:** 15 Minuten.

## Die wichtigsten Punkte

- SSH prüft den Hostschlüssel des Servers vor der Benutzerauthentifizierung.
- Ein passwortgeschützter Ed25519-Schlüssel ist der empfohlene Einstieg für neue Benutzer.
- Verwende `ssh` für Remote-Befehle, `scp` zum Kopieren von Dateien und `sftp` für interaktive Übertragungen.
- Teste einen neuen Schlüssel in einer separaten Sitzung, bevor du die Passwortauthentifizierung deaktivierst.

## Vor dem Start

- Installiere einen OpenSSH-Client auf deinem lokalen Computer.
- Halte den Hostnamen oder die IP-Adresse des Servers, den Kontonamen, den SSH-Port und eine zugelassene Authentifizierungsmethode bereit.
- Beschaffe den Fingerabdruck des Server-Hostschlüssels über eine vertrauenswürdige Konsole, einen Administratornachweis oder eine andere unabhängige Quelle.
- Halte beim Installieren eines öffentlichen Schlüssels oder Ändern der Servereinstellungen eine bestehende Passwortanmeldung oder lokale Konsolensitzung offen.

Die Shell-Befehle in diesem Leitfaden verwenden POSIX-Syntax unter Linux, macOS, BSD oder einer kompatiblen Umgebung. Windows-OpenSSH-Benutzer müssen Dateipfade und Berechtigungsbefehle für PowerShell oder WSL anpassen. Führe Client-Befehle auf deinem lokalen Computer aus. Führe Server-Befehle, einschließlich `sshd -t`, auf dem SSH-Server mit Zugriff auf Konfiguration und Hostschlüssel aus.

## SSH auf einen Blick

| Aufgabe | Werkzeug | Ergebnis |
|---------|-----------|----------|
| **Remote-Anmeldung** | `ssh` | Eine Shell öffnen oder einen Befehl auf einem Remote-Host ausführen |
| **Schlüssel erstellen** | `ssh-keygen` | Einen privaten Schlüssel und den passenden öffentlichen Schlüssel erstellen |
| **Dateien kopieren** | `scp` | Dateien über eine SSH-Verbindung kopieren |
| **Interaktive Übertragung** | `sftp` | Dateien über SFTP durchsuchen und übertragen |
| **Client-Einstellungen** | `~/.ssh/config` | Verbindungsoptionen je Host speichern |
| **Server-Einstellungen** | `/etc/ssh/sshd_config` | Den OpenSSH-Daemon konfigurieren |

*Der verschlüsselte Kanal schützt die Übertragung. Prüfe trotzdem das Ziel, begrenze Schlüssel und kontrolliere jeden Remote-Befehl.*

## Vorteile von SSH

SSH trennt **Host-Authentifizierung** von **Benutzerauthentifizierung**. Der Client prüft den Hostschlüssel des Servers, seine kryptografische Identität. Anschließend prüft der Server das Passwort, den öffentlichen Schlüssel oder eine andere erlaubte Methode des Benutzers.

1. **Sicherheit**: SSH verschlüsselt die Sitzung zwischen Client und Server. Die Verschlüsselung schützt Anmeldedaten, Befehle und zurückgesendete Daten auf dem Weg durch ein nicht vertrauenswürdiges Netzwerk.

2. **Authentifizierung**: SSH unterstützt Passwörter, öffentliche Schlüssel, keyboard-interactive und weitere vom Server zugelassene Methoden. Bei der Authentifizierung mit öffentlichen Schlüsseln bleibt der private Schlüssel auf dem Client. Dieser weist bei der Anmeldung nach, dass der Benutzer den Schlüssel besitzt.

3. **Datenintegrität**: Der SSH-Transport schützt Nachrichten vor unbemerkten Änderungen. Auch eine gültige verschlüsselte Sitzung setzt eine korrekte Hostschlüsselprüfung voraus.

4. **Portabilität**: OpenSSH-Clients und -Server gibt es für Linux, macOS, BSD und Windows. Derselbe grundlegende Ablauf mit `ssh`, `scp` und `sftp` funktioniert auf diesen Plattformen.

5. **Flexibilität**: SSH unterstützt Remote-Befehle, Dateiübertragungen, Portweiterleitung und weitere Verbindungsfunktionen. Nutze jede Funktion nur für einen genehmigten Zweck und ein geprüftes Ziel.

| Authentifizierungsart | Stärke | Betrieblicher Kompromiss |
|-----------------------|---------|--------------------------|
| **Passwort** | Bekannt und einfach einzurichten | Anfällig für Erraten und wiederverwendete Zugangsdaten |
| **Öffentlicher Schlüssel** | Der private Schlüssel bleibt auf dem Client | Erfordert Planung für Schlüsselverwaltung und Wiederherstellung |
| **Öffentlicher Schlüssel mit Passphrase** | Zusätzlicher Schutz, falls jemand die private Schlüsseldatei kopiert | Erfordert die Passphrase oder einen SSH-Agenten |
| **Keyboard-interactive oder Multi-Faktor-Authentifizierung (MFA)** | Ergänzt eine vom Server gesteuerte Abfrage | Server und Client müssen die Methode unterstützen |

***Ein passwortgeschützter Benutzerschlüssel ist die Standardwahl für die interaktive Verwaltung.***

## SSH verwenden

### SSH-Schlüssel erstellen

Erstelle vor der Authentifizierung mit öffentlichen Schlüsseln ein SSH-Schlüsselpaar. Es umfasst einen **öffentlichen Schlüssel** für das Remote-Konto und einen **privaten Schlüssel** für den lokalen Client. Lege den öffentlichen Schlüssel in `~/.ssh/authorized_keys` des Remote-Kontos ab. Bewahre den privaten Schlüssel auf dem Client auf und schütze ihn mit einer Passphrase.

1. Installiere **OpenSSH** auf deinem lokalen Computer, falls es fehlt. Nutze die offizielle Dokumentation für das Betriebssystem.

2. Öffne ein Terminal oder eine Eingabeaufforderung und führe das ursprüngliche RSA-Beispiel aus:

```shell

ssh-keygen -t rsa -b 4096

```

Für einen neuen Benutzerschlüssel verwende **Ed25519** auf Systemen mit aktueller OpenSSH-Unterstützung:

```shell
ssh-keygen -t ed25519 -C "reader@example.com"
```

Das aktuelle OpenBSD-Handbuch nennt Ed25519 als Standardtyp, wenn `ssh-keygen` keine Option `-t` erhält. Der ursprüngliche RSA-Befehl ist weiterhin für ältere Systeme oder Kompatibilitätsanforderungen geeignet. Das Flag `-b` bestimmt die RSA-Schlüsselgröße. Ed25519 hat eine feste Schlüsselgröße.

3. Gib bei Aufforderung einen Dateinamen und eine sichere Passphrase ein. Drücke nur dann Enter für den Standarddateinamen, wenn der Schlüssel für das vorgesehene Konto verwendet wird. Eine leere Passphrase schützt eine kopierte private Schlüsseldatei nicht im Ruhezustand.

4. Das Schlüsselpaar wird erstellt. Der öffentliche Schlüssel endet auf `.pub`. Der private Schlüssel hat keine Dateiendung und muss geheim bleiben.

Installiere den öffentlichen Schlüssel über eine bestehende Passwortanmeldung oder lokale Konsolensitzung. Auf einem System mit `ssh-copy-id` lautet der Befehl:

```shell
ssh-copy-id -i ~/.ssh/id_ed25519.pub username@remote_server_ip
```

Verwende beim Ed25519-Befehl `~/.ssh/id_ed25519.pub`. Der beibehaltene RSA-Befehl erstellt `~/.ssh/id_rsa.pub`; verwende daher diesen Pfad beim Installieren eines RSA-Schlüssels. Falls `ssh-copy-id` fehlt, führe auf dem Client über eine bestehende Passwortanmeldung aus:

```shell
cat ~/.ssh/id_ed25519.pub | ssh username@remote_server_ip 'umask 077 && mkdir -p ~/.ssh && cat >> ~/.ssh/authorized_keys'
```

Der Befehl erstellt ein geschütztes Remote-Verzeichnis `.ssh` und fügt eine Zeile mit dem öffentlichen Schlüssel an. Prüfe, ob `~/.ssh/authorized_keys` auf dem Server den vorgesehenen Schlüssel enthält. Die Datei listet öffentliche Schlüssel auf, die sich anmelden dürfen. Ist eine lokale Konsole der einzige Zugangsweg, füge dort dieselbe Schlüsselzeile ein. Setze danach den Modus von `~/.ssh` auf `700` und den von `authorized_keys` auf `600`.

Wenn du das RSA-Beispiel gewählt hast, ersetze alle späteren Pfade `id_ed25519` durch `id_rsa`.

Öffne ein neues Terminal und teste den Schlüssel, bevor du die Authentifizierungseinstellungen des Servers änderst:

```shell
ssh -o PreferredAuthentications=publickey -o PasswordAuthentication=no -i ~/.ssh/id_ed25519 username@remote_server_ip
```

Prüfe, ob die neue Sitzung das vorgesehene Konto öffnet. Halte die bestehende Sitzung zur Wiederherstellung offen, falls der Test fehlschlägt.

Prüfe den Fingerabdruck des öffentlichen Schlüssels vor der Installation oder Überprüfung:

```shell
ssh-keygen -l -f ~/.ssh/id_ed25519.pub
```

*Kopiere einen privaten Schlüssel niemals in ein Ticket, einen Chat, den Shell-Verlauf oder einen Remote-Befehl. Ersetze ihn nach einem vermuteten Verlust und entferne den zugehörigen öffentlichen Schlüssel aus allen berechtigten Konten.*

### Verbindung mit einem Remote-Server herstellen

So stellst du mit SSH eine Verbindung zu einem Remote-Server her:

1. Beschaffe die **IP-Adresse** oder den Domainnamen des Servers.

2. Öffne ein Terminal oder eine Eingabeaufforderung und starte die SSH-Verbindung mit:

```shell
ssh username@remote_server_ip
```

Ersetze `username` durch deinen Benutzernamen auf dem Server und `remote_server_ip` durch dessen echte IP-Adresse oder Domainnamen.

3. Beim ersten Verbindungsversuch zeigt SSH eine Warnung zum Hostschlüssel. Vergleiche den Fingerabdruck vor der Annahme mit einer vertrauenswürdigen Konsole, einem Administratornachweis oder einer anderen unabhängigen Quelle. Der Client speichert akzeptierte Hostschlüssel in `~/.ssh/known_hosts`.

4. Gib bei Aufforderung das Kontopasswort oder die Passphrase des ausgewählten privaten Schlüssels ein. Wähle einen benannten Schlüssel mit `-i` aus:

```shell
ssh -i ~/.ssh/id_ed25519 username@remote_server_ip
```

5. Bei erfolgreicher Authentifizierung öffnet SSH die Remote-Shell. Ein geänderter Hostschlüssel muss untersucht werden, bevor du dich erneut anmeldest. Umgehe die Hostschlüsselprüfung nicht, um eine Warnung zu unterdrücken.

So prüfst du bereits gespeicherte Fingerabdrücke bekannter Hosts:

```shell
ssh-keygen -l -f ~/.ssh/known_hosts
```

### Dateien mit SSH übertragen

SSH unterstützt auch die sichere Dateiübertragung. **SCP** kopiert Dateien über eine SSH-Verbindung. **SFTP** bietet eine interaktive Dateiübertragungssitzung.

1. Öffne auf deinem lokalen Computer ein Terminal oder eine Eingabeaufforderung.

2. Kopiere eine Datei mit folgendem Befehl von deinem lokalen Computer auf den Remote-Server:

```shell

scp /path/to/local/file username@remote_server_ip:/path/to/remote/location

```

Ersetze `/path/to/local/file` durch den tatsächlichen Pfad und Dateinamen auf deinem lokalen Computer. Ersetze auch `username@remote_server_ip:/path/to/remote/location` durch Benutzernamen, Server und Zielpfad.

Wenn die Client-Konfiguration nicht den vorgesehenen Schlüssel auswählt, gib mit `-i` einen benannten privaten Schlüssel an:

```shell
scp -i ~/.ssh/id_ed25519 /path/to/local/file username@remote_server_ip:/path/to/remote/location
```

3. Beim ersten Verbindungsversuch erscheint oft eine Warnung zur Echtheit des Hosts. Prüfe den Serverfingerabdruck vor dem Fortfahren.

4. Gib bei Aufforderung das Kontopasswort oder die Passphrase des ausgewählten privaten Schlüssels ein. Die Datei wird über die SSH-Verbindung kopiert.

Für eine interaktive Sitzung mit dem SSH File Transfer Protocol (SFTP) verwendest du:

```shell
sftp username@remote_server_ip
```

Seit OpenSSH 9.0 verwendet `scp` standardmäßig SFTP. Die Option `-O` wählt das ältere SCP-Protokoll für die Kompatibilität mit einem Server oder Dateinamensmuster, das diesen Modus erfordert. Verwende den Standardmodus, sofern kein dokumentierter Kompatibilitätsfall `-O` erfordert.

### SSH konfigurieren

SSH-Konfigurationsdateien passen das Verhalten von Client und Server an. Die zentrale Serverdatei ist üblicherweise `/etc/ssh/sshd_config`. Die benutzerspezifische Clientdatei lautet `~/.ssh/config`.

Erstelle einen Client-Alias, damit wiederholte Verbindungen dieselben geprüften Einstellungen verwenden:

```sshconfig
Host lab-server
    HostName remote_server_ip
    User username
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

Verbinde dich mit dem Alias:

```shell
ssh lab-server
```

`IdentityFile` wählt den Schlüssel aus. `IdentitiesOnly yes` beschränkt die angebotenen Identitäten auf die konfigurierten Schlüssel. Schütze das Client-Konfigurationsverzeichnis und die Datei:

```shell
chmod 700 ~/.ssh
chmod 600 ~/.ssh/config
```

Der OpenSSH-Daemon liest öffentliche Schlüssel standardmäßig aus `~/.ssh/authorized_keys`. Prüfe auf dem Server vor einer Konfigurationsänderung die Syntax des Daemons und die Verfügbarkeit der Hostschlüssel:

```shell
sshd -t
```

Führe diese serverseitige Prüfung mit den erforderlichen Leserechten für Konfiguration und Hostschlüssel aus. Sie prüft weder den autorisierten Schlüssel eines Benutzers noch beweist sie, dass die Anmeldung mit einem öffentlichen Schlüssel funktioniert. Halte während des Tests eines neuen Schlüssels eine bestehende Sitzung offen. Setze `PasswordAuthentication no` erst, wenn eine separate Anmeldung mit öffentlichem Schlüssel funktioniert und ein Wiederherstellungsweg besteht.

| Konfigurationsbereich | Datei oder Option | Prüffrage |
|-----------------------|------------------|-----------|
| **Client-Alias** | `~/.ssh/config` | Verweist der Alias auf den vorgesehenen Host und Benutzer? |
| **Client-Identität** | `IdentityFile` | Gehört der Schlüssel zum vorgesehenen Konto? |
| **Identitätsauswahl** | `IdentitiesOnly` | Bietet der Client nur den geprüften Schlüssel an? |
| **Serverberechtigung** | `~/.ssh/authorized_keys` | Hat jeder Schlüssel einen Besitzer und einen Entfernungsplan? |
| **Passwort-Fallback** | `PasswordAuthentication` | Gibt es vor einer Änderung einen getesteten Wiederherstellungsweg? |

## SSH-Fehler beheben

Beginne mit der ausgewerteten Client-Konfiguration und ausführlichen Ausgaben. So findest du falsche Aliasse, Benutzer, Schlüssel und Pfade für Hostschlüsseldateien, ohne Servereinstellungen zu ändern:

```shell
ssh -G lab-server
ssh -vvv lab-server
```

Wenn die Schlüsselauthentifizierung fehlschlägt, prüfe der Reihe nach:

- **Hostidentität**: Vergleiche den angezeigten Fingerabdruck mit einem vertrauenswürdigen Nachweis.
- **Schlüsselpaar**: Vergleiche den Fingerabdruck des lokalen öffentlichen Schlüssels mit dem für das Remote-Konto installierten Schlüssel.
- **Dateiberechtigungen**: Schütze `~/.ssh` sowie `config`, private Schlüssel und `authorized_keys` vor anderen Benutzern.
- **Client-Auswahl**: Prüfe `IdentityFile` und `IdentitiesOnly` in der ausgewerteten Konfiguration.
- **Serversyntax**: Führe `sshd -t` aus, bevor du eine geänderte Serverkonfiguration neu lädst.
- **Wiederherstellung**: Halte eine separate Administrationssitzung offen, bis eine neue Anmeldung erfolgreich ist.

Bei einem Verbindungsfehler solltest du die Netzwerkprüfung von der Authentifizierungsprüfung trennen:

- **Namensauflösung**: Prüfe den Hostnamen mit den DNS-Werkzeugen des Betriebssystems. Verwende die Server-IP erst, nachdem du sie über eine vertrauenswürdige Quelle bestätigt hast.
- **Port und Firewall**: Verwende den konfigurierten SSH-Port. Prüfe, ob die Server-Firewall das Clientnetz zulässt.
- **Verbindung abgelehnt**: Prüfe, ob der SSH-Daemon läuft und an der erwarteten Adresse und dem Port lauscht.
- **Zeitüberschreitung**: Prüfe Routing, Sicherheitsgruppen, Host-Firewalls und VPN-Zugang, bevor du Schlüssel änderst.
- **Serverprotokolle**: Prüfe die SSH-Daemonprotokolle auf dem Server auf den abgewiesenen Benutzernamen, Schlüssel oder Richtliniengrund.
- **Berechtigungen des Remote-Schlüssels**: Prüfe, ob das Konto Eigentümer von `~/.ssh` ist, `authorized_keys` restriktive Berechtigungen hat und das übergeordnete Home-Verzeichnis den Zugriff auf den Pfad zulässt.

## Fazit

SSH ist ein sicheres Protokoll für den Fernzugriff und die Verwaltung von Servern und Computern. Verschlüsselung, Hostschlüsselprüfung, Authentifizierungsmethoden und Dateiübertragungswerkzeuge unterstützen Administratoren, Entwickler und andere berechtigte Benutzer.

Beginne mit einem passwortgeschützten Schlüssel, prüfe den Serverfingerabdruck, verwende einen Client-Alias pro Host und halte bei Serveränderungen eine Wiederherstellungssitzung offen. So entsteht ein wiederholbarer SSH-Ablauf, ohne Verschlüsselung als Ersatz für Zugriffskontrolle zu betrachten.

Lies als nächsten Schritt den [Leitfaden zur Linux-Härtung](/articles/dos-and-donts-for-hardening-linux/) für Kontrollen auf Hostebene. Für wiederholbare Verwaltung findest du in [Ansible für Anfänger](/articles/ansible-for-beginners/) den SSH-basierten Verbindungsablauf.

______

## Nächste Schritte

- Ersetze Beispiel-Hostnamen, Benutzernamen und Pfade durch Werte, die für deine Umgebung geprüft wurden.
- Dokumentiere Hostschlüssel-Fingerabdrücke und Schlüsselverantwortliche in deinen Verwaltungsunterlagen.
- Teste eine zweite Administrationsanmeldung, bevor du Passwort- oder Firewall-Einstellungen änderst.
- Nimm die SSH-Konfigurationsprüfung in deine Systemhärtung und Automatisierung auf.

## Quellen

- [SSH auf Wikipedia](https://en.wikipedia.org/wiki/Secure_Shell)
- [SCP-Dokumentation](https://man.openbsd.org/scp)
- [Dokumentation zur SSH-Konfigurationsdatei](https://man.openbsd.org/sshd_config)
- [OpenSSH-Handbuch zu `ssh-keygen(1)`](https://man.openbsd.org/ssh-keygen)
- [OpenSSH-Handbuch zu `ssh(1)`](https://man.openbsd.org/ssh)
- [OpenSSH-Handbuch zu `ssh_config(5)`](https://man.openbsd.org/ssh_config)
- [OpenSSH-Handbuch zu `sshd(8)`](https://man.openbsd.org/sshd)
- [OpenSSH-Versionshinweise](https://www.openssh.org/releasenotes.html)
