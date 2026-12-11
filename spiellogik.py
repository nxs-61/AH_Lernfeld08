"""Bereich SPIELLOGIK: Regeln des Spiels, ohne Ein- oder Ausgabe."""

PUNKTE_RICHTIG = 10      # Punkte für eine richtige Antwort
ZEITBONUS = 5            # Extrapunkte für eine schnelle Antwort
ZEITBONUS_GRENZE = 5.0   # so viele Sekunden darf man maximal brauchen


def ist_antwort_richtig(frage, antwort_nummer):
    """Prüft, ob die gewählte Antwort (0-3) die richtige ist."""
    return antwort_nummer == frage["richtig"]


def punkte_fuer_antwort(richtig, sekunden):
    """Falsch = 0 Punkte. Richtig = 10 Punkte, plus 5 Bonus bei schneller Antwort."""
    if not richtig:
        return 0
    if sekunden <= ZEITBONUS_GRENZE:
        return PUNKTE_RICHTIG + ZEITBONUS
    return PUNKTE_RICHTIG


def alle_kategorien(fragen):
    """Gibt die vorhandenen Kategorien alphabetisch und ohne Doppelte zurück."""
    return sorted({frage["kategorie"] for frage in fragen})


def waehle_fragen(fragen, kategorie=None):
    """Gibt alle Fragen einer Kategorie zurück. Ohne Kategorie (None) alle Fragen."""
    if kategorie is None:
        return list(fragen)
    return [frage for frage in fragen if frage["kategorie"] == kategorie]


def fuege_zur_rangliste_hinzu(rangliste, name, punkte):
    """Fügt einen Spieler hinzu und sortiert nach Punkten (beste zuerst)."""
    neue_rangliste = rangliste + [{"name": name, "punkte": punkte}]
    return sorted(neue_rangliste, key=lambda eintrag: eintrag["punkte"], reverse=True)
