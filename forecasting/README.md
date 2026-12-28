# Nachfrageprognosen mit Python und SQLite

Wie gut lässt sich die Nachfrage für morgen aus vergangenen Verkäufen schätzen? Dieses KI-gestützte Lernprojekt simuliert 364 Tage mit leichtem Wachstum, stärkerer Nachfrage am Wochenende und zufälligen Schwankungen (Seed 42).

## Auswertung

Für jeden der letzten 84 Tage wird genau einen Tag im Voraus prognostiziert. Nach jedem Tag steht der tatsächliche Wert für die nächste Prognose zur Verfügung. SQL berechnet die Prognosen vor der zeitlichen Filterung, damit die ersten Testtage die volle Historie nutzen können. Der mittlere absolute Fehler (MAE) misst die durchschnittliche Abweichung in Stück.

| Schätzung | MAE |
|---|---:|
| Vortag | 15,02 |
| Gleicher Wochentag der Vorwoche | 7,52 |
| Mittel der vier letzten gleichen Wochentage | 5,49 |

Die Mittelung glättet zufällige Schwankungen und erhält das Wochenmuster. Bei abrupten Nachfrageänderungen können ältere Werte die Anpassung verzögern. Das simulierte Wochenmuster begünstigt saisonale Verfahren. Für reale Bestelldaten müsste man unter anderem Feiertage und ausverkaufte Artikel berücksichtigen.

## Ausführen

Im entpackten Ordner mit Python 3.9+ und SQLite ab 3.25 ausführen. Keine zusätzlichen Pakete erforderlich.

    python -m unittest
    python benchmark.py

Die Datei predictions.csv enthält Istwerte und alle drei Prognosen. Die Tests prüfen Fenstergrenzen, ein exakt wöchentliches Muster und ob geänderte aktuelle oder zukünftige Werte frühere Prognosen beeinflussen.
