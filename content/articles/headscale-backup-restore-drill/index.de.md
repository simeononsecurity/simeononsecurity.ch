---
title: "Headscale sichern und auf einem Ersatzhost wiederherstellen"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Headscale mit SQLite auf einem isolierten Host wiederherstellen und Verbindungen, DNS, Routen und Regeln prüfen."
genre: ["Netzwerksicherheit", "Selbst gehostet"]
tags: ["Headscale", "SQLite", "Notfallwiederherstellung", "Subnetz-Routing"]
cover: "/img/cover/headscale-backup-restore-drill.webp"
coverAlt: "Zwei Servergehäuse, zwischen denen eine geschützte Datenbankkopie zum Ersatzserver übertragen wird."
coverCaption: ""
---

Dein Headscale-Server fällt aus. Verbinden sich registrierte Geräte erneut, wenn du die SQLite-Sicherung auf einen anderen Host überträgst? Stelle Datenbank, Konfiguration und Serverschlüssel gemeinsam wieder her. Stelle dann die ursprüngliche URL des Koordinierungsservers auf einem isolierten Ersatzhost bereit und vergleiche die Geräte mit dem zuvor erfassten Zustand.

Bei dieser Übung zur Sicherung und Wiederherstellung von Headscale misst du die Wiederherstellungszeit und hältst die bestandenen Prüfungen sowie das Ergebnis der Rückkehr zum Ausgangssystem fest. Verwende Labordaten und vorab registrierte Laborclients, damit die Übung außerhalb deines produktiven Tailnets bleibt.

## Die Wiederherstellungsübung vorbereiten

Verwende zwei Linux-Hosts oder virtuelle Maschinen mit derselben Headscale-Version, einen für das Labor reservierten Hostnamen für den Koordinierungsserver und ein vertrauenswürdiges TLS-Zertifikat für diesen Namen. Wenn du numerische Eigentümerangaben beibehalten willst, gleiche die Benutzer- und Gruppen-IDs des Dienstes auf dem Ersatzhost an die des Quellhosts an. Notiere die Version und die Installationsart. Die folgenden Befehle setzen ein übliches Linux-Paket mit systemd voraus. Bei einer Containerinstallation stoppst du den Headscale-Container und sicherst die eingebundene Konfiguration und die Daten auf dem Host. [Installationsanforderungen für Headscale](https://headscale.net/stable/setup/requirements/)

Betreibe beide Server, die Clients, den Subnetzrouter und den Testdienst in einer isolierten Laborumgebung. Platziere den Testdienst in einem Subnetz ohne direkten Zugangsweg von den Clients. Beschränke den Zugriff auf externe Infrastruktur. Nutze bei Bedarf einen Relay-Server im Labor. Registriere zunächst die beiden Testclients und den Subnetzrouter auf dem Quellhost. Lass ihren lokalen Tailscale-Zustand während der gesamten Übung unverändert.

Notiere vor dem Anhalten des Quellhosts für jeden Knoten **ID und Tailnet-IP-Adresse** sowie den MagicDNS-Namen eines Gegenknotens und eine genehmigte Subnetzroute. Prüfe, ob ein Client den lauschenden Dienst erreicht und der andere abgewiesen wird. Führe vom abgewiesenen Client über den Router einen separaten erlaubten Test zum selben Backend aus, etwa eine Anfrage an einen zweiten Port. Wiederhole alle drei Tests nach der Umschaltung und nach der Rückkehr.

## SQLite und die Serveridentität sichern

Bewahre alle Dateien eines **zusammengehörigen Sicherungssatzes** gemeinsam auf. Ermittle vor dem Erstellen des Archivs die Pfade aus der Konfiguration der laufenden Installation.

| Was in die Sicherung gehört | Was du prüfen solltest |
|---|---|
| SQLite und Datenverzeichnis | Der konfigurierte Datenbankpfad, vorhandene Journaldateien und der Noise-Schlüssel. Sichere auch den Schlüssel des integrierten Relays, falls dieses aktiviert ist. |
| Konfiguration und Richtlinie | Sichere eine dateibasierte Richtlinie und die Datei mit zusätzlichen DNS-Einträgen, falls vorhanden. Eine in der Datenbank gespeicherte Richtlinie wird mit SQLite gesichert. Erfasse separat alle referenzierten Dateien außerhalb der Standardverzeichnisse. |
| Abhängigkeiten des Endpunkts | Sichere die Konfiguration des Reverse-Proxys, das vertrauenswürdige TLS-Material oder das Verfahren zur Zertifikatsausstellung und den DNS-Eintrag des Labors. Dokumentiere Dienstanpassungen, Firewallregeln und die Zuständigkeit für jede Abhängigkeit. |

Laut [Headscale-Sicherungsanleitung](https://headscale.net/stable/setup/upgrade/) hältst du den Dienst an und kopierst beide Standardverzeichnisse. Stoppe auch andere Prozesse mit Schreibzugriff. Wenn SQLite das Write-Ahead-Logging verwendet, kann eine festgeschriebene Änderung noch im WAL stehen. Bewahre ein verbliebenes WAL zusammen mit der zugehörigen Datenbank auf. [Write-Ahead-Logging in SQLite](https://sqlite.org/wal.html)

Verwende auf dem Quellhost ein Konto mit sudo-Zugriff. Die folgenden Befehle legen ein privates Verzeichnis an und archivieren die Standardpfade. Ist ein gesicherter Pfad ein symbolischer Link, sichere auch sein Ziel. Bei einem Fehler brechen die Sicherungsbefehle ab. Tritt der Fehler nach dem Anhalten von Headscale auf, untersuche die Ursache und starte Headscale auf dem Quellhost erneut, bevor du die Übung neu ansetzt.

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

Gleiche den Archivinhalt mit deiner Bestandsliste ab. Bewahre das Archiv, die Prüfsumme und separat gesicherte Abhängigkeiten außerhalb des Hosts verschlüsselt und mit eingeschränktem Zugriff auf. Der Vergleich mit einer vertrauenswürdigen Kopie der Prüfsumme deckt versehentliche Änderungen auf. Das Archiv enthält private Schlüssel und möglicherweise Zugangsdaten. Lass Headscale auf dem Quellhost während der Umschaltung angehalten und behalte seinen ursprünglichen Zustand für die Rückkehr bei.

## Auf dem Ersatzhost wiederherstellen

Beginne die Zeitmessung, sobald du den Quellhost für nicht verfügbar erklärst. Rechne das Abrufen des Archivs und die Vorbereitung des Ersatzhosts mit ein, wenn sie erst danach erfolgen. Halte fest, ob der Ersatzhost bereits eingerichtet war.

1. Kopiere den Sicherungssatz in ein privates Verzeichnis auf dem isolierten Ersatzhost. Installiere dieselbe Headscale-Version. Updates von Headscale können die Datenbank migrieren. Plane einen Versionswechsel daher als eigene Übung. [Reihenfolge bei Headscale-Updates](https://headscale.net/stable/setup/upgrade/)
2. Stoppe Headscale auf dem Ersatzhost. Verschiebe dort die anfänglichen Verzeichnisse `/etc/headscale` und `/var/lib/headscale` beiseite, sofern sie vorhanden sind. Nutze leere Zielverzeichnisse, damit keine alten Datenbank- oder Journaldateien in den wiederhergestellten Satz geraten.
3. Führe auf dem Ersatzhost die folgenden Befehle im privaten Verzeichnis mit der Sicherung aus. Das Archiv wird nur entpackt, wenn die Prüfsumme stimmt.

   ```bash
   sha256sum -c headscale.tar.sha256 &&
     sudo tar --numeric-owner -C / -xpf headscale.tar
   ```

4. Stelle die externen Abhängigkeiten wieder her. Prüfe Eigentümer und Berechtigungen aus Sicht des Dienstkontos auf dem Ersatzhost, einschließlich Schreibzugriff auf das SQLite-Verzeichnis. Prüfe, ob die konfigurierten Schlüssel und die Richtlinie vorhanden sind. Die [Headscale-Konfigurationsanleitung](https://headscale.net/stable/ref/configuration/) erklärt, wie du die Einstellungen für die verwendete Version findest. Kopiere bei gestopptem Headscale das wiederhergestellte Datenbankverzeichnis an einen separaten beschreibbaren Ort und führe dort `PRAGMA quick_check;` mit dem SQLite-Kommandozeilenprogramm aus. Das erwartete Ergebnis lautet `ok`.
5. Setze den **DNS-Eintrag des Koordinierungsservers im Labor** auf den Ersatzhost. Behalte dieselbe `server_url` bei und lass den Quellhost vom Endpunkt getrennt. Warte im Labor ab, bis zwischengespeicherte DNS-Antworten ablaufen.
6. Prüfe die Konfiguration auf dem Ersatzhost und starte Headscale. Brich ab und untersuche die Ursache, wenn einer der beiden Befehle fehlschlägt.

   ```bash
   sudo headscale configtest &&
     sudo systemctl start headscale
   ```

7. Prüfe von den Clients aus, ob der Hostname des Koordinierungsservers zum Ersatzhost führt und dessen TLS-Zertifikat als vertrauenswürdig gilt. Sieh dann die Protokolle, die Knotenliste und die Routenliste des Ersatzhosts durch. Die Integritätsprüfung der Datenbank und diese Serverbefehle geben einen ersten Überblick. Die Prüfungen auf den Clients zeigen, ob das wiederhergestellte Netzwerk funktioniert.

   ```bash
   sudo journalctl -u headscale -n 50 --no-pager
   sudo headscale nodes list
   sudo headscale nodes list-routes
   ```

## Wiederverbindungen, DNS, Routen und Richtlinien prüfen

Verwende beide vorab registrierten Clients. Starte ihre Tailscale-Daemons bei Bedarf neu, um neue Sitzungen aufzubauen. Melde dich dabei weder ab noch registriere die Clients neu. Halte fest, welche Schritte auf den Clients nötig waren. Bestehende Verbindungen zwischen Knoten und Richtlinien können bei einem Ausfall des Koordinierungsservers weiter funktionieren, weil Clients den Netzwerkzustand zwischenspeichern. Prüfe auf dem Ersatzhost, ob neue Koordinierungssitzungen zustande kommen, bevor du Wiederverbindungen zählst. [Verhalten von Tailscale bei Ausfall der Koordinierung](https://tailscale.com/docs/reference/coordination-server-down)

| Prüfung | Was du festhalten solltest |
|---|---|
| **Wiederverbindung** | Der Ersatzhost zeigt neue Clientaktivität. Vergleiche die ursprünglichen Knoten-IDs und IP-Adressen. Notiere, wie viele der getesteten Clients sich erneut verbunden haben und ob eine erneute Anmeldung nötig war. |
| **DNS** | Führe `getent ahostsv4` auf einem Linux-Client mit dem vollständigen MagicDNS-Namen des Gegenknotens aus. Vergleiche die Antwort mit dessen notierter IP-Adresse. Wenn du Split-DNS oder zusätzliche Einträge verwendest, frage pro eingesetzter Variante einen Eintrag ab. [DNS in Headscale](https://headscale.net/stable/ref/dns/) |
| **Subnetzroute** | Vergleiche genehmigte und tatsächlich bereitgestellte Präfixe mit `headscale nodes list-routes`. Rufe die Anwendung hinter dem Router vom berechtigten Client aus auf und prüfe den Antwortinhalt. Linux-Clients müssen Subnetzrouten akzeptieren. [Subnetzrouten in Headscale](https://headscale.net/stable/ref/routes/) |
| **Zugriffsrichtlinie** | Baue von jedem Client aus eine neue Verbindung zum selben erreichbaren Dienst auf. Die erlaubte Anfrage soll erfolgreich sein, die gesperrte innerhalb des festgelegten Zeitlimits fehlschlagen. Prüfe die Route des nicht berechtigten Clients und führe einen separaten erlaubten Test aus, bevor du den Fehlschlag der Richtlinie zuschreibst. [Zugriffsrichtlinien in Headscale](https://headscale.net/stable/ref/policy/) |

Verwende für die Dienstprüfung eine Test-URL hinter dem Router, deren Antwort du kennst. Ersetze Beispieladresse und Port durch die Laborwerte. Führe den Befehl von jedem Client aus und protokolliere das Ergebnis. Eine Zeitüberschreitung allein lässt die Ursache offen.

```bash
curl --fail --silent --show-error --max-time 5 http://192.0.2.10:8080/health
```

Stoppe die Zeitmessung, sobald alle vorgeschriebenen Prüfungen bestanden sind. Notiere den Zeitstempel des Archivs und die letzte bekannte Änderung auf dem Quellhost. Prüfe die Änderungen seit der Sicherung, insbesondere entfernte Knoten, neue Registrierungen, Routengenehmigungen, Richtlinienänderungen und Schlüsselwechsel. Nimm die nötigen Korrekturen vor, bevor du einen wiederhergestellten Produktionsdienst erreichbar machst.

## Zum ursprünglichen Host zurückkehren

Starte eine eigene Zeitmessung, sobald du die Rückkehr beschließt. Stoppe den Ersatzhost und trenne ihn vom Laborendpunkt. Setze den DNS-Eintrag oder das Proxy-Ziel wieder auf den ursprünglichen Host und starte den Dienst mit seinen unveränderten Daten. Warte, bis zwischengespeicherte DNS-Antworten für den Endpunkt ablaufen. Prüfe, ob neue Koordinierungssitzungen auf der ursprünglichen Instanz zustande kommen, und wiederhole die DNS-, Routen- und Richtlinientests, bevor du die Zeitmessung stoppst.

Ist der ursprüngliche Host verloren, stellt ein DNS-Eintrag auf diesen Host den Dienst nicht wieder her. Verwende einen anderen sauberen Host mit dem gesicherten Satz und der dazu passenden Software. Hat der Ersatzhost nach der Umschaltung Änderungen angenommen, gleiche sie vor der Rückkehr ab. Betreibe während der Übergabe nur einen Server am Koordinierungsendpunkt.

## Das Übungsergebnis festhalten

Am 29. Dezember 2026 führte ich die Übung mit Headscale v0.29.9, SQLite und Tailscale v1.106.6 durch. In einer Linux-VM ohne Internetzugang verwendete ich für die ursprüngliche Instanz und die Ersatzinstanz getrennte Netzwerk-Namespaces und Datenverzeichnisse. Eine verschiebbare IP-Adresse hielt die HTTP-URL des Koordinierungsservers unverändert. Ich startete Tailscale auf den registrierten Knoten neu und behielt ihren lokalen Zustand bei.

| Prüfung | Beobachtetes Ergebnis |
|---|---|
| Wiederverbindungen | In beiden Richtungen verbanden sich 3 von 3 Knoten erneut. Beide Clients und der Subnetzrouter behielten ihre Knoten-IDs und Tailnet-IP-Adressen ohne erneute Anmeldung. |
| MagicDNS | Beide Clients lösten nach der Wiederherstellung und nach der Rückkehr den vollständigen MagicDNS-Namen des Routers zu dessen ursprünglicher Tailnet-IP-Adresse auf. |
| Subnetzroute | Das wiederhergestellte Präfix war weiterhin genehmigt und aktiv. Der berechtigte Client erreichte die Anwendung hinter dem Router nach beiden Umschaltungen. |
| Zugriffsrichtlinie | Beim nicht berechtigten Client lief die Verbindung zum gesperrten Port in eine Zeitüberschreitung. Nach beiden Umschaltungen erreichte dieser Client einen erlaubten Port desselben Backends. |
| Wiederherstellungszeit | **36,01 Sekunden** von der Ausfallerklärung bis zum Bestehen aller Prüfungen auf der Ersatzinstanz. Die Archivprüfsumme stimmte und die SQLite-Integritätsprüfung war erfolgreich. |
| Ergebnis der Rückkehr | **72,12 Sekunden** bis zur Rückkehr zur ursprünglichen Instanz und zum Bestehen derselben Prüfungen. |

Die Zeiten stammen aus einem vollständigen Durchlauf mit einer vorbereiteten Ersatzinstanz und einem lokalen Archiv. Ein kürzeres Zeitlimit beendete einen früheren Durchlauf bei den Tests des gerouteten TCP-Verkehrs. Das Labor fragte MagicDNS direkt ab. Die Einbindung in die Namensauflösung des Hosts, DNS-Änderungen für den Endpunkt, TLS und die Weiterleitung über Relays erfordern eigene Prüfungen.

Bewahre die Zeiten für Wiederherstellung und Rückkehr zusammen mit der Sicherungsbestandsliste und den Testergebnissen auf. Verwende bei der nächsten Übung dieselben Prüfungen, um Zeiten zu vergleichen und Prüflücken zu erkennen. Wenn du klären willst, wer die Koordinierungsinfrastruktur betreiben soll, findest du Hilfe im [Vergleich von Tailscale und Headscale](/articles/tailscale-vs-headscale-comparison-guide/).
