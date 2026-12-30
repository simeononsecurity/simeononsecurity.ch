---
title: "Manuelle oder automatisierte Softwaretests: Die passende Strategie wählen"
date: 2023-06-03
lastmod: 2026-12-29
toc: true
draft: false
description: "Entdecken Sie die Vor- und Nachteile von manuellen und automatisierten Softwaretests, um eine fundierte Entscheidung für Ihr Unternehmen zu treffen."
tags: ["Softwaretests", "manuelles Testen", "automatisiertes Testen", "Teststrategien", "Softwareentwicklung", "Qualitätssicherung", "Testfälle", "Testabdeckung", "exploratives Testen", "Benutzererfahrung", "Effizienz", "Wiederverwendbarkeit", "Anpassungsfähigkeit", "menschlicher Fehler", "falsch positive Ergebnisse", "falsch negative Ergebnisse", "Testautomatisierung", "hybrides Testen", "Ressourcenoptimierung", "Softwaretestverfahren", "passende Softwareteststrategie wählen", "Vorteile manueller Tests", "Nachteile automatisierter Tests", "manuelle und automatisierte Tests kombinieren", "Softwaretestprozess optimieren"]
cover: "/img/cover/A_colorful_illustration_of_a_human_tester_and_a_robot_tester.webp"
coverAlt: "Eine farbenfrohe Illustration eines menschlichen Testers und eines Robotertesters, die zusammenarbeiten, um Softwareanwendungen zu testen."
coverCaption: ""
---

**Strategien für Softwaretests: manuell oder automatisiert**

Das Testen von Software ist ein entscheidender Aspekt des Lebenszyklus der Softwareentwicklung (SDLC). Tests prüfen das erwartete Verhalten, helfen bei der Bewertung der Qualität anhand der Anforderungen und zeigen Fehler auf. Für das Testen gibt es zwei Hauptstrategien: **manuelles Testen** und **automatisiertes Testen**. Jede Strategie hat ihre Vor- und Nachteile, und wenn man sie versteht, kann man fundierte Entscheidungen über den Testansatz treffen.


### Die passende Strategie wählen

| Bedarf | Bevorzugen | Abwägung |
| --- | --- | --- |
| Neues Verhalten oder die Benutzerfreundlichkeit erkunden | **Manuelle Tests** | Wiederholungen dauern länger und hängen stärker von der Abdeckung durch die testende Person ab |
| Stabile Prüfungen bei jedem Build wiederholen | **Automatisierte Tests** | Erfordern Wartung und decken subjektive Aspekte der Benutzerfreundlichkeit schlechter ab |
| Das Release-Risiko senken | **Beides** | Erfordert klare Zuständigkeiten, Testdaten und eine Prüfung fehlgeschlagener Tests |

Beginnen Sie mit einer kleinen, wiederholbaren Regressionstestsuite. Lassen Sie explorative Tests und Prüfungen der Benutzerfreundlichkeit von einer testenden Person durchführen. Prüfen Sie fehlgeschlagene automatisierte Tests, bevor Sie einen Build freigeben.

{{< youtube id="SEzPFlnI7mY" >}}

## Manuelle Prüfung

{{< youtube id="AjkYTJklAa8" >}}

**Manuelles Testen** bezieht sich auf den Prozess des manuellen Testens von Softwareanwendungen ohne den Einsatz von automatisierten Tools oder Skripten. Dabei führt ein menschlicher Tester Testfälle aus und validiert die erwarteten Ergebnisse im Vergleich zu den tatsächlichen Ergebnissen. Manuelles Testen ist ein arbeitsintensiver und zeitaufwändiger Prozess, der jedoch einige Vorteile bietet.

### Vorteile des manuellen Testens

1. **Flexibilität und Anpassungsfähigkeit**: Manuelle Tests ermöglichen es den Testern, sich schnell an sich ändernde Anforderungen anzupassen und Entscheidungen vor Ort auf der Grundlage ihres Fachwissens und ihrer Intuition zu treffen.

2. **Exploratives Testen**: Manuelle Tests ermöglichen es den Testern, die Softwareanwendung in Echtzeit zu erforschen und unerwartete Fehler und Probleme bei der Benutzerfreundlichkeit aufzudecken, die bei automatisierten Tests möglicherweise übersehen werden.

3. **Validierung der Benutzererfahrung**: Manuelle Tests ermöglichen es den Testern, die Software aus der Sicht des Benutzers zu bewerten, wodurch sie wertvolle Einblicke in die Benutzererfahrung gewinnen und Verbesserungen der Benutzerfreundlichkeit ermitteln können.

### Nachteile des manuellen Testens

1. **Zeit- und ressourcenintensiv**: Manuelle Tests können zeitaufwändig sein, insbesondere wenn die Testfälle für jede Softwareversion oder jedes Build wiederholt werden müssen. Es erfordert eine erhebliche Investition in Humanressourcen und kann auf lange Sicht kostspielig sein.

2. **Menschliche Fehler**: Manuelle Tests sind anfällig für menschliche Fehler, wie das Übersehen bestimmter Testfälle, die Fehlinterpretation von Anforderungen oder Fehler bei der Testausführung. Diese Fehler können zu übersehenen Mängeln oder falsch positiven/negativen Ergebnissen führen.

3. **Beschränkte Testabdeckung**: Aufgrund von Zeitmangel und menschlichen Beschränkungen erreichen manuelle Tests möglicherweise nicht den gleichen Grad an Testabdeckung wie automatisierte Tests. Es kann eine Herausforderung sein, sich wiederholende oder komplexe Testfälle konsistent auszuführen.

## Automatisiertes Testen

{{< youtube id="Nd31XiSGJLw" >}}

**Automatisiertes Testen** beinhaltet die Verwendung spezieller Tools und Skripte zur Ausführung von Testfällen, zur Validierung der Ergebnisse und zum Vergleich mit den erwarteten Resultaten. Dabei wird Software zur Steuerung der Testausführung, zur Aufzeichnung von Testdaten und zur Erstellung von Testberichten eingesetzt. Automatisierte Tests bieten mehrere Vorteile gegenüber manuellen Tests.

### Vorteile von automatisiertem Testen

1. **Effizienz und Geschwindigkeit**: Automatisierte Tests können eine große Anzahl von Testfällen schnell und konsistent ausführen, was die Gesamttestzeit verkürzt. Sie können Tests über Nacht oder während der arbeitsfreien Zeit durchführen, was schnellere Feedback-Zyklen ermöglicht.

2. **Wiederverwendbarkeit**: Automatisierte Testskripte können über verschiedene Softwareversionen und Builds hinweg wiederverwendet werden, was Zeit und Aufwand spart. Einmal erstellt, können sie bei Bedarf einfach ausgeführt werden, um konsistente und zuverlässige Tests zu gewährleisten.

3. **Verbesserte Testabdeckung**: Automatisierte Tests können ein breiteres Spektrum an Testszenarien abdecken, einschließlich komplexer und sich wiederholender Szenarien, die manuell nur schwer zu erreichen sind. Sie ermöglichen umfassende Tests und verringern das Risiko, kritische Fehler zu übersehen.

### Nachteile von automatisiertem Testen

1. **Hohe Anfangsinvestitionen**: Automatisierte Tests erfordern eine Anfangsinvestition in Tools, Infrastruktur und qualifizierte Ressourcen. Die Einrichtung und Wartung von Automatisierungs-Frameworks kann zeitaufwändig und kostspielig sein.

2. **Eingeschränkte Anpassungsfähigkeit**: Automatisierte Tests sind in der Regel für die Validierung bestimmter Funktionen und Szenarien konzipiert. Ihre Anpassung an häufige Änderungen oder neue Funktionen kann eine Herausforderung darstellen und erhebliche Änderungen erfordern.

3. **Falsch-Positive/Negative**: Automatisierte Tests sind anfällig für falsch positive Ergebnisse (Meldung nicht vorhandener Fehler) oder falsch negative Ergebnisse (übersehene tatsächliche Fehler). Testskripte müssen regelmäßig aktualisiert und gewartet werden, um solche Ungenauigkeiten zu vermeiden.

## Versandregel prüfen

**Übungsszenario.** Ein Test-Checkout berechnet bei einer Zwischensumme unter 50 US-Dollar Versandkosten von 5 US-Dollar. Ab 50 US-Dollar ist der Versand kostenlos. Verwende Python 3 und einen neuen lokalen Ordner. Das Beispiel rechnet mit ganzen Centbeträgen und ist mit keinem Shop oder Zahlungssystem verbunden.

1. **Speichere das Beispiel** als **`test_shipping.py`**.

   ```python
   import unittest


   def shipping_cents(subtotal_cents):
       return 0 if subtotal_cents >= 5000 else 500


   class ShippingTest(unittest.TestCase):
       def test_free_shipping_boundary(self):
           for subtotal, expected in ((4999, 500), (5000, 0), (5001, 0)):
               with self.subTest(subtotal=subtotal):
                   self.assertEqual(shipping_cents(subtotal), expected)
   ```

2. **Starte den automatisierten Test** im Ordner mit **`python3 -m unittest -v test_shipping`**. Ein Test für drei Zwischensummen sollte bestehen. Ersetze in der Beispielfunktion vorübergehend **`>=`** durch **`>`** und führe den Test erneut aus. Bei **`5000`** Cent sollte er fehlschlagen. Stelle **`>=`** wieder her und prüfe, ob der Test erneut besteht. Tritt der erwartete Fehler nicht auf, prüfe das Modul und die bearbeitete Datei. Die [Python-Dokumentation zu `unittest`](https://docs.python.org/3/library/unittest.html) erklärt den Testaufruf und die Prüfbedingungen.

3. **Prüfe die Benutzeroberfläche von Hand.** Öffne, falls verfügbar, die Vorschau des Testshops mit einer Zwischensumme von 49,99 US-Dollar und erhöhe sie auf 50,00. Vor der Zahlung sollten sich Versandkosten und angezeigter Gesamtbetrag gemeinsam ändern. Besteht der Komponententest, während die Vorschau die alte Gebühr zeigt, protokolliere die Schritte zur Reproduktion und prüfe die Aktualisierung der Beträge in der Oberfläche. Das Ergebnis für die Oberfläche dient der Veranschaulichung.

______

## Schlussfolgerung

Zusammenfassend lässt sich sagen, dass sowohl **manuelles Testen** als auch **automatisiertes Testen** ihre eigenen Vor- und Nachteile haben. Die Wahl zwischen den beiden hängt von verschiedenen Faktoren ab, z. B. von den Projektanforderungen, dem Budget, den Fristen und der Art der zu testenden Software.

Manuelle Tests eignen sich gut für explorative Tests, die Validierung der Benutzererfahrung und für Szenarien, die Anpassungsfähigkeit und menschliche Intuition erfordern. Sie bieten wertvolle Einblicke in die Softwareanwendung, können aber zeit- und ressourcenaufwändig sein.

Auf der anderen Seite zeichnen sich automatisierte Tests durch Effizienz, Wiederverwendbarkeit und eine verbesserte Testabdeckung aus. Sie sind ideal für sich wiederholende und komplexe Testszenarien, ermöglichen schnellere Feedback-Zyklen und verringern das Risiko, kritische Fehler zu übersehen. Sie erfordern jedoch eine Anfangsinvestition und sind möglicherweise nicht an häufige Änderungen anpassbar.

Unternehmen sollten einen hybriden Ansatz in Betracht ziehen, der sowohl manuelle als auch automatisierte Tests kombiniert, um die Vorteile beider Strategien zu nutzen. Dies ermöglicht einen umfassenden Testprozess, der die Qualitätsstandards erfüllt und gleichzeitig die Ressourcen und die Effizienz optimiert.

Wenn Unternehmen die Stärken und Schwächen beider Strategien kennen, können sie fundierte Entscheidungen treffen und effektive Softwaretestverfahren einführen, die ihren spezifischen Anforderungen entsprechen.
