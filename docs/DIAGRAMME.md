# Diagramme (Mermaid, wird auf GitHub automatisch gezeichnet)

## UML-Klassendiagramm (Module des Spiels)
```mermaid
classDiagram
    class main {
        +spiele()
        +waehle_kategorie(fragen)
        +frage_antwort_ab()
    }
    class spiellogik {
        +ist_antwort_richtig(frage, antwort_nummer)
        +punkte_fuer_antwort(richtig, sekunden)
        +alle_kategorien(fragen)
        +waehle_fragen(fragen, kategorie)
        +fuege_zur_rangliste_hinzu(rangliste, name, punkte)
    }
    class daten {
        +lade_fragen()
        +lade_rangliste()
        +speichere_rangliste(rangliste)
    }
    class ausgabe {
        +zeige_hilfe()
        +zeige_kategorien(kategorien)
        +zeige_frage(nummer, frage)
        +zeige_ergebnis(richtig, punkte)
        +zeige_rangliste(rangliste)
    }
    main --> spiellogik
    main --> daten
    main --> ausgabe
```

## Sequenzdiagramm der CI-Pipeline
```mermaid
sequenceDiagram
    actor Dev as Entwickler
    participant Local as Lokales Repo
    participant GH as GitHub (HTTPS/SSH)
    participant CI as GitHub Actions (Runner)
    Dev->>Local: Code ändern, git commit
    Dev->>GH: git push (HTTPS/SSH)
    GH->>CI: Workflow tests.yml startet
    CI->>GH: Code holen (checkout)
    CI->>CI: Python einrichten
    CI->>CI: python -m unittest (Unit-Tests)
    alt Tests bestanden
        CI-->>GH: Status grün
        GH-->>Dev: Benachrichtigung: Erfolg
    else Tests fehlgeschlagen
        CI-->>GH: Status rot
        GH-->>Dev: Benachrichtigung: Fehler
    end
```

## Qualitätssicherung im Projekt
1. Schreibtest (`docs/SCHREIBTISCHTEST.md`)
2. Automatisierte Unit-Tests (`test_spiellogik.py`)
3. Code-Review per Pull Request durch das andere Teammitglied
