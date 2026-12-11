"""Automatisierte Tests. Ausführen mit: python -m unittest"""
import unittest

import daten
import spiellogik

BEISPIEL_FRAGE = {"kategorie": "Test", "frage": "1+1?", "antworten": ["1", "2", "3", "4"], "richtig": 1}
BEISPIEL_FRAGEN = [
    {"kategorie": "A", "frage": "x", "antworten": ["1", "2", "3", "4"], "richtig": 0},
    {"kategorie": "B", "frage": "y", "antworten": ["1", "2", "3", "4"], "richtig": 0},
    {"kategorie": "A", "frage": "z", "antworten": ["1", "2", "3", "4"], "richtig": 0},
]


class TestSpiellogik(unittest.TestCase):
    def test_richtige_antwort(self):
        self.assertTrue(spiellogik.ist_antwort_richtig(BEISPIEL_FRAGE, 1))

    def test_falsche_antwort(self):
        self.assertFalse(spiellogik.ist_antwort_richtig(BEISPIEL_FRAGE, 0))

    def test_punkte_langsam_richtig(self):
        self.assertEqual(spiellogik.punkte_fuer_antwort(True, 12.0), 10)

    def test_punkte_schnell_richtig(self):
        self.assertEqual(spiellogik.punkte_fuer_antwort(True, 2.0), 15)

    def test_punkte_falsch(self):
        self.assertEqual(spiellogik.punkte_fuer_antwort(False, 1.0), 0)

    def test_kategorien_ohne_doppelte(self):
        self.assertEqual(spiellogik.alle_kategorien(BEISPIEL_FRAGEN), ["A", "B"])

    def test_fragen_filtern(self):
        self.assertEqual(len(spiellogik.waehle_fragen(BEISPIEL_FRAGEN, "A")), 2)

    def test_fragen_alle(self):
        self.assertEqual(len(spiellogik.waehle_fragen(BEISPIEL_FRAGEN)), 3)

    def test_rangliste_sortiert(self):
        rangliste = [{"name": "Anees", "punkte": 10}]
        ergebnis = spiellogik.fuege_zur_rangliste_hinzu(rangliste, "Hasan", 30)
        self.assertEqual(ergebnis[0]["name"], "Hasan")


class TestDaten(unittest.TestCase):
    def test_fragen_sind_vollstaendig(self):
        for frage in daten.lade_fragen():
            self.assertEqual(len(frage["antworten"]), 4)
            self.assertIn(frage["richtig"], range(4))


if __name__ == "__main__":
    unittest.main()
