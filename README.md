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
