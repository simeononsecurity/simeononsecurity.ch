---
title: "Postquantenkryptografie und RSA: Was migriert werden muss und was die Bereitstellung noch blockiert"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Vergleiche Quantenrisiken für RSA und AES, prüfe Schätzungen zu Angriffen auf RSA-2048 und plane eine Postquantenmigration mit Blick auf TLS, Herstellerunterstützung und FIPS 140-3."
genre: ["Kryptografie", "Cybersicherheit"]
tags: ["Postquantenkryptografie", "RSA", "ML-KEM", "ML-DSA", "TLS 1.3", "FIPS 140-3", "Kryptografiemigration"]
cover: "/img/cover/post-quantum-cryptography-rsa-migration.webp"
coverAlt: "Redaktionelle Illustration eines Rings und eines Gitters verbundener Punkte neben einem Halbleitergehäuse"
coverCaption: ""
---

**Postquantenkryptografie (PQC)** ersetzt Public-Key-Algorithmen, deren mathematische Grundlagen ein ausreichend leistungsfähiger Quantencomputer überwinden könnte. Die höhere Sicherheit entsteht durch den Wechsel des schwierigen Problems. RSA beruht auf der Schwierigkeit, eine große Zahl in ihre Faktoren zu zerlegen. **ML-KEM**, der NIST-Standard für den Postquanten-Schlüsselaustausch, beruht auf einem Gitterproblem, für dessen standardisierte Parameter kein praktikabler Angriff bekannt ist. Moderne symmetrische Verschlüsselung wie AES erfüllt einen anderen Zweck und bleibt Teil des Designs. [NIST-Überblick zu Postquantenkryptografie](https://www.nist.gov/cybersecurity/what-post-quantum-cryptography) · [NIST-Übergangsfahrplan](https://csrc.nist.gov/pubs/ir/8547/final)

**RSA-2048 ist theoretisch verwundbar. Am 3. Dezember 2026 gibt es keinen öffentlich bestätigten Bruch eines ordnungsgemäß erzeugten RSA-2048-Moduls.** Der Quantenalgorithmus existiert. Öffentliche Hardware-Demonstrationen sind noch weit von den fehlertoleranten Berechnungen entfernt, die ein vollständiger Angriff erfordern würde. KI-gestützte Forschung hat einige Schätzungen des erforderlichen Aufwands reduziert. Diese Fortschritte verdienen Aufmerksamkeit, auch wenn geeignete Hardware noch fehlt. [NIST-Übergangsfahrplan](https://csrc.nist.gov/pubs/ir/8547/final) · [BSI-Bewertung vom Dezember 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html) · [KI-gestützte Forschung zu RSA-2048-Schaltkreisen](https://arxiv.org/abs/2611.31158)

Beginne mit **Verbindungen, die Informationen übertragen, die heute gestohlen und später entschlüsselt werden könnten**. Stelle den Schlüsselaustausch auf jedem relevanten Netzwerkabschnitt um und migriere Authentifizierung und Signaturen anschließend auf eigenen Wegen. Für einige Bereitstellungen gibt es bereits Standards und Softwareunterstützung. Engpässe entstehen, wenn eine Anwendung die Einstellung verbirgt, ein Kommunikationspartner die Gruppe nicht aushandeln kann oder das erforderliche **FIPS-140-3-Modul** keinen zugelassenen Dienst für den Vorgang bietet.

## Wichtigste Erkenntnisse

- **RSA und elliptische Kurven haben dieselbe Quanten-Schwäche.** Größere RSA-Schlüssel erhöhen die klassische Sicherheitsmarge, lassen das Faktorisierungsproblem aber bestehen. Shors Algorithmus betrifft auch die diskreten Logarithmusprobleme hinter verbreiteten Diffie-Hellman- und elliptischen Kurvenschemata.
- **Ein künftiger Bruch von RSA-2048 würde weiterhin Zeit erfordern.** Veröffentlichte Schätzungen für hypothetische Maschinen reichen von Stunden bis Tagen. Architektur und Ressourcenannahmen unterscheiden sich stark. AES ist einer anderen Quantenbedrohung ausgesetzt: einer allgemeinen Beschleunigung der Schlüsselsuche.
- **Eine sichere Verbindung übernimmt mehrere kryptografische Aufgaben.** Eine TLS-Verbindung könnte den hybriden Schlüsselaustausch mit ML-KEM, ein RSA- oder ECDSA-Zertifikat und AES-GCM für Daten während der Übertragung verwenden. Jede Auswahl beantwortet eine andere Sicherheitsfrage.
- **FIPS 203 und FIPS 140-3 beantworten unterschiedliche Fragen.** Der erste Standard definiert ML-KEM. Der zweite deckt Validierungsanforderungen für ein bestimmtes Kryptografiemodul ab. Prüfe den zugelassenen Vorgang in der genauen Version, Plattform und Betriebsart, die du bewertest.
- **Nutze Nachweise aus der Aushandlung.** Ein Versionshinweis, der PQC-Unterstützung für Browser, Load-Balancer, VPN, Anwendung oder Server nennt, sagt wenig über eine Sitzung aus. Prüfe beide Endpunkte und den ausgewählten Algorithmus.
- **Schütze langlebiges Vertrauen schon jetzt.** Vertrauliche Datensätze haben kurzfristig Priorität, weil abgefangene Kopien erhalten bleiben. Plane auch Firmware, Zertifikatswurzeln und Artefaktsignaturen früh, weil der Austausch von Prüfschlüsseln Zeit kostet.

## Was macht Postquantenkryptografie stärker als RSA?

### Das schwierige Problem ändert sich

RSA verwendet ein Modul, das durch Multiplikation großer Primzahlen entsteht. Klassische Computer besitzen keine praktikable allgemeine Methode, um ein ordnungsgemäß erzeugtes RSA-Modul in empfohlener Größe zu faktorisieren. Ein **kryptanalytisch relevanter Quantencomputer**, manchmal CRQC abgekürzt, hätte genügend zuverlässige Quantenressourcen, um Shors Algorithmus mit echten kryptografischen Parametern auszuführen. Shors Algorithmus löst ganzzahlige Faktorisierung und diskrete Logarithmen im relevanten Quantenmodell in polynomieller Zeit. [NIST IR 8547, quantenverwundbare Algorithmen](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

Der Wechsel von RSA-2048 zu **RSA-3072** verbessert die klassische Sicherheitsmarge. NIST-Leitlinien zur Schlüsselverwaltung ordnen diesen Modulgrößen ungefähr 112 beziehungsweise 128 Bit klassische Sicherheitsstärke zu. Keine der Änderungen ersetzt die Annahme der schwierigen Faktorisierung. **ECDH, ECDSA und EdDSA** verwenden elliptische Kurven mit viel kleineren öffentlichen Schlüsseln, aber Shors Algorithmus betrifft auch ihr zugrunde liegendes Problem diskreter Logarithmen. [NIST-Leitlinien zur Schlüsselverwaltung](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**ML-KEM** wechselt zum Problem Module Learning With Errors. Man kann sich darunter eine große Sammlung strukturierter Gleichungen mit kleinen hinzugefügten Fehlern vorstellen. Die verborgenen Informationen aus den öffentlichen Daten wiederzugewinnen, erfordert ein anderes Problem als die Faktorisierung von RSA oder die Berechnung eines diskreten Logarithmus auf einer elliptischen Kurve. **ML-DSA** verwendet ebenfalls strukturierte Gitter, erfüllt aber eine andere kryptografische Aufgabe. **SLH-DSA** erstellt Signaturen mit Hashfunktionen und bietet eine zugelassene Signaturalternative aus einer anderen mathematischen Familie. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

### Was heutige Quantenprozessoren gezeigt haben

Ein **physisches Qubit** ist ein rauschbehaftetes Hardwareelement. Ein **logisches Qubit** kodiert Quanteninformationen über mehrere physische Qubits, sodass die Maschine Fehler während der Berechnung erkennt und korrigiert. Entscheidend ist, wie viele zuverlässige logische Operationen die Maschine bei einer großen Berechnung aufrechterhält. Eine rohe Qubit-Zahl lässt Fehlerraten, unterstützte Operationen und die nötige Ausführungszeit außer Acht. [NIST-Forschung zum fehlertoleranten Rechnen mit neutralen Atomen](https://www.nist.gov/publications/fault-tolerant-neutral-atom-architecture-universal-quantum-computation)

Im Dezember 2026 berichteten Forschende von Quantinuum über **Echtzeit-Fehlerdekodierung und universelle logische Operationen** auf Helios. Sie verwendeten einen Code, der acht logische Qubits in 30 physischen Qubits kodiert. Das Experiment zeigt eine Möglichkeit, Fehler während nützlicher Operationen in einem kleinen kodierten Block zu korrigieren. Eine vollständige Ausführung von Shor würde ein viel größeres System erfordern, das die nötigen logischen Operationen und die Fehlerkorrektur über die gesamte Berechnung aufrechterhält. Experimente mit kleinen Zahlen oder Schaltkreisen mit bekannten Ergebnissen belegen diese Fähigkeit nicht. [Quantinuum-Hardwarebericht](https://www.quantinuum.com/blog/quantinuum-demonstrates-real-time-decoding-with-universal-logic) · [Experimentelle Arbeit](https://arxiv.org/abs/2612.02257)

### Wie lange würde ein Quantenangriff auf RSA-2048 dauern?

**Polynomielle Zeit beschreibt, wie der Aufwand mit der Eingabegröße skaliert.** Bei einer bestimmten Schlüsselgröße muss die Maschine dennoch einen großen Schaltkreis ausführen. Die Dauer hängt davon ab, wie schnell sie Fehler korrigiert, logische Operationen ausführt und auf Messungen reagiert. Zusätzliche Hardware ermöglicht einem Entwurf, Teile der Arbeit parallel auszuführen. Verschiedene Entwürfe ergeben für dieselbe Schlüsselgröße unterschiedliche Schätzungen. [Shors Arbeit zur Faktorisierung](https://arxiv.org/abs/quant-ph/9508027) · [Googles Ressourcenschätzung für RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)

| Veröffentlichte Schätzung für ein RSA-2048-Modul | Modellierte physische Qubits | Geschätzte Laufzeit |
|---|---:|---:|
| Craig Gidney, Google Quantum AI, 2025 | Unter 1 Million rauschbehaftete Qubits | Unter einer Woche |
| Pappalardo und Kollegen, 2026, kompaktes Cat-Qubit-Design | Etwa 23.000 Cat-Qubits | 3,14 Tage |
| Pappalardo und Kollegen, 2026, schnelleres Cat-Qubit-Design | Etwa 611.000 Cat-Qubits | 1,25 Stunden |

Dies sind **Ressourcenschätzungen für vorgeschlagene Maschinen**. Beide Studien nehmen einen Fehlerkorrekturzyklus von 1 Mikrosekunde und eine Reaktionszeit der Steuerung von 10 Mikrosekunden an. Gidney verwendet einen Oberflächencode und eine Gate-Fehlerrate von 0,1 %. Die genannten Cat-Qubit-Konfigurationen setzen eine Phasenfehlerrate auf Schaltkreisebene von 0,05 % und keine Bitflips voraus. Rohe Qubit-Zahlen verschiedener Entwürfe messen keine gleichwertige Leistungsfähigkeit. Die Schätzungen geben an, wie lange eine Ausführung mit geeigneter Hardware dauern könnte. Sie sagen nicht voraus, wann diese Hardware bereitsteht. [Google-Ressourcenschätzung](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/) · [Ressourcenschätzungen für Cat-Qubits](https://arxiv.org/abs/2610.37839v2)

**Ein erfolgreicher Lauf zielt auf ein Modul.** Die Wiederherstellung des privaten Schlüssels eines wiederverwendeten RSA-Zertifikats beträfe alle Systeme, die denselben Schlüssel nutzen. Andere unabhängig erzeugte Schlüssel würden separate Angriffe erfordern. Frühere TLS-Sitzungen mit Forward Secrecy haben zudem eigene ephemere Austausche. Beachte diesen Unterschied bei der Bestandsaufnahme gemeinsam genutzter Zertifikatsschlüssel und älterer RSA-Schlüsseltransporte. [NIST SP 800-56B Rev. 2](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final) · [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

### Warum AES im Stack bleibt

**AES** schützt große Datenmengen mit einem geheimen Schlüssel, den beide Seiten teilen. Shor nutzt Faktorisierung und diskrete Logarithmen, die Mathematik hinter traditionellen Public-Key-Verfahren. Für AES ist **Grovers Algorithmus** die allgemeine Quantenbedrohung. Er verringert bei einer idealisierten Schlüsselsuche die Zahl der Versuche für einen `k`-Bit-Schlüssel von ungefähr `2^k` auf `2^(k/2)`. Das entspricht einer quadratischen Beschleunigung. Die Suchkosten wachsen weiterhin exponentiell mit der Schlüssellänge. [NIST-AES-Standard](https://csrc.nist.gov/pubs/fips/197/final) · [NIST-PQC-FAQ zu Grovers Algorithmus](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs)

| Symmetrische Verschlüsselung | Klassische vollständige Suche, Größenordnung der Versuche | Idealisierte Grover-Suche, Größenordnung der Abfragen |
|---|---:|---:|
| AES-128 | `2^128` | `2^64` |
| AES-192 | `2^192` | `2^96` |
| AES-256 | `2^256` | `2^128` |

Die rechte Spalte zählt **idealisierte Quantenabfragen** unter der Annahme eines zufällig gewählten Schlüssels sowie genügend bekanntem Klartext und Chiffrat zur Identifikation. Für eine Zeitschätzung musst du einen reversiblen AES-Schaltkreis und viele aufeinanderfolgende Iterationen mit Fehlerkorrektur berücksichtigen. NIST weist außerdem darauf hin, dass parallele große Suchläufe Grovers Vorteil gegenüber einer parallelen klassischen Suche verringern. AES-256 bietet eine größere Schlüsselsuchmarge, wenn dein Profil sie unterstützt oder verlangt. [NIST-PQC-FAQ zur praktischen Quantensuche](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs) · [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final)

**Beispiel:** Ein mit AES-256 verschlüsseltes Archiv hängt weiterhin davon ab, wie der Dienst seinen AES-Schlüssel schützt. Enthält das Archiv einen mit RSA verpackten Schlüssel, könnte ein künftiger RSA-Bruch den Schlüssel offenlegen und eine normale AES-Entschlüsselung erlauben. Behalte die symmetrische Verschlüsselung bei und priorisiere den verwundbaren **Schlüsselaustausch oder die Schlüsselverpackung** auf jedem Pfad. [NIST SP 800-56B Rev. 2, RSA-Schlüsseltransport](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final)

| Kryptografische Aufgabe | Heutiges Beispiel | Postquantenmigration |
|---|---|---|
| **Sitzungsschlüssel vereinbaren** | ECDHE, klassisches DH oder RSA-Schlüsseltransport in älteren Systemen | Verwende ein geprüftes Protokoll mit ML-KEM oder hybridem Schlüsselaustausch |
| **Identität oder Herkunft nachweisen** | RSA-PSS-, ECDSA- oder EdDSA-Signaturen | Plane kompatible ML-DSA- oder SLH-DSA-Signierung und -Prüfung |
| **Datenverkehr oder Dateien verschlüsseln** | AES mit geeignetem Modus, etwa AES-GCM für TLS | Behalte geeignete symmetrische Verschlüsselung bei und schütze die Vereinbarung und Speicherung ihrer Schlüssel |

*Zuerst das Bedrohungsmodell. Ermittle vor der Wahl eines Ersatzes, welcher Public-Key-Vorgang die Daten oder die Vertrauensentscheidung schützt.*

{{< figure src="public-key-and-symmetric-roles.webp" alt="Diagramm mit Schlüsselaustausch und Identitätsprüfung als getrennten Vorgängen, bevor AES die Anwendungsdaten schützt" >}}

## Warum migrieren, bevor ein Quantencomputer bereitsteht?

### Jetzt abfangen, später entschlüsseln

Eine dritte Partei, die verschlüsselte Austausche heute aufzeichnet, erhält **eine Kopie des Chiffrats und öffentlicher Handshake-Daten**. Wenn die Parteien ausschließlich traditionellen Public-Key-Schlüsselaustausch verwenden, gefährdet ein künftiger Quantenangriff auf den aufgezeichneten Handshake den übertragenen Datenverkehr. Auch ephemeres ECDHE, das Forward Secrecy gegen eine spätere Kompromittierung des langfristigen Signaturschlüssels bietet, hängt weiterhin von der Sicherheit des aufgezeichneten ephemeren Austauschs ab. Ein unterstützter **postquantenfähiger hybrider Handshake** verringert diese konkrete Gefährdung auf dem Abschnitt, auf dem beide Partner ihn aushandeln. [NIST-Übergangsfahrplan](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html)

**Veranschaulichendes Beispiel:** Eine Forschungsorganisation überträgt 2026 Untersuchungsergebnisse und Belege. Die Datensätze bleiben **15 Jahre**, bis 2041, vertraulich. Wenn Beschaffung, Austausch, Updates und Rollout-Tests **vier Jahre** dauern, ist die Bereitstellung 2030 abgeschlossen.

Vergleiche **Vertraulichkeitsdauer der Daten plus Migrationsvorlauf** mit der ungewissen Zeit bis zu einem praktikablen Angriff. Lange Beschaffungszyklen und langlebige Daten machen einen früheren Start wertvoller. [NIST IR 8547, Migrationszeitplan](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

| Daten oder Anlage | Erste Frage |
|---|---|
| **Patienten- oder Forschungsdaten** | Wie lange würde eine aufgezeichnete Übertragung noch sensible Informationen offenlegen? |
| **Backups und Exporte** | Welcher Public-Key-Mechanismus schützt gespeicherte AES-Datenschlüssel, und wer besitzt ältere Kopien? |
| **Firmware- und Boot-Vertrauen** | Wie lange akzeptieren eingesetzte Geräte die aktuelle Signaturwurzel, und wie erhalten sie eine neue? |
| **Kurzlebige öffentliche Inhalte** | Welche Sitzung überträgt neben dem öffentlichen Material Anmeldedaten oder authentifizierten Administrationsverkehr? |

### Signaturen haben einen anderen Zeitplan

Ein **Signaturschlüssel** schützt Integrität und Herkunft. Sobald ein Angreifer den privaten Signiervorgang aus dem öffentlichen Schlüssel ableiten oder nachbilden kann, könnte ein verwundbarer Prüfer ein gefälschtes Firmware-Image oder Zertifikat akzeptieren. Geräte, die ein Jahrzehnt eingesetzt bleiben, brauchen einen praktikablen Weg, neue Prüfalgorithmen und Vertrauensanker zu installieren. Aktuelle Firmware-Signaturen verdienen Aufmerksamkeit, selbst wenn die Firmware keine privaten Daten enthält. [NIST-Übergangsfahrplan](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [NSA-Ressourcenportal zu Postquantenkryptografie](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Durchgespieltes Beispiel:** Eine Flotte prüft Firmware mit einem Schlüssel, der im ersten Bootloader-Schritt fest hinterlegt ist. Ein neuer Signierer auf dem Build-Server ändert die nächste Signatur, aber die Flotte braucht weiterhin einen kompatiblen Prüfer und Vertrauensanker. Entwickle und teste **das Update des Prüfers, bevor du den alten Signierer abschaltest**. Bewahre signierte Wiederherstellungspakete auf und prüfe das Downgrade-Verhalten, auch wenn ein Gerät mehrere Update-Zyklen verpasst.

{{< youtube id="TRp1TyHHvoI" title="Hat KI gerade die Verschlüsselung geknackt?" enable="true" >}}

## NIST-Standards und was jeder ersetzt

**FIPS 203** spezifiziert ML-KEM, einen modulgitterbasierten **Mechanismus zur Schlüsselverkapselung**. Eine Seite verwendet den öffentlichen Verkapselungsschlüssel des Kommunikationspartners, um ein Chiffrat und ein gemeinsames Geheimnis zu erzeugen. Der Partner gewinnt dasselbe Geheimnis mit seinem privaten Entkapselungsschlüssel zurück. Ein authentifiziertes Protokoll leitet anschließend Verkehrsschlüssel aus dem gemeinsamen Material ab und verwendet symmetrische Verschlüsselung für Anwendungsdaten. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [NIST SP 800-227, Empfehlungen für KEMs](https://csrc.nist.gov/pubs/sp/800/227/final)

| ML-KEM-Parametersatz | Verkapselungsschlüssel | Chiffrat |
|---|---:|---:|
| **ML-KEM-512** | 800 Byte | 768 Byte |
| **ML-KEM-768** | 1.184 Byte | 1.088 Byte |
| **ML-KEM-1024** | 1.568 Byte | 1.568 Byte |

*Alle drei Parametersätze geben ein gemeinsames Geheimnis mit 32 Byte aus. NIST empfiehlt ML-KEM-768 im IR 8547 als allgemeine Standardeinstellung. Folge dem genannten Profil, wenn ein Vertrag oder eine maßgebliche Richtlinie einen anderen Satz verlangt.* [FIPS 203, Tabelle 3](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

**FIPS 204** spezifiziert ML-DSA für Signaturen. Ein Signierer verwendet einen privaten Schlüssel und veröffentlicht eine Signatur. Ein Prüfer kontrolliert die signierten Bytes mit dem öffentlichen Schlüssel. **FIPS 205** spezifiziert SLH-DSA, das Vielfalt auf Hashbasis und größere Signaturen bietet. Wähle nach Richtlinie, Signaturgröße, Signier- und Prüfleistung, Vertrauensmodell und Verfügbarkeit der Implementierung. [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

| ML-DSA-Parametersatz | Öffentlicher Schlüssel | Signatur |
|---|---:|---:|
| **ML-DSA-44** | 1.312 Byte | 2.420 Byte |
| **ML-DSA-65** | 1.952 Byte | 3.309 Byte |
| **ML-DSA-87** | 2.592 Byte | 4.627 Byte |

*Diese Größen beziehen sich auf rohe Schlüssel und Signaturen. Zertifikate und Protokollkodierungen fügen weitere Bytes hinzu.* [FIPS 204, Tabelle 2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) · [RFC 9881, ML-DSA-Zertifikatskennungen](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909, SLH-DSA-Zertifikatskennungen](https://www.rfc-editor.org/rfc/rfc9909.html)

**Algorithmusvielfalt** ist wichtig, weil ein neuer Befund zu strukturierten Gittern mehrere Mitglieder einer eingesetzten Algorithmusfamilie betreffen könnte. NIST wählte **HQC**, ein codebasiertes KEM, als künftige Alternative zu ML-KEM zur Standardisierung aus. Eine Auswahlankündigung ist ein Schritt auf dem Weg zum Standard. Nutze für die Beschaffung in Produktionsumgebungen veröffentlichte Standards und validierte Optionen, die deine Richtlinie erlaubt. [NIST-Auswahl von HQC](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

## Hybrides TLS, SSH, VPN und Zertifikatsunterstützung

### Was hybrides TLS schützt

**RFC 10024** definiert drei hybride Schlüsselvereinbarungsgruppen für TLS 1.3. Die häufig eingesetzte Gruppe `X25519MLKEM768` kombiniert ephemeres X25519-Diffie-Hellman mit ML-KEM-768. TLS verbindet beide Geheimnisse mit dem in RFC 9954 beschriebenen Verfahren. Der vorgesehene Schutz bleibt bei Ausfall einer Komponente bestehen, sofern die andere sicher bleibt und Protokoll und Implementierung ihre Annahmen erfüllen. Eine Fallback-Richtlinie für den Hybridbetrieb muss dennoch getestet werden. Eine Verbindung, die nur X25519 auswählt, enthält keinen ML-KEM-Beitrag. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [RFC 9794, hybride Terminologie](https://www.rfc-editor.org/rfc/rfc9794.html)

**Schlüsselaustausch und Authentifizierung werden getrennt ausgehandelt.** Ein Dienst mit RSA-basiertem Zertifikat profitiert beim passiven Aufzeichnen der Sitzung weiterhin vom hybriden Schlüsselaustausch. Eine klassische Handshake-Signatur oder Zertifikatskette bleibt für die Bewertung eines künftigen Angreifers wichtig, der mit der Verbindung interagiert oder einen Server imitiert. Erfasse ausgehandelte Gruppe, Handshake-Signatur und Zertifikatskette als getrennte Felder. [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="tls-hybrid-key-share-bytes.webp" alt="Diagramm mit 32 Byte großen X25519-Anteilen und X25519MLKEM768-Anteilen von 1.216 Byte beim Client und 1.120 Byte beim Server" >}}

| TLS-Schlüsselaustauschgruppe | Client-Anteil | Server-Anteil |
|---|---:|---:|
| **X25519** | 32 Byte | 32 Byte |
| **X25519MLKEM768** | 1.216 Byte | 1.120 Byte |
| **SecP256r1MLKEM768** | 1.249 Byte | 1.153 Byte |
| **SecP384r1MLKEM1024** | 1.665 Byte | 1.665 Byte |

*Der Vergleich verwendet die Rohgrößen der Key-Share-Nutzdaten.* Der X25519-Hybrid fügt gegenüber dem einzelnen X25519-Anteil **1.184 Byte auf Clientseite** und **1.088 Byte auf Serverseite** hinzu. Erweiterungen, weitere angebotene Anteile, Zertifikatsketten und Transportheader verursachen zusätzliche Kosten. [Kodierung der TLS-1.3-Key-Shares](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, Größen hybrider Anteile](https://www.rfc-editor.org/rfc/rfc10024.html)

### Wo die Bereitstellung scheitert

**Verbindungsgröße und Latenz** müssen getrennt gemessen werden. Ein größeres ClientHello erstreckt sich manchmal über mehrere TCP-Segmente. Bei QUIC hängt die Größe des Hellos mit der UDP-Datagrammgröße und dem Verstärkungslimit des Servers vor der Adressvalidierung zusammen. Ältere Proxys oder Inspektionsgeräte könnten größere Nachrichten oder unbekannte Gruppen falsch behandeln. Miss **Erfolgsrate, ausgehandelte Gruppe, Handshake-Latenz, Wiederholungen und CPU** in normalen und eingeschränkten Netzwerken. Ein größerer Anteil allein sagt weder etwas über die Round-Trip-Kosten noch den anhaltenden Durchsatz aus. [QUIC-Transport, RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) · [TLS für QUIC, RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html)

Teste **vollständige und fortgesetzte Sitzungen** getrennt und berücksichtige 0-RTT, wenn dein Dienst frühe Daten annimmt. Frühe Daten verwenden Schlüssel, die aus einem vorab geteilten Schlüssel abgeleitet werden, bevor der Server einen neuen Anteil beisteuert. Ein vollständiger Handshake mit Hybridgruppe zeigt, welcher Austausch den vollständigen Handshake geschützt hat. Prüfe den Fortsetzungsmodus getrennt, wenn du den Abdeckungsgrad bestimmst. [TLS 1.3, vollständiger Handshake, Fortsetzung und 0-RTT](https://www.rfc-editor.org/rfc/rfc9846.html)

**OpenSSL 3.5** führte ML-KEM, ML-DSA und SLH-DSA ein und änderte das TLS-Standardverhalten, sodass hybride Gruppen bevorzugt werden. Die OpenSSL-Release-Notes beschreiben, dass standardmäßig sowohl `X25519MLKEM768` als auch `X25519` angeboten werden. Eine Anwendung könnte eine eigene Bibliothek mitbringen, die Gruppenliste fest einstellen, einen anderen Provider laden oder Verbindungen an einem Proxy beenden. Prüfe das Ergebnis des laufenden Dienstes für typische Verbindungen. [OpenSSL-3.5-Release-Notes](https://www.openssl-library.org/news/openssl-3.5-notes/) · [OpenSSL-Dokumentation zu unterstützten Gruppen](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/)

**Browserunterstützung ist nur die eine Hälfte einer TLS-Bereitstellung.** Chrome 131 wechselte vom Kyber-Hybridentwurf zur endgültigen ML-KEM-Variante mit einer anderen TLS-Gruppenkennung. Am 3. Dezember 2026 meldete Mozilla Postquantenschutz bei **52 % der von Firefox gestarteten TLS-Handshakes** und nannte die begrenzte Serververbreitung als Einschränkung. Miss, welcher Anteil der Sitzungen auf deinem Dienst hybriden Schlüsselaustausch aushandelt. [Chromes Wechsel zu ML-KEM](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) · [Mozilla-Update zum Postquanten-Rollout](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)

**OpenSSH 9.9** ergänzte `mlkem768x25519-sha256`, und **10.0** machte das Schema zur Standardwahl. Beide Kommunikationspartner brauchen weiterhin eine kompatible Konfiguration. OpenSSH **10.1** warnt standardmäßig, wenn dem ausgewählten Schlüsselaustausch Postquantenschutz fehlt. [OpenSSH-Unterstützung für Postquantenkryptografie](https://www.openssh.org/pq.html) · [RFC 10042, informative Spezifikation für hybriden SSH-Schlüsselaustausch](https://www.rfc-editor.org/rfc/rfc10042.html)

Prüfe **SSH-Host- und Benutzerauthentifizierung** getrennt. OpenSSH 10.6 aktivierte den hybriden Signaturalgorithmus `ssh-mldsa44-ed25519`, und 10.6p2 erlaubte ihn als CA-Signaturalgorithmus. Ein Update nur des Schlüsselaustauschs lässt die bestehende Vertrauenskonfiguration für Hosts und Benutzer unverändert. [OpenSSH-Release-Notes für 10.6 und 10.6p2](https://www.openssh.org/releasenotes.html#10.6p2)

**VPN-Bereitstellungen** erfordern eigene Prüfungen für das genaue Protokoll und die Kommunikationspartner. IKEv2 verfügt über ein Framework für mehrere Schlüsselaustausche sowie eine andere Erweiterung zum Mischen eines postquantenfähigen vorab geteilten Schlüssels. Die RFCs beschreiben Protokollfunktionen. Welche Optionen dein VPN bietet, hängt von Gateway, Client, Bereitstellung, ausgewählten Algorithmen, Hardware-Offload und plattformspezifischem Kryptografiemodul ab. [RFC 9370, mehrere IKEv2-Schlüsselaustausche](https://www.rfc-editor.org/rfc/rfc9370.html) · [RFC 8784, postquantenfähige IKEv2-PSKs](https://www.rfc-editor.org/rfc/rfc8784.html)

{{< youtube id="lpC1oMiHrYw" title="Die NSA hat gerade eine dringende Warnung zur Verschlüsselung ausgesprochen" enable="true" >}}

### Ein sicher wirkender Endpunkt kann einen klassischen Abschnitt verbergen

**Beispiel:** Ein Vorteilsportal handelt hybrides TLS von einem Browser bis zum CDN-Edge aus. Das CDN beendet die Browserverbindung und öffnet anschließend eine neue Verbindung zum Ursprung des Portals. Eine Aufzeichnung der Verbindung zwischen Edge und Ursprung, die nur klassisches ECDHE verwendet, bleibt anfällig für spätere Entschlüsselung, wenn ein Angreifer die nötigen Quantenfähigkeiten erhält. Prüfe die Einstellungen von Edge und Ursprung und beziehe bei Bedarf Datenbankverkehr, Backups und weitere nachgelagerte Pfade ein. [Cloudflare-Einstellungen für TLS zum Ursprung](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) · [TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="post-quantum-edge-to-origin.webp" alt="Diagramm mit getrennten TLS-Sitzungen von Browser zu Edge und von Edge zum Ursprung, wobei nur der erste Abschnitt hybriden Schlüsselaustausch aushandelt" >}}

### Zertifikatsunterstützung erfordert eine eigene Migration

**X.509-Algorithmuskennungen** ermöglichen Software, den Algorithmus eines Zertifikats zu kodieren und zu erkennen. RFC 9881 definiert Kennungen für ML-DSA, RFC 9909 behandelt SLH-DSA und RFC 9935 ML-KEM-Schlüssel zur Schlüsselverkapselung. Eine veröffentlichte Kennung ist nur ein Baustein. Ausgabevorgaben, Trust Stores, CA-Werkzeuge, vertrauende Systeme, Sperrprüfungen, Testinfrastruktur und Clients mit älteren Betriebssystemen bestimmen den tatsächlichen Bereitstellungsrahmen. Weise Registrierung, Erneuerung, Sperrung und Wiederherstellung in der realen Flotte nach, bevor du ein neues Zertifikatsprofil verpflichtend machst. [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909](https://www.rfc-editor.org/rfc/rfc9909.html) · [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html)

## Warum die FIPS-140-3-Validierung länger dauert als Softwareunterstützung

**FIPS 203 wurde im August 2024 endgültig verabschiedet.** Bibliotheksunterstützung, ein Modulvalidierungszertifikat für die Implementierung und Produktunterstützung in einer zugelassenen Konfiguration sind getrennte Meilensteine. Wenn die Richtlinie alle drei verlangt, bestimmt der letzte den Bereitstellungstermin. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 140-3](https://csrc.nist.gov/pubs/fips/140-3/final) · [NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program)

| Nachweis | Was dir der Nachweis sagt |
|---|---|
| **FIPS 203, 204 oder 205** | Den von NIST standardisierten Algorithmus und die Parametersätze |
| **Cryptographic Algorithm Validation Program (CAVP)** | Die getestete Algorithmusimplementierung erfüllt die geltenden Anforderungen |
| **CMVP-Modulzertifikat** | Ein definiertes Kryptografiemodul erfüllte unter dokumentierten Bedingungen die FIPS-140-Anforderungen |
| **Konfigurationshandbuch des Herstellers und Laufzeitnachweis** | Deine Produktversion ist mit dem Modul verbunden und führt den erforderlichen Vorgang in der zugelassenen Konfiguration aus |

**Modulgrenzen** erklären einen großen Teil des Unterschieds. Ein Labor untersucht ein bestimmtes Modul, einschließlich Rollen, Diensten, Verwaltung sensibler Sicherheitsparameter, Selbsttests und Betriebsumgebung. Das Cryptographic Module Validation Program prüft die Laborunterlagen. Ein Zertifikat kann einen Vorbehalt enthalten, nur bestimmte Versionen abdecken oder einen Dienst aufführen, den die nutzende Anwendung nie aufruft. Die **Security Policy** des Moduls beschreibt die Bereitstellungsbedingungen. Die Integrationsdokumentation des Herstellers sollte erklären, wie das Produkt sie erfüllt. [NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program) · [CMVP-Verwaltungshandbuch](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/cmvp-fips-140-3-management-manual)

**Die Kennung der Hybridgruppe ist im zugelassenen Modus wichtig.** RFC 10024 platziert das gemeinsame ML-KEM-Geheimnis in `X25519MLKEM768` an erster Stelle. Bei `SecP256r1MLKEM768` und `SecP384r1MLKEM1024` kommt das ECDHE-Geheimnis zuerst. Die in der RFC beschriebene zugelassene hybride Ableitung erfordert für das erste Schema eine zertifizierte Implementierung. Prüfe die Sicherheitsrichtlinie des Moduls und zusätzliche Vorgaben deiner Organisation zu beiden Komponenten. [RFC 10024, Abschnitt 5](https://www.rfc-editor.org/rfc/rfc10024.html#section-5)

### Was die öffentlichen Daten zeigen

**OpenSSL 3.5** lieferte PQC-Unterstützung im April 2025 aus. Das NIST-Zertifikat **OpenSSL FIPS Provider 3.5.9 Nr. 5586** nennt den **13. November 2026** als erste Validierung und führt zugelassene ML-KEM-, ML-DSA- und SLH-DSA-Dienste auf. Zwischen der ersten Bibliotheksversion und diesem Modulzertifikat liegen ungefähr 19 Monate. Um den Zeitraum zuzuordnen, brauchst du getrennte Nachweise für Herstellerentwicklung, Labortests und die Dauer der CMVP-Prüfung. [Ankündigung der OpenSSL-3.5-Version](https://www.openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [CMVP-Zertifikat Nr. 5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) · [Sicherheitsrichtlinie des Moduls](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5586.pdf)

Das **Sansec-HSM-Kryptografiemodul, Zertifikat Nr. 5503**, nennt den **25. August 2026** als erste Validierung und führt zugelassene Vorgänge für diese drei Algorithmusfamilien auf. Bei der Beschaffung geht es darum, ein validiertes Modul zu finden, das den **genauen Vorgang, die Integration und die Umgebung** deines Produkts abdeckt. Ein zugelassener Signiervorgang in einem HSM erfordert zum Beispiel weiterhin eine kompatible Zertifizierungsstelle und ausreichende Anwendungsunterstützung. [CMVP-Zertifikat Nr. 5503](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5503)

NIST verwendete ein **zeitlich begrenztes Übergangsvalidierungsprogramm** für geeignete ältere Anträge mit einer Zertifikatslaufzeit von zwei Jahren und einem festgelegten Folgeverfahren. Der ursprüngliche Einsendeschluss lag vor dem 1. Januar 2024, der Benachrichtigungsschluss vor dem 1. Oktober 2024. Ein neues PQC-Modul im Jahr 2026 benötigt einen aktuellen Weg nach den geltenden CMVP-Regeln. Bitte Hersteller um das tatsächliche Zertifikat oder den Status, den erwarteten Geltungsbereich und die Zielplattform. [Programmatische CMVP-Übergänge](https://csrc.nist.gov/projects/cryptographic-module-validation-program/programmatic-transitions) · [Module im Verfahren](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list)

{{< figure src="pqc-module-to-production-dependencies.webp" alt="Diagramm mit Algorithmusstandard, getesteter Implementierung, Modulzertifikat, Produktintegration und ausgehandelter Produktionsverbindung" >}}

### Was du den Hersteller vor dem Kauf fragen solltest

1. **Bestimme den genauen Build.** Fordere Produkt-Build, Version des Kryptografiemoduls, Zertifikatsnummer und die von der Sicherheitsrichtlinie abgedeckten Plattformen an.
2. **Prüfe den konkreten Dienst.** Frage, welche zugelassenen Vorgänge ML-KEM-Verkapselung und -Entkapselung, Schlüsselaustausch in der gewählten Hybridgruppe oder Signatur und Prüfung abdecken.
3. **Fordere Laufzeitnachweise an.** Frage, wie du den zugelassenen Modus und die ausgehandelte Gruppe prüfst. Kontrolliere beide Endpunkte und alle TLS-Terminierungspunkte dazwischen.
4. **Prüfe Vorbehalte.** Bestätige relevante Beschränkungen für Entropiequellen, externe Schlüssel, Parametersätze, zugelassene Betriebsumgebungen und Updates.
5. **Plane Verzögerungen ein.** Wenn die benötigte Kombination noch geprüft wird, verfolge eine Beschaffungs- oder Bereitstellungsabhängigkeit. Nutze in der Produktion eine regelkonforme Konfiguration und bereite Kompatibilitätstests dort vor, wo deine Richtlinie sie erlaubt.

**Beispiel:** Ein regulierter Kunde verlangt FIPS 140-3 für ein Gateway. Der Hersteller zeigt ein Zertifikat für einen anderen Modul-Build und einen Screenshot des hybriden Schlüsselaustauschs auf einem Test-Build. Fordere das Zertifikat und die Sicherheitsrichtlinie für den **dem Kunden gelieferten Produktions-Build** an und überprüfe den tatsächlichen hybriden Dienst im zugelassenen Modus.

## Was staatliche Fristen im Dezember 2026 bedeuten

Der **endgültige NIST IR 8547** plant die Ausmusterung bestimmter quantenverwundbarer Signatur- und Schlüsselaustauschverfahren nach **2030** sowie deren Unzulässigkeit in NIST-Standards und -Richtlinien nach **2035**. Der Bericht nennt frühere Ziele für höher priorisierte Bundessysteme. Behandle diese Daten als Planungsfristen und Standardübergänge. Sie sagen nicht voraus, wann ein Quantenangriff praktikabel wird. [Endgültiger NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**Executive Order 14412 und OMB M-26-15** legen einen engeren US-Bundesfahrplan für die Migration fest. Die Executive Order setzt den 31. Dezember **2030** für Postquanten-Schlüsselaustausch und den 31. Dezember **2031** für Postquanten-Digitalsignaturen bei hochwertigen Bundeswerten und Systemen mit hohen Auswirkungen fest. Das OMB-Memorandum setzt die Migration für die erfassten Systeme um und nimmt nationale Sicherheitssysteme aus seinem Geltungsbereich aus. Prüfe vor der Verwendung eines Datums in Beschaffungs- oder Sanierungsplänen, welche Vorgabe gilt. [Executive Order 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) · [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

Abschnitt 6 der Anordnung weist NIST außerdem an, **CMVP-Prozesse zur Beschleunigung der Validierung zu überarbeiten**, und zwar innerhalb von 180 Tagen ab dem 22. Juni 2026. Die Anweisung, die Validierung zu beschleunigen, beseitigt die Projektabhängigkeit erst, wenn das benötigte Modulzertifikat und die Produktkonfiguration verfügbar sind. [Executive Order 14412, Abschnitt 6](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

**National Security Systems** folgen den geltenden Leitlinien von NSA und CNSS, darunter CNSA 2.0 für erfasste Einsätze. Am **2. Dezember 2026** forderte die NSA NSS-Eigentümer, Betreiber und Hersteller auf, die Migration sofort zu beschleunigen. Die Leitlinien heben Kryptografieinventare, TLS- und Vertrauensabhängigkeiten, Beschaffung, validierte Produkte und Unterstützung künftiger Algorithmusänderungen hervor. Andere Organisationen sollten Fristen aus Verträgen, Vorschriften und der Lebensdauer der Daten ableiten. [NSA-Hinweis vom Dezember 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [NSA-PQC-Ressourcenportal](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

{{< youtube id="8cGDQRjm8xE" title="Tech-Giganten und NSA geben dringende Verschlüsselungswarnung heraus" enable="true" >}}

## Was neuere Forschung für die weitere Sicherheit bedeutet

### Was KI an der RSA-Bedrohung verändert hat

**KI hilft Forschenden bereits, bessere Schaltkreise zu finden.** Ein Preprint von Li und Kollegen vom November 2026 verwendet ein LLM, um verbesserte Entwürfe für die Quantenarithmetik in Shors Algorithmus zu suchen. Das Team berichtet von einem prognostizierten RSA-2048-Schaltkreis mit weniger als einer Milliarde Toffoli-Operationen, einer Art Quantengatter, mit der die Schaltkreiskosten erfasst werden. Die Arbeit überprüft Entwurfskomponenten und schätzt logischen Aufwand. Sie berichtet weder von der Ausführung des vollständigen Schaltkreises noch von der Wiederherstellung eines echten RSA-2048-Schlüssels. [Li und Kollegen, Quantenkompilierung für RSA-2048](https://arxiv.org/abs/2611.31158)

**KI-gestützte Forschung könnte den Quantenressourcenbedarf reduzieren oder helfen, eine klassische Abkürzung zu finden.** Das zweite Ergebnis würde die Bedrohung auch ohne Quantencomputer verändern. In ihrer Bewertung vom 3. Dezember fand die deutsche BSI anhand der verfügbaren Informationen keine unmittelbare, weit verbreitete Bedrohung für regulär eingesetzte Kryptografie. Die Behörde warnte, dass Fortschritte in KI-gestützter Mathematik bestehende Migrationsfristen verkürzen könnten. Bei einer Behauptung, RSA sei gebrochen, solltest du nach einem repräsentativen 2.048-Bit-Modul, unabhängig bestätigten Faktoren oder einem gültigen gleichwertigen Nachweis und ausgewiesenen Kosten suchen. Schwach erzeugte Schlüssel und verkleinerte Testfälle beantworten engere Fragen. [BSI-Risikobewertung](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

Dieselbe Grenze für Nachweise gilt für andere Primitive. Anthropic meldete im Juli 2026 einen verbesserten Angriff auf **sieben von zehn Runden von AES-128**. Vollständiges AES-128 verwendet alle zehn. Unabhängig davon fand das britische NCSC keine praktische Bedrohung für die standardisierten Verfahren **ML-KEM oder ML-DSA** durch neuere theoretische Arbeiten zu Gitterproblemen und hielt an seinen Migrationsempfehlungen fest. Prüfe betroffenen Algorithmus, Parameter und Rechenmodell, bevor du eine Produktionsentscheidung änderst. [Anthropics Forschung zu Angriffen mit weniger AES-Runden](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) · [Britische NCSC-Bewertung zur Postquantenforschung](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)

### Was, wenn P gleich NP ist?

**P vs. NP ist eine offene Frage zur klassischen Berechnung.** Grob gesagt umfasst P Entscheidungsprobleme mit Lösungen in polynomieller Zeit. NP umfasst Entscheidungsprobleme, deren vorgeschlagene Lösungen sich in polynomieller Zeit prüfen lassen. Das Entscheidungsproblem der Faktorisierung fragt, ob eine Zahl einen nichttrivialen Faktor bis zu einer bestimmten Grenze besitzt. Einen vorgeschlagenen Faktor kann man leicht durch Division prüfen. Eine effiziente Methode für die Ja-Nein-Fragen würde es auch erlauben, die Grenzen einzugrenzen, bis ein Faktor gefunden ist. [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [Stephen Cooks formale Problemstellung](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)

**Ein konstruktiver, praktischer Nachweis für P = NP hätte Folgen über RSA hinaus.** Eine allgemeine effiziente Suche würde auch andere Public-Key-Annahmen und symmetrische Schlüssel gefährden, weil ein möglicher Schlüssel anhand bekannten Klartexts und Chiffrats leicht überprüfbar ist. Polynomielle Zeit allein gibt keine praktische Laufzeit für übliche Parametergrößen an. Ein Beweis für P ≠ NP würde eine Trennung im schlimmsten Fall belegen und dennoch effiziente Faktorisierung oder Angriffe auf bestimmte kryptografische Probleme offenlassen. Shors Algorithmus zeigt bereits, warum die Quantenbedrohung für RSA keine Lösung dieser klassischen Frage voraussetzt. [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [Goldreich zur Komplexität in der Kryptografie](https://www.wisdom.weizmann.ac.il/~oded/PDF/cc-cry.pdf) · [Shors Originalarbeit](https://arxiv.org/abs/quant-ph/9508027)

**Sicherheit hängt von einer Bestandsaufnahme über Organisationsgrenzen hinweg ab.** Eine Geschäftstransaktion könnte über Browser, verwaltete Gateways, SaaS-Drittanbieter und Speicher laufen. Browser-Releases, verwaltete Dienste und Netzwerkgeräte folgen getrennten Zeitplänen. Erfasse an jeder Grenze Verantwortliche und Nachweise und plane Verlängerungs- und Austauschmeilensteine in Lieferantenverträgen ein.

**Algorithmusagilität braucht eine operative Definition.** Eine konfigurierbare Algorithmenliste hilft, wenn ein neues Primitiv auftaucht. Die Flotte braucht weiterhin Kapazität, Bibliotheken, Vertrauensanker, Überwachung und Wiederherstellungsverfahren für einen sicheren Wechsel. Definiere Agilität als **nachgewiesene Fähigkeit, ein neues zugelassenes Profil zu testen, bereitzustellen, zu messen und zurückzunehmen**. Lass alte Algorithmen nur dort verfügbar, wo es die Richtlinie erlaubt, und dokumentiere die Ausmusterung von Ausnahmen. Ein Feature-Flag ohne Bereitstellungsnachweis ist ein schwaches Signal für Bereitschaft. [NIST-Übergangsfahrplan](https://csrc.nist.gov/pubs/ir/8547/final) · [NSA-PQC-Ressourcenportal](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Konzentration schafft Dringlichkeit, verlangt aber keinen überhasteten Austausch.** Hybrider Schlüsselaustausch mindert die Gefährdung durch eine überraschende Schwäche. Unabhängige mathematische Ansätze wie hashbasierte Signaturen geben Verteidigern mehr Optionen, wenn Richtlinien und Produkteinschränkungen es erlauben. Der gleichzeitige Wechsel mehrerer Vertrauensabhängigkeiten erhöht das Ausfallrisiko. Migriere anhand validierter Netzwerkpfade und Prüfkette und weise jeder Ausnahme Verantwortliche zu. [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

{{< youtube id="1rQEGKjcVEM" title="Bankverschlüsselung ist nicht geknackt! - Computerphile" enable="true" >}}

## Ein Bereitstellungsplan mit messbaren Prüfungen

### 1. Erfasse kryptografische Entscheidungen

Erfasse **jeden unterstützten Endpunkt, Client, jedes Protokoll, jede Kryptografiebibliothek, Zertifikatskette, jeden Signierer, Schlüsselspeicher, jede Modulgrenze und Datenspeicherdauer**. Berücksichtige Aufgaben außerhalb des interaktiven Datenverkehrs, etwa Batch-Exporte, Dienstkonten, Offline-Backups, Geräte-Onboarding und Notfallwiederherstellung. Ermittle, wer das Kryptografieprofil für jeden Pfad festlegt. Erhebe einen Ausgangswert, bevor du Standardwerte änderst. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [OMB M-26-15, Leitlinien zu Inventar und Migration](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### 2. Teste hybride Vertraulichkeit auf einem kontrollierten Pfad

Wähle einen Dienst mit **langfristig sensiblen Datenströmen und Endpunkten, die du kontrollierst**. Beobachte, ob ein repräsentativer Client und Server die erwartete Gruppe aushandeln, und prüfe dann jeden TLS-Abschnitt. Füge dem Test einen älteren Client, eine eingeschränkte Verbindung und einen Vermittler hinzu. Erfasse Gruppe, Erfolgsrate, p95-Handshake-Zeit, Fehler und Wiederherstellungsverhalten. Kennzeichne, was du gemessen hast und mit welchen Softwareversionen. Teste bei Bedarf die zugelassene Konfiguration separat. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

### 3. Teste Vertrauen und Signaturen getrennt

Erfasse **Signierer und Prüfer** für Zertifikate, Software, Firmware, Bootvorgänge, Paket-Repositories und intern signierte Datensätze. Teste neue Signaturen in einer Staging-Umgebung auf allen vorgesehenen Prüfern, auch auf älterer Hardware und Offline-Wiederherstellungswerkzeugen. Erstelle einen Übergangsplan für Schlüssel, Vertrauensanker und historische signierte Objekte. Beachte bei zustandsbehafteten hashbasierten Signaturen die geltenden Anforderungen an Zustandsverwaltung oder verwende eine zugelassene Alternative, die zum Ablauf passt. [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

### 4. Lege einen Ausstiegsplan für nicht unterstützte Software fest

Verfolge für jede Abhängigkeit ohne Unterstützung **Verantwortliche, Herstellermeilenstein, Richtlinienauswirkung, betroffene Daten und Austauschdatum**. Gib jeder Ausnahme ein Ablaufdatum und einen messbaren Grund für den Abschluss. Eine fest kodierte Kryptografiegrenze in einem Produkt mit mehreren verbleibenden Betriebsjahren hat Beschaffungspriorität.

| Migrationsprüfung | Sinnvolle Nachweise |
|---|---|
| **Interoperabilität** | Testergebnisse mit der ausgewählten Gruppe oder Signatur für jedes erforderliche Kommunikationspartnerpaar |
| **Leistung** | Verbindungserfolg, p95-Latenz, Wiederholungen, CPU und relevantes Transportverhalten vor und nach der Änderung |
| **Konformität** | Genaues aktives Zertifikat, Sicherheitsrichtlinie, Dienst, Betriebsumgebung und Ergebnis im zugelassenen Modus |
| **Vertrauensfortbestand** | Nachgewiesene Registrierung, Erneuerung, Sperrung, Firmware-Wiederherstellung und Rücknahmeverhalten |
| **Legacy-Ausnahmen** | Benannte Verantwortliche, erlaubtes Ausweichprofil, Umfang und Ausmusterungsdatum |

**Der nächste Schritt:** Wähle den Netzwerkpfad, der deine am längsten sensiblen Daten überträgt. Ermittle auf jedem Abschnitt die aktive Gruppe zum Schlüsselaustausch. Wenn der Pfad klassisch bleibt, finde heraus, ob der erste Engpass ein Kommunikationspartner, eine Produkteinstellung, ein Protokoll oder eine Validierungsanforderung ist. Plane die Migration von Signaturen und Vertrauensankern parallel. Beide Pläne brauchen Nachweise aus dem laufenden System, bevor du sie abschließt.

Hintergrund zu Hardware und Berechnungsmodell bietet der [Überblick zu Quantencomputern und Cybersicherheit](/articles/the-future-of-quantum-computing-in-cybersecurity/).

## Quellen

### NIST-Standards, Validierung und Migrationsrichtlinien

- [FIPS 203, ML-KEM-Schlüsselverkapselung](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204, digitale ML-DSA-Signaturen](https://csrc.nist.gov/pubs/fips/204/final)
- [FIPS 205, digitale SLH-DSA-Signaturen](https://csrc.nist.gov/pubs/fips/205/final)
- [FIPS 140-3, Sicherheitsanforderungen für Kryptografiemodule](https://csrc.nist.gov/pubs/fips/140-3/final)
- [NIST SP 800-227, Empfehlungen für Schlüsselverkapselungsverfahren](https://csrc.nist.gov/pubs/sp/800/227/final)
- [Endgültiger NIST IR 8547, Übergang zu Postquantenkryptografie-Standards](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST-CMVP-Suche nach validierten Modulen](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search)
- [Executive Order 14412, Schutz des Landes vor fortgeschrittenen kryptografischen Angriffen](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [OMB M-26-15, Umsetzung der Migration zu Postquantenkryptografie](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### Internetstandards

- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 9954, hybrider Schlüsselaustausch in TLS 1.3](https://www.rfc-editor.org/rfc/rfc9954.html)
- [RFC 10024, postquantenfähige und traditionelle hybride TLS-Gruppen](https://www.rfc-editor.org/rfc/rfc10024.html)
- [RFC 10042, hybrider ML-KEM- und traditioneller SSH-Schlüsselaustausch](https://www.rfc-editor.org/rfc/rfc10042.html)
- [RFC 9881, ML-DSA für X.509](https://www.rfc-editor.org/rfc/rfc9881.html)
- [RFC 9909, SLH-DSA für X.509](https://www.rfc-editor.org/rfc/rfc9909.html)
- [RFC 9935, ML-KEM für X.509](https://www.rfc-editor.org/rfc/rfc9935.html)

### Quantenhardware und Kryptanalyse

- [Shors polynomielle Quantenalgorithmen für Faktorisierung und diskrete Logarithmen](https://arxiv.org/abs/quant-ph/9508027)
- [Gidneys Schätzung zur Faktorisierung von RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)
- [Pappalardo und Kollegen, Ressourcenschätzungen für RSA-2048 mit Cat-Qubits](https://arxiv.org/abs/2610.37839v2)
- [Brown und Kollegen, Echtzeit-Fehlerdekodierung auf einem Quantenprozessor](https://arxiv.org/abs/2612.02257)
- [Li und Kollegen, KI-gestützte Kompilierung für die Faktorisierung von RSA-2048](https://arxiv.org/abs/2611.31158)
- [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/)

### Weitere Videos

- [Hat KI gerade die Verschlüsselung geknackt?](https://www.youtube.com/watch?v=TRp1TyHHvoI)
- [Tech-Giganten und NSA geben eine DRINGENDE Verschlüsselungswarnung heraus: „IGNORIERE DAS NICHT“](https://www.youtube.com/watch?v=8cGDQRjm8xE)
- [Die NSA hat gerade eine dringende Warnung zur Verschlüsselung ausgesprochen…](https://www.youtube.com/watch?v=lpC1oMiHrYw)
- [Bankverschlüsselung ist nicht geknackt! - Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)
