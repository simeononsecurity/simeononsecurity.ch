---
title: "Was wäre, wenn RSA heute gebrochen würde?"
date: 2026-12-03
lastmod: 2026-12-03
draft: false
toc: true
description: "Erfahren Sie, was ein praktischer RSA-Angriff offenlegen würde, welche TLS-Sitzungen vertraulich blieben und wie Sie Zertifikate, Token und Signatursysteme wiederherstellen."
genre: ["Kryptografie", "Vorfallsreaktion"]
tags: ["RSA", "Kompromittierung kryptografischer Schlüssel", "TLS", "Forward Secrecy", "PKI", "Code-Signierung", "kryptografische Agilität"]
cover: "/img/cover/what-if-rsa-were-broken-today.webp"
coverAlt: "Ein zerbrochenes Keramikbauteil auf einer dunklen Leiterplatte mit blauen und bernsteinfarbenen Leiterbahnen."
coverCaption: ""
---

Wenn jemand eine zuverlässige und bezahlbare Methode zum Wiederherstellen privater RSA-Schlüssel aus gewöhnlichen öffentlichen Schlüsseln demonstrieren würde, müssten zwei Dinge sofort geprüft werden. **Aufgezeichnete Daten, die durch RSA-Schlüsseltransport geschützt wurden, könnten lesbar werden. Systeme, die RSA-Signaturen vertrauen, könnten gefälschte Identitäten, Token oder Updates akzeptieren.** Frühere TLS-Sitzungen mit ephemeralem Diffie-Hellman blieben gegen die alleinige Wiederherstellung von RSA-Schlüsseln vertraulich, sofern der Austausch sicher blieb und die Sitzungsschlüssel geheim blieben. [RFC 10015, veralteter TLS-Schlüsseltransport](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

Dies ist ein hypothetischer Vorfall. In seiner Bewertung vom 3. Dezember 2026 stellte das deutsche BSI anhand der verfügbaren Informationen keine unmittelbare, weitverbreitete Bedrohung für regulär eingesetzte Kryptografie fest. Die folgende Reaktion setzt eine unabhängig bestätigte Methode zur Wiederherstellung privater RSA-Schlüssel voraus, deren Kosten für die betroffenen Systeme relevant sind. Hintergrund dazu, wie ein Quantencomputer diesen Punkt erreichen könnte, finden Sie im [Leitfaden zur Post-Quanten-Migration](/articles/post-quantum-cryptography-rsa-migration/). [BSI-Bewertung vom Dezember 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

## Was würde als RSA-Bruch gelten?

Zuerst muss feststehen, **welche Schlüssel und Vorgänge das Ergebnis betrifft**. Ein öffentlicher RSA-Schlüssel enthält den Modulus. Wer einen korrekt erzeugten Modulus mit vertretbarem Aufwand faktorisiert, könnte die Fähigkeiten des privaten Schlüssels rekonstruieren. Das betrifft RSA-Verschlüsselung und RSA-Signaturen für die erfassten Schlüsselgrößen. Ein Bibliotheksfehler bei der Verarbeitung eines Verschlüsselungsmodus hätte einen engeren Umfang. Ein geleakter privater Schlüssel verweist auf Systeme, die denselben Schlüssel nutzen, und auf das Vertrauen, das dieser delegiert. [RFC 8017, RSA-Verschlüsselung und -Signaturen](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST SP 800-57 Teil 1, Schlüsselkompromittierung](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

| Gemeldetes Ergebnis | Vor dem Handeln festzustellen | Erste Reaktion |
|---|---|---|
| Ein privater Schlüssel wurde offengelegt | Wo derselbe Schlüssel und das dazugehörige Vertrauen wiederverwendet werden | Schlüssel ersetzen und betroffenes Vertrauen entfernen |
| Bibliotheks- oder Padding-Fehler | Welche Versionen, Vorgänge und Konfigurationen betroffen sind | Patch installieren, betroffenen Modus deaktivieren und Schlüsselrisiko bewerten |
| Praktische Wiederherstellung privater RSA-Schlüssel | Welche Schlüsselgrößen und üblichen Schlüsselverteilungen betroffen sind und welche Kosten pro Schlüssel entstehen | Entfernung betroffener RSA-Abhängigkeiten in Produkten planen |

Eine Stunde pro Schlüssel wäre für eine Zertifizierungsstelle, einen Token-Aussteller oder einen Update-Signer weiterhin relevant. Ein einziger vertrauenswürdiger Schlüssel könnte Tausende Systeme betreffen. Dieselben Kosten wirken sich anders auf unabhängig erzeugte Schlüssel aus, die über nicht verwandte Dienste verteilt sind. Fragen Sie nach **Ressourcen pro Schlüssel, Fehlschlagquote und Belegen für eine unabhängige Reproduktion**, bevor Sie eine Demonstration als Maß für eine großflächige Gefährdung behandeln. Eine Änderung des Paddings oder Hashes behebt keinen wiederhergestellten kompromittierten privaten RSA-Schlüssel. [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST-Leitlinien zur Schlüsselverwaltung](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Welcher frühere Datenverkehr würde lesbar?

### RSA-Schlüsseltransport in älterem TLS

Bei älterem TLS mit einem `TLS_RSA_*`-Schlüsselaustausch verschlüsselt der Client das Premaster Secret mit dem öffentlichen RSA-Schlüssel des Servers. Falls jemand den vollständigen Handshake und den verschlüsselten Datenverkehr aufgezeichnet hat, würde eine spätere Wiederherstellung des privaten RSA-Schlüssels das Material offenlegen, aus dem die Traffic Keys abgeleitet wurden. Als Datenchiffre könnte AES-256 gedient haben. Die Schwachstelle liegt darin, wie die Sitzung den AES-Schlüssel erhielt. **Ein heute erneuertes Serverzertifikat schützt frühere Mitschnitte nicht.** RFC 10015 stuft RSA-Schlüsseltransport in TLS 1.2 und DTLS 1.2 als veraltet ein. [RFC 10015, RSA-Schlüsseltransport](https://www.rfc-editor.org/rfc/rfc10015.html)

### Ephemeres Diffie-Hellman mit RSA-Authentifizierung

Bei einer TLS-1.2-Verbindung mit `ECDHE_RSA` richtet ephemeres Elliptic-Curve-Diffie-Hellman das gemeinsame Geheimnis ein, und RSA authentifiziert den Austausch. TLS 1.3 unterstützt ebenfalls RSA-Signaturen zur Authentifizierung, während vollständige Handshakes mit öffentlichen Schlüsseln einen separaten Schlüsselaustausch verwenden. Die alleinige Wiederherstellung des RSA-Signaturschlüssels würde das ephemere Geheimnis nicht aus einem Mitschnitt offenlegen. **Künftige Verbindungen sind einem Identitätsdiebstahl ausgesetzt, wenn Clients der kompromittierten Authentifizierung weiter vertrauen.** Ein Angreifer müsste sich den Clients auch als Endpunkt präsentieren können. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, Authentifizierung und Forward Secrecy](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="rsa-tls-retrospective-exposure.webp" alt="Zwei TLS-Pfade. RSA-Schlüsseltransport legt aufgezeichneten Datenverkehr nach Wiederherstellung des Serverschlüssels offen. Ephemeres Diffie-Hellman schützt früheren Datenverkehr gegen die alleinige RSA-Wiederherstellung, während künftige RSA-authentifizierte Sitzungen dem Identitätsdiebstahl ausgesetzt sind." caption="Vergleichen Sie Schlüsselaustausch und Authentifizierung für jede aufgezeichnete Verbindung." >}}

Diese Unterscheidung gilt für einen **ausschließlichen RSA-Bruch**. Ein Quantensystem, das Shors Algorithmus in ausreichendem Umfang ausführen könnte, bedrohte auch die diskreten Logarithmen des herkömmlichen Diffie-Hellman und elliptischer Kurven. Bewerten Sie wiederaufgenommene Sitzungen und Early Data getrennt von vollständigen Handshakes, weil sich ihre Eigenschaften beim Schlüsselaustausch unterscheiden. Eine Sitzung mit hybridem ML-KEM-Schlüsselaustausch hat eine andere Vertraulichkeitsabhängigkeit. Zertifikatskette und Handshake-Signaturen müssen trotzdem separat bewertet werden. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 9846, Wiederaufnahme und Early Data](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, hybride TLS-Gruppen](https://www.rfc-editor.org/rfc/rfc10024.html)

### Verschlüsselte E-Mails, Backups und Exporte

Bei gespeicherten Daten gilt eine ähnliche Trennung. Ein verschlüsseltes Archiv enthält oft AES-Chiffretext und eine für jeden Empfänger verpackte Kopie des Datenschlüssels. **Ein wiederhergestellter RSA-Empfängerschlüssel würde jede zugängliche ältere Kopie gefährden, die mit diesem Schlüssel verpackt wurde.** Prüfen Sie im Envelope- oder Schlüsselverwaltungsdatensatz den tatsächlich verwendeten Verpackungsalgorithmus. S/MIME und CMS unterstützen mehrere Verfahren. Das Dateiformat allein belegt daher keine Gefährdung. [RFC 8551, S/MIME](https://www.rfc-editor.org/rfc/rfc8551.html) · [RFC 9690, RSA-KEM in CMS](https://www.rfc-editor.org/rfc/rfc9690.html)

Wenn ein Dritter den alten verpackten Schlüssel und Chiffretext bereits besitzt, macht das erneute Verpacken Ihrer eigenen Kopie die Kopie des Dritten nicht unlesbar. Verwenden Sie für kontrollierte Daten neue Datenschlüssel mit einem unterstützten Verpackungsverfahren und verschlüsseln Sie erneut, falls bestehende Datenschlüssel offengelegt worden sein könnten. Wenden Sie Ihre Aufbewahrungsregeln auf Archive, unveränderliche Backups und aufbewahrte Incident-Belege an. [NIST SP 800-57 Teil 1, Schlüsselwiederherstellung und Kompromittierung](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Welche Identitäten wären nicht mehr vertrauenswürdig?

### Websites und Zertifizierungsstellen

Beginnen Sie mit dem **vollständigen Zertifizierungspfad**. Ein RSA-Leaf-Schlüssel authentifiziert eine bestimmte Website oder Namensgruppe. Ein kompromittierter CA-Schlüssel wirkt sich stärker aus, weil Clients Zertifikaten vertrauen, die unter der Autorität der CA ausgestellt wurden, vorbehaltlich der geltenden Namens- und Richtlinienbeschränkungen. Ein Leaf-Zertifikat mit elliptischem öffentlichen Schlüssel könnte weiterhin von einer RSA-Intermediate-CA oder einem RSA-Trust-Anchor abhängen. Prüfen Sie jeden Ausstellerschlüssel und die vom Client akzeptierte Handshake-Signatur. [RFC 5280, Validierung des Zertifizierungspfads](https://www.rfc-editor.org/rfc/rfc5280.html) · [RFC 9846, Zertifikatsauthentifizierung](https://www.rfc-editor.org/rfc/rfc9846.html)

Bei einem einzelnen kompromittierten Leaf sind meist ein neuer Schlüssel, Widerruf und Neuausstellung nötig. **Ein algorithmusweiter Bruch erfordert außerdem koordinierte Änderungen daran, was Clients und Trust Stores akzeptieren.** Ein neues Zertifikat mit betroffenem RSA würde die Abhängigkeit wiederherstellen. Bleibt die kompromittierte CA vertrauenswürdig, hindert der Austausch eines legitimen Websitezertifikats Clients nicht daran, ein anderes gültiges, von dieser CA ausgestelltes Zertifikat zu akzeptieren. Koordinieren Sie CA- und Trust-Store-Maßnahmen, testen Sie den Ersatzpfad auf der tatsächlichen Clientflotte und berücksichtigen Sie Systeme mit angepinnten Schlüsseln. [TLS-Basisanforderungen des CA/Browser Forum](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) · [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html)

{{< figure src="rsa-certificate-trust-path.webp" alt="Ein Client vertraut einer RSA-Root- und einer RSA-Intermediate-CA. Die Intermediate-CA signiert ein ECDSA-Leaf-Zertifikat, sodass die Verbindung auf Ebene des Ausstellers von RSA abhängt." caption="Der öffentliche Schlüsselalgorithmus des Leaf ist eine Abhängigkeit. Prüfen Sie auch die Ausstellerschlüssel und den Trust Anchor." >}}

### API-Token und Administratorzugriff

Eine API, die `RS256` akzeptiert, vertraut RSA-Signaturen über Token-Claims. Ließe sich der private Schlüssel des Ausstellers wiederherstellen, könnte ein gefälschtes Token die Signaturprüfung bei Diensten bestehen, die dem zugehörigen öffentlichen Schlüssel noch vertrauen. **Eine kurze Token-Laufzeit begrenzt die Gültigkeit eines gestohlenen Tokens.** Ein wiederhergestellter Schlüssel kann weiterhin Signaturen für neue Token erzeugen, solange Dienste ihn akzeptieren. Ermitteln Sie jeden Dienst, der dem Aussteller vertraut. Beenden Sie bei Bedarf die Akzeptanz des betroffenen Signaturschlüssels und Algorithmus und prüfen Sie bei API-Gateways und Anwendungen zwischengespeicherte Schlüssel. [RFC 7518, JOSE-Algorithmen](https://www.rfc-editor.org/rfc/rfc7518.html) · [RFC 8725, bewährte JWT-Verfahren](https://www.rfc-editor.org/rfc/rfc8725.html)

Auch SSH trennt Host- und Benutzerauthentifizierung vom Transportschlüsselaustausch. `rsa-sha2-256` und `rsa-sha2-512` verwenden RSA-Schlüssel mit stärkeren Hashfunktionen als das alte Signaturschema `ssh-rsa`. Die Wiederherstellung eines RSA-Schlüssels beträfe auch diese Signaturen. Prüfen Sie vertrauenswürdige Server-Hostschlüssel, Benutzerschlüssel und SSH-Zertifizierungsstellen, bevor Sie eine Umgebung als unbelastet einstufen. Geben Sie Clients einen verifizierten Weg, Ersatz-Hostschlüssel zu erhalten. [RFC 8332, RSA-Signaturen in SSH](https://www.rfc-editor.org/rfc/rfc8332.html) · [RFC 9142, SSH-Schlüsselaustausch](https://www.rfc-editor.org/rfc/rfc9142.html)

### Software, Firmware und langlebige Signaturen

Softwareupdates hängen von den Schlüsseln ab, die Clients erkennen. Vertraut ein Gerät einem betroffenen RSA-Signatur-Root-Schlüssel, ändert ein neuer Signer auf dem Build-Server zwar das nächste Release, aber nicht die Prüfregeln auf dem Gerät. Planen Sie, **wie installierte Verifizierer einen neuen Trust Anchor erhalten und alte Signaturen ablehnen**, bevor Sie sich auf den Ersatz verlassen. Sind alle zugelassenen Schlüssel für den Vertrauenswechsel kompromittiert, könnte die Wiederherstellung einen unabhängigen Verteilungs- oder Provisionierungskanal erfordern. [Spezifikation des Update Framework, Root-Schlüssel und Wiederherstellung](https://theupdateframework.github.io/specification/latest/)

Bewahren Sie für ein älteres Release bekannte gute Artefakte, Hashes, signierte Metadaten und unabhängige Aufzeichnungen auf. Ein Zeitstempel hilft nur, wenn seine eigene Vertrauenskette und die Zeitnachweise zuverlässig bleiben. Prüfen Sie die Quelle des Zeitstempels und die Validierungsrichtlinie für historische Signaturen. [RFC 3161, Zeitstempelprotokoll](https://www.rfc-editor.org/rfc/rfc3161.html) · [NIST-Leitlinien zur Schlüsselverwaltung](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## Was sollten Incident Responder zuerst tun?

### 1. Umfang bestätigen und Belege sichern

Behandeln Sie die erste Meldung als Hinweis auf einen Vorfall. Ermitteln Sie den betroffenen Vorgang, den Schlüsselgrößenbereich, die erforderlichen Ressourcen, die Demonstration und eine unabhängige Bewertung. Trennen Sie bestätigte Erkenntnisse der Organisation von offenen Fragen. Bewahren Sie **Handshake-Metadaten, Zertifikatsketten, Kennungen von Signaturschlüsseln, Versionen von Trust Stores, bekannte gute Artefakte und relevante Protokolle** auf. Beschränken Sie den Zugriff gemäß Ihrer Richtlinie zur Bearbeitung von Sicherheitsvorfällen. Historische Belege helfen bei der Bewertung des Vertraulichkeitsverlusts; aktuelle Konfigurationen zeigen das Risiko eines Identitätsdiebstahls. [NIST SP 800-61 Rev. 3, Reaktion auf Sicherheitsvorfälle](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

### 2. Maßnahmen nach Vertrauens- und Vertraulichkeitsrisiko ordnen

| Abhängigkeit | Zu erfassende Belege | Erste Eindämmungsmaßnahme |
|---|---|---|
| RSA-CA oder Signaturautorität | Vertrauenspfad, Verifizierer und delegierte Schlüssel | Widerruf oder Vertrauensentzug koordinieren und einen verifizierten Ersatz einrichten |
| RSA-Token-Signer | Schlüssel-IDs von Aussteller und Verifizierer, akzeptierte Algorithmen, Schlüsselverteilung | Betroffenen Signer nicht mehr akzeptieren und einen verifizierten Signaturpfad wiederherstellen |
| Älterer RSA-TLS-Schlüsseltransport | Ausgehandelte Sitzungen je Netzwerkverbindung und betroffene historische Schlüssel-IDs | RSA-Schlüsseltransport entfernen und Gefährdung gespeicherten Datenverkehrs bewerten |
| RSA-verpackter Datenschlüssel | Chiffretextkopien, Empfängerschlüssel und Aufbewahrung | Zugängliche Kopien schützen und offengelegtes Verschlüsselungsmaterial erneuern |
| Firmware- oder Paketsignatur | Trust Anchors der Geräte, Update-Richtlinie und Wiederherstellungsverfahren | Sicheren Vertrauenswechsel prüfen, bevor der betroffene Updatepfad wieder aufgenommen wird |

Prioritäten hängen davon ab, **welches Vertrauen die meisten Systeme erreicht und welcher Vertraulichkeitsverlust am schwersten rückgängig zu machen ist**. Auch bei einem Identitätsanbieter mit hybridem TLS-Austausch müssen die Token-Signaturschlüssel bewertet werden. Geben Sie einem älteren Gateway früh Priorität, wenn die übertragenen Daten noch jahrelang sensibel bleiben. Halten Sie Verantwortliche und erforderliche Belege für den Abschluss jeder Maßnahme fest. [NIST SP 800-57 Teil 1](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST-Leitlinien zur kryptografischen Agilität](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

### 3. Vertrauen ersetzen und das Ergebnis auf realen Pfaden prüfen

Wählen Sie Ersatzlösungen anhand des bestätigten Fehlers. Betrifft ein klassisches Ergebnis RSA und unterstützt eine unabhängige Analyse elliptische Kurvenalgorithmen, könnte eine vorhandene elliptische Kurvenoption kurzfristig eine Anwendung mit kompatiblen Gegenstellen absichern. Betrifft die Bedrohung auch diskrete Logarithmen, planen Sie Post-Quanten-Schlüsselaustausch und Authentifizierung für jedes Protokoll. **ML-KEM und ML-DSA erfüllen unterschiedliche Aufgaben.** Bestätigen Sie vor der Durchsetzung eines Ersatzes unterstützte Gruppen, Zertifikatskette, zugelassenes Kryptografiemodul und den Dienst, sofern erforderlich, sowie den Wiederherstellungspfad. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

Prüfen Sie Erfolg und Fehler. Stellen Sie sicher, dass der Ersatz mit erwarteten Clients funktioniert, alte Schlüssel scheitern, die Rotation zwischengespeicherte Verifizierer erreicht und nicht unterstützte Clients einen kontrollierten Fehler erhalten. Testen Sie den Browser-zu-Edge- und den Edge-zu-Origin-Pfad getrennt. Dokumentieren Sie danach die konfigurierte Richtlinie und den Algorithmus, den jeder getestete Client oder Dienst ausgehandelt oder akzeptiert hat. [NIST-Leitlinien zur kryptografischen Agilität](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Ein durchgespieltes Vorfallszenario

Ein Unternehmen entdeckt drei RSA-Abhängigkeiten in seinem Sozialleistungsdienst. Die kundenorientierte Website besitzt ein RSA-Zertifikat für TLS 1.3. Die untersuchten vollständigen Sitzungen verwendeten ephemeres ECDHE. Ein älteres Gateway akzeptierte statischen RSA-Transport für einen Partnerdatenstrom. Die API-Gateways desselben Unternehmens akzeptieren Token von einem RSA-Aussteller. Nehmen Sie an, dass eine praktische Wiederherstellung ausschließlich von RSA-Schlüsseln bestätigt wurde und keine Sitzungsschlüssel offengelegt wurden.

1. **Die Identitätsverantwortlichen** ersetzen den Token-Signer und entfernen den alten Schlüssel aus jedem Verifizierer. In einer kontrollierten Umgebung testen sie die Ablehnung mit einem intern gehaltenen Test-Token, das mit dem ausgemusterten Schlüssel signiert wurde.
2. **Die Webverantwortlichen** ersetzen das betroffene Zertifikatsvertrauen und prüfen die resultierenden Ketten und Handshake-Algorithmen auf unterstützten Clients. Die aufgezeichneten ECDHE-Sitzungen bleiben außerhalb der Bewertung einer nachträglichen Entschlüsselung durch die alleinige RSA-Wiederherstellung.
3. **Die Datenverantwortlichen** bestimmen Zeiträume und Schlüssel des älteren Partnerdatenstroms. Sie deaktivieren den alten Austausch und bewerten, welche zuvor aufgezeichneten Übertragungen sensible Daten offenlegen würden.

Alle drei Abhängigkeiten verwenden RSA, doch für ihren Abschluss sind unterschiedliche Belege erforderlich. Ein Team bestätigt **die Ablehnung des Ausstellerschlüssels**, ein anderes den **aktiven Authentifizierungspfad**, und das dritte dokumentiert die **historische Gefährdung**. Halten Sie diese Schlussfolgerungen im Incident-Datensatz getrennt. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html)

## Was das für Sie bedeutet

Wenn Sie einen betroffenen Dienst nutzen, folgen Sie dessen verifiziertem Hinweis und installieren Sie Browser-, Betriebssystem- und Anwendungsupdates über vertrauenswürdige Verteilungskanäle. Bestätigt der Dienst offengelegte Zugangsdaten, ändern Sie die betroffenen Daten über den verifizierten Wiederherstellungsprozess. Widersprechen sich Meldungen über ein dringendes Sicherheitsupdate, kontaktieren Sie den Anbieter oder Dienst über einen bekannten Weg, bevor Sie handeln.

Wenn Sie einen Dienst betreiben, wählen Sie eine kritische Transaktion und notieren Sie **jeden Schlüssel, der Vertraulichkeit herstellt, die Verbindung authentifiziert, die Identität signiert oder ein Softwareupdate prüft**. Halten Sie fest, wer jeden Verifizierer kontrolliert und wie er einen Ersatz erhält. Testen Sie die Änderung, solange ein vertrauenswürdiger Updatepfad verfügbar ist. Die nützlichste Vorbereitung sind Belege dafür, dass Ihr System neues Vertrauen akzeptiert und altes ablehnt. [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [NIST-Leitlinien zur kryptografischen Agilität](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Quellen

- [RFC 8017, RSA-Kryptografiespezifikationen](https://www.rfc-editor.org/rfc/rfc8017.html)
- [RFC 10015, Abschaffung veralteter TLS-1.2- und DTLS-1.2-Schlüsselaustausche](https://www.rfc-editor.org/rfc/rfc10015.html)
- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 5280, Internetprofil für X.509-Zertifikate und CRLs](https://www.rfc-editor.org/rfc/rfc5280.html)
- [NIST SP 800-57 Teil 1 Rev. 5, Schlüsselverwaltung](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [NIST SP 800-61 Rev. 3, Empfehlungen zur Reaktion auf Sicherheitsvorfälle](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST IR 8547, Leitfaden zum Post-Quanten-Übergang](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CSWP 39-upd1, Überlegungen zur kryptografischen Agilität](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)
- [Did AI Just Crack Encryption? | Low Level](https://www.youtube.com/watch?v=TRp1TyHHvoI)
