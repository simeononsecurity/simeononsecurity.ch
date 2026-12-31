---
title: "Tailscale im Vergleich mit Headscale"
date: 2026-05-24
lastmod: 2026-12-31
toc: true
draft: false
description: "Vergleichen Sie Tailscale und Headscale nach Hosting-Modell, Identitätsverwaltung, Funktionen, Kosten, Betrieb und Support, um ein passendes WireGuard-Mesh-VPN zu wählen."
genre: ["VPN", "Netzwerksicherheit", "Selbsthosting", "WireGuard", "Zero Trust", "Mesh-Netzwerke", "Quelloffene Software", "Cloud-Infrastruktur", "Fernzugriff", "Netzwerkverwaltung"]
tags: ["tailscale im vergleich mit headscale", "headscale im vergleich mit tailscale", "selbst gehostetes vpn", "VPN auf WireGuard-Basis", "Vermaschtes VPN", "zero-trust-netzwerke", "Alternative zu Tailscale", "headscale-einrichtung", "vpn-vergleich", "VPN mit quelloffener Software", "tailscale-preise", "headscale-funktionen", "WireGuard-Mesh-Netz", "privates netzwerk", "vpn-leistung", "tailscale-funktionen", "Headscale-Installation", "mesh-netzwerke", "sicherer fernzugriff", "vpn-sicherheit", "netzwerkkoordination", "tailnet", "vpn-bereitstellung", "unternehmens-vpn", "VPN fürs Homelab", "selbst gehostete netzwerke", "tailscale-kosten", "headscale mit docker", "vpn-verwaltung", "wireguard-koordinierungsserver"]
cover: "/img/cover/tailscale-vs-headscale-comparison-guide.webp"
coverAlt: "Illustration eines Mesh-Netzwerks, in dem leuchtende Linien die Geräte vor einem dunklen Hintergrund verbinden. Stilisierte Gerätesymbole in kräftigen Farben stehen für sichere Verbindungen."
coverCaption: ""
---

## Einführung

**Tailscale** betreibt den Koordinierungsdienst für Ihr [WireGuard](https://www.wireguard.com/)-Mesh-VPN. Mit **Headscale** betreiben Sie einen kompatiblen Koordinierungsserver selbst und verwenden auf Ihren Geräten weiterhin Tailscale-Clients. Wählen Sie zwischen einem verwalteten Dienst und der Verantwortung für Server, Daten und Wiederherstellung.

Beide Varianten unterstützen direkte Verbindungen zwischen Geräten. Ist ein Relay nötig, hängt der Datenpfad von der Relay-Konfiguration und den Servern ab, die beide Geräte erreichen.

______

## Grundlagen von Mesh-VPNs und WireGuard

Für den Vergleich lohnt sich ein Blick auf die zugrunde liegende Technik:

### Was ist WireGuard?

**WireGuard** ist ein modernes, leistungsfähiges VPN-Protokoll mit folgenden Eigenschaften:
- **Hohe Leistung:** Bis zu 10-mal schneller als OpenVPN
- **Kleine Angriffsfläche:** Nur etwa 4.000 Codezeilen gegenüber mehr als 100.000 bei OpenVPN
- **Moderne Kryptografie:** Curve25519, ChaCha20, Poly1305
- **Im Linux-Kernel integriert:** Seit Linux 5.6 (2020)

### Was ist ein Mesh-VPN?

Ein **Mesh-VPN** stellt Peer-to-Peer-Verbindungen zwischen Geräten her. Der Datenverkehr muss deshalb nicht vollständig über einen zentralen Server laufen:
- **Direkte Verbindungen:** Geräte verbinden sich nach Möglichkeit direkt miteinander
- **NAT-Traversal:** Überwindet Firewalls und NAT automatisch
- **Geringere Latenz:** Keine unnötigen Zwischenstationen über zentrale Server
- **Höhere Leistung:** Nutzt die volle Bandbreite zwischen Peers

### Die Rolle von Koordinierungsservern

WireGuard definiert das Protokoll. Für ein Mesh-VPN brauchen Sie zusätzlich einen **Koordinierungsserver** (die Steuerungsebene), der:
- Die Authentifizierung und Autorisierung von Geräten verwaltet
- Verteilt die öffentlichen Schlüssel der Geräte
- NAT-Traversal und das Auffinden von Peers ermöglicht
- Richtlinien zur Zugriffskontrolle verwaltet
- DNS-Namensauflösung innerhalb des Netzwerks bereitstellt

**Tailscale** und **Headscale** übernehmen als Koordinierungsserver diese Aufgaben.

______

## Tailscale und Headscale im Überblick

| Aspekt | Tailscale | Headscale |
| --- | --- | --- |
| **Steuerungsebene** | Tailscale hostet und wartet den Dienst | Sie hosten und warten den Server |
| **Lizenz** | Gehosteter Dienst mit quelloffenen Client-Komponenten | Server unter der BSD-3-Klausel-Lizenz |
| **Client-Software** | Tailscale-Clients | Kompatible Tailscale-Clients |
| **Netzwerkumfang** | Tailnet in der Administrationskonsole verwaltet | Ein Tailnet pro Headscale-Server |
| **Kosten** | Tarif- und gegebenenfalls Nutzungsgebühren | Hosting, Bandbreite und Arbeitszeit |

______

{{< section-alias "geplante-funktionen-und-entwicklungsstand" "tailscale-roadmap-2026" "entwicklungsstand-von-headscale-2026" >}}

## Detaillierter Funktionsvergleich

Diese Übersicht vergleicht den gehosteten Dienst von Tailscale mit **Headscale v0.29.9**. Prüfen Sie die Grenzen Ihres Tailscale-Tarifs und Ihrer Client-Plattform. Verwenden Sie für Headscale die Dokumentation Ihrer Serverversion und testen Sie die vorgesehenen Clients und Richtlinien. [Funktionen von Tailscale](https://tailscale.com/docs/features) · [Funktionsübersicht für Headscale v0.29.9](https://github.com/juanfont/headscale/blob/v0.29.9/docs/about/features.md)

### Netzwerkgrundfunktionen

| Funktion | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **WireGuard-Mesh und NAT-Traversal** | Unterstützt | Über Tailscale-Clients unterstützt |
| **Subnetz-Router und Exit-Nodes** | Unterstützt | Unterstützt |
| **Umschaltung bei Routenausfall** | Redundante Router kündigen dasselbe Präfix an | Umschaltung zwischen Routen mit demselben Präfix. Planen Sie die Wiederherstellung des Koordinierungsservers separat |
| **MagicDNS und Split-DNS** | Unterstützt | Unterstützt, mit optionalen zusätzlichen DNS-Einträgen |
| **IPv4 und IPv6** | Unterstützt | Unterstützt |

Siehe [Routen-Umschaltung in Headscale](https://headscale.net/stable/ref/routes/#high-availability).

### Zugriffskontrolle und Sicherheit

| Funktion | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **ACLs, Grants und Tags** | Unterstützt | Unterstützt, mit Einschränkungen bei der Richtliniensyntax |
| **Identitätsanbieter** | Verwaltete Anmeldung mit unterstützten Anbietern | Registrierung per OIDC. OIDC-Gruppeninformationen werden nicht in ACL-Gruppen übernommen |
| **Regeln zum Gerätezustand** | Verfügbare Attribute hängen vom Tarif ab | Nicht unterstützt |
| **Tailnet Lock** | Unterstützt | Nicht unterstützt |

Siehe [Headscale-Richtlinien und ihre Grenzen](https://headscale.net/stable/ref/policy/), [OIDC in Headscale](https://headscale.net/stable/ref/oidc/) und [Tailnet Lock in Tailscale](https://tailscale.com/docs/features/tailnet-lock).

### Verwaltung und Administration

| Funktion | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Verwaltung** | Gehostete Administrationskonsole und REST-API | Server-Kommandozeile sowie REST- und gRPC-Schnittstellen. Web-Oberflächen der Community sind eigene Projekte |
| **Mobile Clients** | Tailscale für Android und iOS | Dieselben Apps mit einem eigenen Koordinierungsserver |
| **Protokolle zu Netzwerkflüssen** | In entsprechenden Tarifen verfügbar | Nicht unterstützt. Nutzen Sie zur Diagnose die Server- und Client-Protokolle |

Siehe [Headscale-API-Dokumentation](https://headscale.net/stable/ref/api/) und [Tailscale-Protokolle zu Netzwerkflüssen](https://tailscale.com/docs/features/logging/network-flow-logs).

### Erweiterte Funktionen

| Funktion | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Tailscale SSH** | Auf kompatiblen Clients unterstützt | Unterstützt. Prüfen Sie die Client-Plattform und die SSH-Richtlinie |
| **Taildrop und Taildrive** | Unterstützt | Unterstützt |
| **Serve und Funnel** | Private Freigabe mit Serve und öffentliche Freigabe mit Funnel | Beide Funktionen fehlen in dieser Version |
| **DERP** | Tailscale-Relay-Liste mit Optionen für eigene Relays | Standardmäßig die Tailscale-Relay-Liste, optional ein eingebautes oder eigenes DERP-Relay |
| **Peer Relay** | Erfordert ein erreichbares und eingerichtetes Relay-Gerät | Mit kompatiblen Clients und passender Relay-Richtlinie unterstützt |

______

## Preisvergleich (2026)

### Tailscale-Preise

Prüfen Sie im aktuellen Tarif die Grenzen für Nutzer und Ressourcen, die enthaltenen Funktionen und die Abrechnung. Der Tarif **Personal** ist für die private Nutzung kostenlos. Er umfasst bis zu sechs Nutzer, unbegrenzt viele Nutzergeräte und ein eigenes Kontingent für getaggte Ressourcen. Planen Sie kostenpflichtige Installationen anhand des jeweiligen Tarifs. [Tailscale-Tarife](https://tailscale.com/pricing)

### Kosten für Headscale

Für Headscale fallen keine Softwarelizenzgebühren an. Kalkulieren Sie **Hosting, Relay-Bandbreite, Überwachung, Sicherungen und Arbeitszeit**. Rechnen Sie beim Gesamtkostenvergleich auch den Wiederherstellungsaufwand und separate Infrastruktur für Identität oder Relays ein.

______

## Leistungsvergleich

{{< section-alias "leistungsmessungen-unter-praxisbedingungen-2026" "durchsatztests-peer-to-peer" "latenztests" >}}

### Latenz und Durchsatz

**Direkte Verbindungen** transportieren WireGuard-Daten unmittelbar zwischen den Geräten über UDP. Bei denselben Geräten, Client-Versionen und Netzwerkbedingungen lässt sich aus einem Wechsel des Koordinierungsservers allein kein Geschwindigkeitsunterschied ableiten. Die CPU-Leistung der Geräte, die Kapazität des Datenpfads und die Netzwerkbedingungen beeinflussen das Ergebnis. Direkte Pfade liefern meist geringere Latenz und höheren Durchsatz, da der Umweg über ein Relay entfällt. [Verbindungsarten in Tailscale](https://tailscale.com/docs/reference/connection-types)

**Weitergeleitete Verbindungen** übertragen dieselben Ende-zu-Ende-verschlüsselten Daten über ein weiteres Gerät. Die Tailscale-Clients verbinden sich üblicherweise zunächst über **DERP** und versuchen dann einen direkten UDP-Pfad. Schlägt die direkte Verbindung fehl, nutzen sie ein eingerichtetes und erreichbares **Peer Relay**, sofern eines verfügbar ist. Andernfalls bleiben sie bei DERP. Entfernung, verfügbare Bandbreite und Auslastung des Relays beeinflussen Latenz und Durchsatz. Headscale nutzt standardmäßig die DERP-Liste von Tailscale. Sie können ein integriertes Relay oder eigene Relays ergänzen. Wenn Sie alle anderen Relays entfernen, hängt der Ausweichpfad allein vom integrierten DERP-Server ab. [DERP-Konfiguration in Headscale](https://headscale.net/stable/ref/derp/)

Führen Sie zum Vergleich Ihrer Datenpfade `tailscale ping <peer>` aus und prüfen Sie während der Übertragung `tailscale status`. Folgt auf eine anfängliche DERP-Antwort eine direkte Antwort, hat sich der Datenpfad geändert. Wiederholen Sie dieselbe Übertragung mit denselben Geräten und Client-Versionen in derselben Richtung. Erfassen Sie Umlaufzeit und Durchsatz für jeden bestätigten Pfad getrennt. Führen Sie auf beiden Geräten `tailscale netcheck` aus, wenn der Verkehr weiterhin über ein Relay läuft. [Tailscale-Kommandozeilenreferenz](https://tailscale.com/docs/reference/tailscale-cli)

{{< section-alias "ressourcenverbrauch" >}}

### Skalierbarkeit

Headscale empfiehlt **SQLite**. Die PostgreSQL-Unterstützung befindet sich im Wartungsmodus. Dimensionieren Sie Ihre Installation mit einem Testbetrieb, der die Anzahl der Knoten, Routenänderungen, Gerätewechsel und Relay-Verkehr berücksichtigt. [Häufige Fragen zu Headscale](https://headscale.net/stable/about/faq/)

______

## Sicherheitsvergleich

### Sicherheit der Infrastruktur

| Aspekt | Tailscale | Headscale |
| --- | --- | --- |
| **Sicherheit des Koordinierungsservers** | Tailscale wartet den gehosteten Dienst | Sie sichern Host, TLS, Konfiguration und administrativen Zugriff |
| **Datenverkehr zwischen Geräten** | WireGuard verschlüsselt Nutzdaten Ende zu Ende | Dieselbe WireGuard-Verschlüsselung auf den Clients |
| **Autorisierung von Knoten** | Aktiviertes Tailnet Lock ergänzt Signaturen vertrauenswürdiger Knoten | Tailnet Lock wird nicht unterstützt |

### Datenschutz

Mit Headscale bestimmen Sie den Speicherort der **Koordinierungsdatenbank**. Berücksichtigen Sie auch Metadaten, die Ihr Identitätsanbieter, Ihr Hosting-Anbieter und eingesetzte Relay-Drittanbieter verarbeiten. Ist DERP erforderlich, verweist die Standardliste beispielsweise weiterhin auf Tailscale-Relays. Auf direkten und weitergeleiteten Pfaden verschlüsseln die Geräte ihre Nutzdaten Ende zu Ende. [DERP-Konfiguration in Headscale](https://headscale.net/stable/ref/derp/) · [Verbindungsarten in Tailscale](https://tailscale.com/docs/reference/connection-types)

______

## Vergleich von Einrichtung und Bereitstellung

### Tailscale einrichten

**Zeitbedarf:** 5–10 Minuten

1. **Konto erstellen** auf [tailscale.com](https://tailscale.com/)
2. **Client installieren** auf jedem Gerät (ein Befehl oder App-Download)
3. **Authentifizieren** über OAuth (Google, Microsoft, GitHub usw.)
4. **ACLs konfigurieren** (optional, auch später möglich)
5. **Fertig!** Das Netzwerk ist sofort einsatzbereit

**Beispielinstallation (Linux):**

> **Prüfen Sie das Installationsskript vor der Ausführung.** Laden Sie das Skript in eine temporäre Datei herunter, prüfen Sie den Inhalt und bestätigen Sie die Distribution des Hosts und die Paketquelle. Führen Sie nach der Installation `tailscale version` und `tailscale status` aus, um das Ergebnis zu prüfen. Falls die Installation fehlschlägt, entfernen Sie das Paket mit der Paketverwaltung Ihrer Distribution und stellen Sie den vorherigen Paketzustand aus Ihrer Systemsicherung wieder her.

```bash
curl -fsSL https://tailscale.com/install.sh -o /tmp/tailscale-install.sh
less /tmp/tailscale-install.sh
sh /tmp/tailscale-install.sh
sudo tailscale up
```

### Headscale einrichten

**Zeitbedarf:** 30–90 Minuten (bei der Ersteinrichtung)

1. **Server bereitstellen** (VPS mit öffentlicher IP-Adresse, mindestens 1 GB RAM empfohlen)
2. **DNS konfigurieren** (A-Eintrag, der auf den Server verweist)
3. **Headscale installieren** (über die Paketverwaltung oder Docker)
4. **Headscale konfigurieren** (config.yaml mit Server-URL, Datenbank usw.)
5. **TLS-Zertifikate einrichten** (Let's Encrypt empfohlen)
6. **Headscale-Dienst starten**
7. **Nutzer anlegen** per CLI: `headscale users create alice`
8. **Tailscale-Client installieren** auf jedem Gerät
9. **Clients konfigurieren**, damit sie den eigenen Koordinierungsserver verwenden
10. **Knoten registrieren** per Webauthentifizierung oder mit Vorab-Authentifizierungsschlüsseln
11. **ACLs konfigurieren** (Datei policy.json)

**Beispielinstallation für Headscale (Ubuntu):**
```bash
# Headscale installieren
curl -fsSL https://github.com/juanfont/headscale/releases/download/v0.29.9/headscale_0.29.9_linux_amd64.deb -o headscale.deb
sudo apt install ./headscale.deb

# Headscale konfigurieren
sudo nano /etc/headscale/config.yaml
# server_url auf https://headscale.example.com setzen

# Dienst starten
sudo systemctl enable --now headscale

# Benutzer anlegen
headscale users create myuser

# Auf dem Clientgerät
sudo tailscale up --login-server=https://headscale.example.com
```

Öffnen Sie bei der Registrierung ohne OIDC die vom Client angezeigte Registrierungs-URL und genehmigen Sie das Gerät auf dem Server. [Web-Authentifizierung in Headscale](https://headscale.net/stable/ref/registration/#web-authentication)

**Einfachere Einrichtung:** Die Ersteinrichtung von **Tailscale** ist deutlich einfacher.

______

## Betriebsaufwand

### Laufende Verwaltung

| Aufgabe | Tailscale | Headscale |
| --- | --- | --- |
| **Aktualisierungen** | Tailscale aktualisiert die gehostete Steuerungsebene. Sie aktualisieren Clients und Geräte | Sie aktualisieren Headscale, dessen Host und Ihre Clients |
| **Sicherungen** | Tailscale ist für die Sicherungen seiner Plattform zuständig. Sie sichern Ihre Tailnet-Richtlinie und Bereitstellungseinstellungen | Sie sichern Datenbank, Konfiguration, Richtlinien und Serverschlüssel |
| **Wiederherstellung** | Tailscale stellt seinen Dienst wieder her. Sie stellen den Zugriff beim Identitätsanbieter und Ihre Geräte wieder her und prüfen Routen und Richtlinien | Sie stellen den Koordinierungszustand und selbst gehostete Relays wieder her und prüfen Clients, Routen und Richtlinien |

### Wartungsaufwand

**Tailscale.** Sichern Sie Ihre Tailnet-Richtlinie und planen Sie die Wiederherstellung für Identitätsanbieter, Geräte, Subnetz-Router und Exit-Nodes. Fällt der Koordinierungsdienst aus, erreichen laufende Geräte mit zwischengespeicherten Daten und gültigen Schlüsseln unter Umständen weiterhin bekannte Geräte. Neue Registrierungen und Richtlinienänderungen hängen vom Koordinierungsdienst ab. [Dokumentation zur Tailnet-Richtlinie](https://tailscale.com/docs/features/tailnet-policy-file) · [Verhalten bei Ausfall der Tailscale-Koordinierung](https://tailscale.com/docs/reference/coordination-server-down) · [Sicherheit der Tailscale-Plattform](https://tailscale.com/security)

**Headscale.** Stoppen Sie vor einer Aktualisierung den Dienst und sichern Sie Datenbank und Konfiguration außerhalb des Hosts. Sichern Sie separat gespeicherte Richtliniendateien und Serverschlüssel sowie TLS- oder OIDC-Geheimnisse außerhalb der Standardverzeichnisse. Installieren Sie die stabilen Minor-Versionen in der dokumentierten Reihenfolge. Verwenden Sie jeweils das neueste Patch-Release und prüfen Sie die Versionshinweise auf Konfigurationsänderungen. Testen Sie die Wiederherstellung mit einem zusammengehörigen Datenbank- und Konfigurationsstand, bevor Sie sich auf die Sicherung verlassen. Prüfen Sie nach der Wiederherstellung Registrierung, Zugriffsregeln, Routen, DNS und eine Verbindung über ein Relay. [Headscale-Leitfaden zu Aktualisierung und Sicherung](https://headscale.net/stable/setup/upgrade/)

Wenn du Headscale selbst betreibst, übe den Ausfall mit der [Anleitung zur Sicherung und Wiederherstellung von Headscale](/articles/headscale-backup-restore-drill/).

**Überwachung.** Benenne eine zuständige Person, die die Erreichbarkeit der Steuerungsebene, den Ablauf der TLS-Zertifikate und fehlgeschlagene Sicherungen prüft. Sende Warnmeldungen über einen vom Headscale-Server unabhängigen Kanal. Halte den [Metrik-Endpunkt von Headscale](https://headscale.net/stable/ref/debug/) privat.

______

## Empfehlungen nach Anwendungsfall

### Wählen Sie Tailscale, wenn:

Wählen Sie **Tailscale**, wenn der Anbieter die Steuerungsebene betreiben soll, Sie Funktionen wie Tailnet Lock oder Funnel benötigen oder einen kommerziellen Supportvertrag wünschen. Prüfen Sie den Tarif und benennen Sie jemanden für Client-Updates und die Wiederherstellung der Geräte.

### Wählen Sie Headscale, wenn:

Wählen Sie **Headscale**, wenn Sie die Koordinierungsdatenbank selbst hosten wollen und jemand für Server-Patches, den Zugriff auf Relays und Wiederherstellungstests zuständig ist. Testen Sie alle benötigten Funktionen und Client-Plattformen vor der Migration.

### Hybrider Ansatz: Beide Lösungen nutzen

Manche Organisationen nutzen **beide Lösungen**:

1. **Tailscale für die Produktion** - Kritische Infrastruktur mit SLA und Support
2. **Headscale für Entwicklung und Tests** - Kostengünstige Entwicklungsumgebungen
3. **Tailscale für Nutzer ohne technischen Hintergrund** - Einfacher Einstieg für Mitarbeitende
4. **Headscale für technische Teams** - Für Fachkräfte mit Erfahrung im Selbsthosting

______

## Migrationsszenarien

### Von Tailscale zu Headscale migrieren

**Beweggründe:** Kostensenkung, Datensouveränität, mehr Kontrolle

**Ablauf:**
1. Headscale-Server bereitstellen und seine Funktion prüfen
2. Headscale mit einer Auswahl unkritischer Geräte testen
3. ACLs aus Tailscale exportieren und für Headscale anpassen
4. Geräte schrittweise auf den Headscale-Koordinierungsserver umstellen
5. DNS-Konfigurationen und Subnetzrouten aktualisieren
6. Tailscale-Abonnement beenden

**Herausforderungen:**
- Kein automatisiertes Migrationswerkzeug verfügbar
- Alle Geräte müssen sich erneut authentifizieren
- Die ACL-Syntax ist kompatibel, muss aber getestet werden

**Zeitaufwand:** Je nach Komplexität 5–20 Stunden

### Von Headscale zu Tailscale migrieren

**Beweggründe:** Geringerer Betriebsaufwand, Unternehmensfunktionen, besserer Support

**Ablauf:**
1. Tailscale-Konto erstellen und ACLs konfigurieren
2. Tailscale-Clients installieren (auf demselben Gerät können sie die vorhandenen Clients ersetzen)
3. Melden Sie jedes Gerät beim vorgesehenen gehosteten Tailnet an. Verwenden Sie auf Plattformen mit unterstützter Kommandozeile `tailscale login --login-server=https://controlplane.tailscale.com`
4. Verbindungen und Zugriffskontrollen prüfen
5. Headscale-Server außer Betrieb nehmen

**Herausforderungen:**
- Alle Geräte müssen sich erneut authentifizieren
- Einige Nutzer benötigen möglicherweise Tailscale-Konten (E-Mail oder SSO)
- Änderungen koordinieren und Nutzer informieren

**Zeitaufwand:** Je nach Umfang 2–8 Stunden

______

## Community und Ökosystem

### Tailscale-Ökosystem

| Ressource | Verfügbarkeit |
|----------|--------------|
| **Offizielle Dokumentation** | ✅ Umfangreich und gut gepflegt |
| **Community-Forum** | ✅ Aktives Forum mit Tailscale-Mitarbeitenden |
| **Discord-Community** | ✅ Sehr aktiv, Mitarbeitende antworten zeitnah |
| **GitHub Issues** | ❌ Proprietärer Quellcode (Feedback über das Forum) |
| **Stack Overflow** | ✅ Aktives Tag mit über 2.000 Fragen |
| **YouTube-Tutorials** | ✅ Offizielle Inhalte und Beiträge aus der Community |
| **Integrationen** | ✅ Docker, Kubernetes, Terraform, Synology, QNAP usw. |

### Headscale-Ökosystem

| Ressource | Verfügbarkeit |
|----------|--------------|
| **Offizielle Dokumentation** | ✅ Gut, von der Community gepflegt |
| **Community-Forum** | ⚠️ GitHub Discussions dient als Forum |
| **Discord-Community** | ✅ Aktiver Community-Server |
| **GitHub Issues** | ✅ Open Source, aktiver Issue-Tracker (über 38.900 Sterne) |
| **Stack Overflow** | ⚠️ Kleinere Community (ca. 100 Fragen) |
| **YouTube-Tutorials** | ⚠️ Beiträge aus der Community |
| **Weboberflächen** | ⚠️ Mehrere Optionen aus der Community (Headscale-UI, Headplane, ouroboros) |
| **Kubernetes-Operator** | ⚠️ Von der Community gepflegter Operator |

**Größe der Community (2026):**
- **Tailscale:** Über 100.000 aktive Community-Mitglieder, unterstützt von einem gut finanzierten Unternehmen
- **Headscale:** Über 10.000 aktive Community-Mitglieder, Open-Source-Projekt

______

## Erweiterte Konfigurationsbeispiele

### Headscale mit Docker Compose

```yaml
version: '3'
services:
  headscale:
    image: headscale/headscale:0.29.9
    container_name: headscale
    restart: unless-stopped
    ports:
      - "127.0.0.1:8080:8080"  # API/Weboberfläche
      - "443:443"              # HTTPS
      - "3478:3478/udp"        # STUN
    volumes:
      - ./config:/etc/headscale
      - ./data:/var/lib/headscale
    command: serve
    environment:
      - TZ=UTC
```

### ACL-Beispiel für Headscale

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

### Tailscale-Client für Headscale konfigurieren

```bash
# Linux
sudo tailscale up \
  --login-server=https://headscale.example.com \
  --accept-routes \
  --advertise-tags=tag:server

# Mit einem vorab authentifizierten Schlüssel
headscale preauthkeys create --user engineering --expiration 1h

sudo tailscale up \
  --login-server=https://headscale.example.com \
  --authkey=<YOUR_AUTH_KEY>
```

______

## Häufige Probleme beheben

### Probleme mit Tailscale

| Problem | Lösung |
|---------|----------|
| **Keine Verbindung zum Koordinierungsserver** | Firewall und Internetverbindung prüfen |
| **Direkte Verbindung schlägt fehl** | Prüfen Sie beide Geräte mit `tailscale netcheck`. Mit `tailscale status` sehen Sie den aktuell genutzten Relay-Pfad |
| **Hohe Latenz** | Prüfen, ob eine direkte Verbindung besteht (ohne Relay) |
| **Schlüssel abgelaufen** | Erneut authentifizieren oder den Schlüsselablauf in der Administrationskonsole deaktivieren |
| **ACL blockiert Datenverkehr** | ACL-Regeln prüfen und Konfiguration testen |

### Probleme mit Headscale

| Problem | Lösung |
|---------|----------|
| **Knoten lassen sich nicht registrieren** | Erreichbarkeit der Headscale-URL und TLS-Zertifikat prüfen |
| **DNS-Auflösung schlägt fehl** | Prüfen, ob MagicDNS in config.yaml korrekt konfiguriert ist |
| **DERP-Relay funktioniert nicht** | Prüfen, ob der STUN-Port (3478/udp) offen ist und die DERP-Konfiguration stimmt |
| **Knoten sind nach einem Neustart offline** | Sicherstellen, dass die Clients beim Systemstart starten |
| **ACL-Änderungen greifen nicht** | Headscale neu laden: `systemctl reload headscale` |
| **Datenbank beschädigt** | Stellen Sie Datenbank und zugehörige Konfiguration aus einer geprüften Sicherung wieder her |

### Diagnosebefehle

```bash
# Tailscale-Diagnose
tailscale status
tailscale netcheck
tailscale ping <hostname>
tailscale debug derp

# Headscale-Diagnose
headscale nodes list
headscale nodes list-routes
journalctl -u headscale -f  # Protokolle anzeigen
```

______

## Bewährte Sicherheitsmaßnahmen

### Für beide Lösungen

1. **Schlüsselablauf aktivieren** - Regelmäßige erneute Authentifizierung verlangen
2. **Prinzip der geringsten Rechte anwenden** - In ACLs nur die nötigen Zugriffsrechte erteilen
3. **Infrastrukturknoten mit Tags versehen** - Nutzergeräte von Servern trennen
4. **MFA aktivieren** - Für die Nutzeranmeldung eine Multi-Faktor-Authentifizierung verlangen
5. **Protokolle prüfen** - Prüfen Sie die in Ihrer Installation verfügbaren Audit- und Diagnoseprotokolle
6. **Clients aktuell halten** - Sicherheitspatches zeitnah einspielen

### Sicherheitsmaßnahmen für Headscale

1. **Serverbetriebssystem härten** - CIS Benchmarks befolgen und unnötige Dienste abschalten
2. **Let's Encrypt verwenden** - Verwaltung von TLS-Zertifikaten automatisieren
3. **fail2ban einsetzen** - Brute-Force-Versuche unterbinden
4. **Regelmäßig sichern** - Automatische Datenbanksicherungen an einem separaten Speicherort ablegen
5. **Zeitnah aktualisieren** - Headscale-Veröffentlichungen auf Sicherheitspatches prüfen
6. **Netzwerk segmentieren** - Headscale-Server in einem Verwaltungs-VLAN isolieren
7. **Firewall aktivieren** - Nur erforderliche Ports freigeben (443, 3478/udp)

______

## Fazit

Wählen Sie **Tailscale** für einen verwalteten Koordinierungsdienst oder **Headscale**, wenn Sie Koordinierung und Wiederherstellung selbst übernehmen möchten. Entscheiden Sie anhand der benötigten Funktionen und der Datenpfade Ihrer Geräte. Testen Sie vor dem Wechsel eine repräsentative Verbindung aus jedem Netzwerk.

______

## Quellen und Ressourcen

1. [Offizielle Tailscale-Website](https://tailscale.com/)
2. [Tailscale-Dokumentation](https://tailscale.com/kb/)
3. [Offizielle Headscale-Dokumentation](https://headscale.net/)
4. [Headscale-Repository auf GitHub](https://github.com/juanfont/headscale)
5. [Offizielle WireGuard-Website](https://www.wireguard.com/)
6. [Tailscale-Blog: So funktioniert Tailscale](https://tailscale.com/blog/how-tailscale-works/)
7. [Zero-Trust-Architektur des NIST](https://csrc.nist.gov/publications/detail/sp/800-207/final)
8. [Technisches Whitepaper zu WireGuard](https://www.wireguard.com/papers/wireguard.pdf)
