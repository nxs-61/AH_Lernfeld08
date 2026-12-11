"""BrainBuster - Konsolen-Prototyp. Start mit: python main.py"""
import time

import ausgabe
import daten
import spiellogik


def frage_antwort_ab():
    """Fragt so lange, bis h, q oder a-d eingegeben wird."""
    while True:
        eingabe = input("Deine Antwort (h = Hilfe): ").strip().lower()
        if eingabe == "h":
            ausgabe.zeige_hilfe()
        elif eingabe == "q" or eingabe in ausgabe.BUCHSTABEN:
            return eingabe
        else:
            print("Ungültige Eingabe. Drücke h für Hilfe.")


def waehle_kategorie(fragen):
    """Lässt den Spieler eine Kategorie wählen. Gibt None für 'alle' zurück."""
    kategorien = spiellogik.alle_kategorien(fragen)
    ausgabe.zeige_kategorien(kategorien)
    while True:
        eingabe = input("Nummer der Kategorie: ").strip()
        if eingabe == "0":
            return None
        if eingabe.isdigit() and 1 <= int(eingabe) <= len(kategorien):
            return kategorien[int(eingabe) - 1]
        print("Bitte eine Nummer aus der Liste eingeben.")


def spiele():
    name = input("Wie heißt du? ").strip() or "Spieler"
    ausgabe.zeige_hilfe()
    alle_fragen = daten.lade_fragen()
    kategorie = waehle_kategorie(alle_fragen)
    punkte = 0

    for nummer, frage in enumerate(spiellogik.waehle_fragen(alle_fragen, kategorie), start=1):
        ausgabe.zeige_frage(nummer, frage)
        start = time.time()
        eingabe = frage_antwort_ab()
        sekunden = time.time() - start
        if eingabe == "q":
            break
        richtig = spiellogik.ist_antwort_richtig(frage, ausgabe.BUCHSTABEN.index(eingabe))
        erhaltene_punkte = spiellogik.punkte_fuer_antwort(richtig, sekunden)
        ausgabe.zeige_ergebnis(richtig, erhaltene_punkte)
        punkte += erhaltene_punkte

    print(f"\n{name}, du hast {punkte} Punkte!")
    rangliste = spiellogik.fuege_zur_rangliste_hinzu(daten.lade_rangliste(), name, punkte)
    daten.speichere_rangliste(rangliste)
    ausgabe.zeige_rangliste(rangliste)


if __name__ == "__main__":
    spiele()
