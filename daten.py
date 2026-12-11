"""Bereich DATEN: Fragen und Rangliste aus/in Dateien laden und speichern."""
import json
import os

FRAGEN_DATEI = os.path.join(os.path.dirname(__file__), "fragen.json")
RANGLISTE_DATEI = os.path.join(os.path.dirname(__file__), "rangliste.json")


def lade_fragen(pfad=FRAGEN_DATEI):
    """Liest alle Quizfragen aus der JSON-Datei und gibt sie als Liste zurück."""
    with open(pfad, encoding="utf-8") as datei:
        return json.load(datei)


def lade_rangliste(pfad=RANGLISTE_DATEI):
    """Liest die gespeicherte Rangliste. Gibt eine leere Liste zurück, wenn es noch keine gibt."""
    if not os.path.exists(pfad):
        return []
    with open(pfad, encoding="utf-8") as datei:
        return json.load(datei)


def speichere_rangliste(rangliste, pfad=RANGLISTE_DATEI):
    """Schreibt die Rangliste in die JSON-Datei."""
    with open(pfad, "w", encoding="utf-8") as datei:
        json.dump(rangliste, datei, ensure_ascii=False, indent=2)
