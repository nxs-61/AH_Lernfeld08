# Schreibtischtest: `punkte_fuer_antwort(richtig, sekunden)`

Ziel: Von Hand prüfen, ob die Funktion die richtigen Punkte berechnet, ohne das Programm zu starten.

Regeln: falsch = 0 Punkte, richtig = 10 Punkte, richtig und schnell (höchstens 5 Sekunden) = 10 + 5 Bonus.

| Schritt | richtig | sekunden | `not richtig`? | `sekunden <= 5.0`? | Rückgabe (erwartet) |
|---|---|---|---|---|---|
| 1 | False | 1.0 | ja | nicht geprüft | 0 |
| 2 | True | 2.0 | nein | ja | 15 |
| 3 | True | 5.0 | nein | ja (Grenze) | 15 |
| 4 | True | 12.0 | nein | nein | 10 |

Ergebnis: Alle vier Fälle entsprechen den Regeln. Fall 3 prüft die Grenze genau bei 5 Sekunden.
Die gleichen Fälle sind als automatisierte Tests in `test_spiellogik.py` umgesetzt.
