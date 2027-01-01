---
title: "Bilder mit Python optimieren"
date: 2023-07-04
lastmod: 2026-12-31
toc: true
draft: false
description: "Optimieren Sie Bilder mit Python durch Größenänderung, Komprimierung, Formatkonvertierung und wiederholbare Pillow-Abläufe."
genre: ["Technologie", "Webentwicklung", "Python-Programmierung", "Bildoptimierung", "SEO", "Webleistung", "Nutzererfahrung", "Softwareentwicklung", "Automatisierung", "Programmierung"]
tags: ["Bildoptimierung", "Python", "Bildoptimierung", "Webentwicklung", "Website-Leistung", "Nutzererfahrung", "Komprimierung", "Größenänderung", "Formatkonvertierung", "Bildverarbeitung", "Pillow-Bibliothek", "Tinify-Bibliothek", "Automatisierung", "Python-Skript", "Optimierung der Webleistung", "SEO-Optimierung", "Softwareentwicklung", "Webdesign", "Bildkomprimierung", "Dateigröße reduzieren", "Lazy Loading", "Bildformate", "WebP-Format", "API-Integration", "Entwicklungsablauf", "Codebeispiel", "Bildoptimierungstechniken", "Leistungsoptimierung", "Programmier-Tutorial"]
cover: "/img/cover/An_illustration_of_a_Python_script_optimizing.webp"
coverAlt: "Eine Illustration eines Python-Skripts zur Bildoptimierung mit einer Lupe, die ein komprimiertes Bild zeigt."
coverCaption: "Bilder mit Python verkleinern, komprimieren und verbessern."
---

**Einleitung**

Die Bildgröße beeinflusst die Ladezeit einer Website und die Nutzererfahrung. Große Dateien können Seiten verlangsamen und Besucher zum Wegklicken bewegen. Mit **Python** und der Bibliothek Pillow lassen sich Bilddateien verkleinern und ihre Darstellung im Web verbessern. Dieser Artikel zeigt praktische Methoden und Werkzeuge zur **Bildoptimierung** mit Python.

______

## Warum Bildoptimierung wichtig ist

Bei der **Bildoptimierung** wird die Dateigröße verringert, ohne die sichtbare Bildqualität unnötig zu verschlechtern. Das bringt mehrere Vorteile:

1. **Seiten laden schneller**: Große Bilddateien bremsen Websites und wirken sich auf SEO und Nutzererfahrung aus.

2. **Weniger Bandbreite**: Optimierte Bilder übertragen weniger Daten. So lässt sich eine Website auch mit begrenzter Verbindung leichter nutzen.

3. **Bessere mobile Nutzung**: Mobilfunkverbindungen sind häufig langsamer. Optimierte Bilder helfen Seiten, auf Smartphones und Tablets flüssig zu erscheinen.

4. **Unterstützung für SEO**: Suchmaschinen berücksichtigen die Websitegeschwindigkeit beim Ranking. Schnell ladende Seiten können bessere Suchpositionen erreichen.

______

## Techniken zur Bildoptimierung

### **1. Bilder komprimieren**

Komprimierung verringert die Dateigröße. Die Python-Bibliothek **Pillow** bietet einfache Verfahren und verschiedene Einstellungen, um Dateigröße und Bildqualität auszubalancieren. Installieren Sie Pillow mit pip:

```python
pip install Pillow
```

Ein Beispiel für die Bildkomprimierung:

```python
from PIL import Image

# Ein Bild öffnen
image = Image.open("input_image.jpg")

# Bild komprimieren und speichern
image.save("compressed_image.jpg", optimize=True, quality=85)
```

### **2. Bilder skalieren**

Passen Sie die Bildabmessungen an den vorgesehenen Platz auf der Website an. Ein großes Bild, das per HTML oder CSS verkleinert wird, kann die Seite weiterhin verlangsamen, da der Browser die ganze Datei herunterlädt. Mit Pillow lässt sich die Größe direkt anpassen:

```python
from PIL import Image

# Ein Bild öffnen
image = Image.open("input_image.jpg")

# Bildgröße ändern
resized_image = image.resize((800, 600))

# Das verkleinerte Bild speichern
resized_image.save("resized_image.jpg")
```

### **3. Bildformat konvertieren**

Eine Konvertierung in effizientere Formate wie WebP reduziert häufig die Dateigröße bei guter Bildqualität. Die meisten aktuellen Browser unterstützen WebP. Pillow kann Bilder in diesem Format speichern:

```python
from PIL import Image

# Ein Bild öffnen
image = Image.open("input_image.jpg")

# Bild ins WebP-Format umwandeln
image.save("output_image.webp")
```

#### Einen verlustfreien WebP-Export prüfen

Ein kleines Symbol auf einer Website soll bei der Umwandlung **unveränderte RGB-Pixel** behalten. Verwenden Sie Python mit Pillow und WebP-Unterstützung. Die Übung erzeugt ein fiktives Symbol im Arbeitsspeicher und schreibt keine Dateien. Die [WebP-Referenz von Pillow](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html#webp) beschreibt den verlustfreien Modus.

1. **Exportieren und erneut öffnen.** Speichern Sie ein künstliches RGB-Bild mit 64 × 64 Pixeln verlustfrei als WebP in einem Bytepuffer. Öffnen Sie das Ergebnis erneut und prüfen Sie Format, Farbmodus, Abmessungen und Pixel.

```python
from io import BytesIO
from PIL import Image, ImageChops, ImageDraw

source = Image.new("RGB", (64, 64), (242, 238, 231))
ImageDraw.Draw(source).rectangle((9, 9, 54, 54), fill=(19, 71, 123))

with BytesIO() as buffer:
    source.save(buffer, format="WEBP", lossless=True)
    buffer.seek(0)
    with Image.open(buffer) as result:
        print(result.format, result.mode, result.size)
        print(ImageChops.difference(source, result).getbbox() is None)
```

2. **Ergebnis prüfen.** Erwartet werden **`WEBP RGB (64, 64)`** und **`True`** in zwei Zeilen. `True` bedeutet, dass es keinen Bereich mit abweichenden Pixelwerten gibt. Setzen Sie zur Gegenprobe **`lossless=False`** und führen Sie den Code erneut aus. Die Bildgröße bleibt bei dieser Vorlage gleich, der Pixelvergleich ergibt **`False`**.
3. **Abweichungen untersuchen.** Stellen Sie **`lossless=True`** wieder her und prüfen Sie zuerst das Format und den Modus des dekodierten Bildes. Fehlt WebP-Unterstützung, verwenden Sie eine Pillow-Version mit aktiviertem WebP. Messen Sie für ein echtes Symbol die Dateigröße separat in Bytes und behalten Sie das Original, bis beide Anforderungen erfüllt sind.

Das folgende Ordnerbeispiel wandelt Bilder in **RGB** um und entfernt dabei die Transparenz. Prüfen Sie bei transparenten Symbolen den Alphakanal separat und kontrollieren Sie nötige Metadaten, bevor Sie das Original ersetzen.

## Bildoptimierung mit Python automatisieren


### Python-Skriptbeispiel: Die TinyPNG-API verwenden

Automatisierung spart Zeit und Arbeit, besonders wenn viele Bilder verarbeitet werden. Python-Bibliotheken ermöglichen solche Aufgaben. Tinify ist ein Python-Wrapper für die TinyPNG-API.

Tinify komprimiert und optimiert Bilder mit fortgeschrittenen Algorithmen, um ihre Dateigröße zu senken und die Qualität zu erhalten. Für die Nutzung benötigen Sie ein Konto und einen API-Schlüssel von der Tinify-Website.

So komprimieren Sie ein Bild mit **Tinify**:

```python
import tinify

# Tinify mit deinem API-Schlüssel konfigurieren
tinify.key = "YOUR_API_KEY"

# Bild komprimieren
source = tinify.from_file("input_image.jpg")
source.to_file("compressed_image.jpg")
```

### Python-Skriptbeispiel: Bilder in einem Ordner optimieren

Das folgende Skript verarbeitet verschiedene Bildtypen wie JPEG und PNG und exportiert optimierte WebP-Dateien:

```python
import os
from PIL import Image

# Funktion zum Umwandeln eines Bildes ins WebP-Format
def convert_to_webp(input_path, output_path, quality=85):
    image = Image.open(input_path)
    image = image.convert("RGB")
    image.save(output_path, "webp", optimize=True, quality=quality)

# Funktion zum Durchlaufen der Bilder in einem Ordner und Umwandeln in WebP
def optimize_images(folder_path, output_folder, quality=85):
    # Ausgabeordner erstellen, falls er nicht existiert
    os.makedirs(output_folder, exist_ok=True)
    
    # Jede Datei im Ordner durchlaufen
    for filename in os.listdir(folder_path):
        if filename.endswith(('.jpg', '.jpeg', '.png')):
            # Eingabe- und Ausgabepfade erstellen
            input_path = os.path.join(folder_path, filename)
            output_path = os.path.join(output_folder, f"{os.path.splitext(filename)[0]}.webp")
            
            # Bild ins WebP-Format umwandeln
            convert_to_webp(input_path, output_path, quality=quality)

# Anwendungsbeispiel
folder_path = "input_images"
output_folder = "optimized_images"
optimize_images(folder_path, output_folder, quality=80)
```

Das Beispiel verwendet die Python Imaging Library (PIL), um Bilder zu öffnen und in WebP umzuwandeln. Die Funktion `convert_to_webp` erhält den Eingabepfad, den Ausgabepfad und einen optionalen Qualitätswert mit dem Standardwert 85. `optimize_images` durchläuft die Dateien im Ordner, prüft ihre Endungen und ruft anschließend `convert_to_webp` auf. Die optimierten WebP-Dateien landen im angegebenen Ausgabeordner.

Passen Sie `folder_path`, `output_folder` und `quality` an Ihre Anforderungen an.

## Fazit

Bildoptimierung beschleunigt Websites, verbessert die Nutzererfahrung und unterstützt die Leistung in Suchergebnissen. Das Python-Ökosystem bietet Werkzeuge zum Komprimieren und Skalieren von Bildern, zum Formatwechsel und zur Automatisierung dieser Aufgaben. Pillow und Tinify verarbeiten einzelne Bilder oder ganze Stapel, ohne die visuelle Qualität unnötig zu beeinträchtigen. Legen Sie zuerst passende Abmessungen und Qualitätswerte fest und verwenden Sie diese Einstellungen anschließend in Ihrem Ablauf.


## Referenzen
- https://pillow.readthedocs.io/en/stable/
- https://developers.google.com/speed/webp
- https://tinypng.com/developers
