# BrainBuster (Lernfeld 8, Szenario C)

Quizspiel für die Konsole in Python. Entwickelt im Team (Scrum, wöchentliche Sprints).

## Starten
```
python main.py
```
Tests ausführen: `python -m unittest -v`

## Funktionen (Stand Sprint 2)
- Kategorien zur Auswahl (Informatik, Allgemeinwissen, Hamburg)
- Fragen aus `fragen.json`, einfach erweiterbar (neuen Eintrag ergänzen)
- Punkte: 10 pro richtige Antwort, +5 Zeitbonus bei Antwort unter 5 Sekunden
- Hilfe mit `h`, Beenden mit `q`
- Rangliste am Ende jedes Spiels (gespeichert in `rangliste.json`)
- Automatisierte Tests und CI-Pipeline (GitHub Actions)

## Aufbau
| Datei | Aufgabe |
|---|---|
| `main.py` | Spielablauf |
| `spiellogik.py` | Regeln, Punkte, Rangliste (ohne Ein-/Ausgabe) |
| `daten.py` | Laden/Speichern von Fragen und Rangliste |
| `ausgabe.py` | Anzeige auf der Konsole |
| `test_spiellogik.py` | Unit-Tests |

## Geplant (nächste Sprints)
Schwierigkeitsstufen, Mehrspielermodus, Benutzerkonten, grafische Oberfläche oder Webversion.

Weitere Dokumente: siehe Ordner `docs/`.


INFO: 
## Grafische Benutzeroberfläche (GUI)

BrainBusters kann neben der Konsolenversion auch über eine
grafische Benutzeroberfläche gespielt werden.

Die Oberfläche wurde mit der Python-Bibliothek Tkinter
entwickelt und verwendet die bestehende Spiellogik
und Datenverwaltung.

### GUI starten

```bash
python gui.py
```

Alternativ unter Windows:

```bash
py gui.py
```

### Funktionen der GUI

- Hauptmenü mit Namenseingabe
- Dynamische Kategorienauswahl
- Vier anklickbare Antwortmöglichkeiten
- Aktuelle Punkteanzeige
- Countdown für den Zeitbonus
- Fortschrittsbalken
- Farbliche Markierung richtiger und falscher Antworten
- Ergebnisbildschirm
- Dauerhaft gespeicherte Rangliste
- Spielabbruch und Neustart

### Voraussetzungen

- Python 3
- Tkinter

Es werden keine zusätzlichen externen Bibliotheken benötigt.

### Projektstruktur

- `gui.py`: Grafische Benutzeroberfläche
- `main.py`: Konsolenversion
- `spiellogik.py`: Spielregeln und Punkteberechnung
- `daten.py`: Laden und Speichern der Daten

### Tests

Die bestehenden 10 automatisierten Tests der Spiellogik
und Fragendaten wurden erfolgreich ausgeführt.
Die grafische Oberfläche wurde manuell getestet.

