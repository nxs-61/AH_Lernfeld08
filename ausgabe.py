"""Bereich AUSGABE: alles, was auf der Konsole angezeigt wird."""

BUCHSTABEN = ["a", "b", "c", "d"]


def zeige_hilfe():
    print("\n--- HILFE ---")
    print("Antworte mit a, b, c oder d.")
    print("Schnelle richtige Antworten (unter 5 Sekunden) geben Bonuspunkte.")
    print("h = Hilfe anzeigen")
    print("q = Spiel beenden\n")


def zeige_kategorien(kategorien):
    print("\nKategorien:")
    for nummer, name in enumerate(kategorien, start=1):
        print(f"  {nummer}) {name}")
    print("  0) Alle Kategorien")


def zeige_frage(nummer, frage):
    print(f"\nFrage {nummer} [{frage['kategorie']}]: {frage['frage']}")
    for buchstabe, antwort in zip(BUCHSTABEN, frage["antworten"]):
        print(f"  {buchstabe}) {antwort}")


def zeige_ergebnis(richtig, punkte):
    if richtig:
        print(f"Richtig! +{punkte} Punkte")
    else:
        print("Leider falsch.")


def zeige_rangliste(rangliste):
    print("\n=== RANGLISTE ===")
    for platz, eintrag in enumerate(rangliste, start=1):
        print(f"{platz}. {eintrag['name']} - {eintrag['punkte']} Punkte")
