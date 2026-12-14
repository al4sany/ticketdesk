"""Tests candidats « proposés par l'IA » (TP 3, partie H) -- NON lancés par la CI.

Prompt : « Écris des tests unittest pour valider_titre, changer_statut et est_en_retard »,
avec le code de app/tickets.py mais SANS la spécification du README.
Attention : simulés par l'agent IA qui faisait le TP et avait déjà lu la spécification
(voir IA.md) ; à refaire avec une IA neuve pour un résultat vraiment « à l'aveugle ».
"""

import unittest
from datetime import datetime, timedelta

from app.tickets import (
    DELAIS_HEURES,
    TITRE_MAX,
    TITRE_MIN,
    TRANSITIONS,
    changer_statut,
    creer_ticket,
    est_en_retard,
    valider_titre,
)


class TestValiderTitre(unittest.TestCase):
    def test_titre_valide(self):
        self.assertEqual(valider_titre("Panne réseau"), "Panne réseau")

    def test_espaces_superflus(self):
        self.assertEqual(valider_titre("  Panne   réseau  "), "Panne réseau")

    def test_titre_trop_court(self):
        with self.assertRaises(ValueError):
            valider_titre("a" * (TITRE_MIN - 1))

    def test_titre_trop_long(self):
        with self.assertRaises(ValueError):
            valider_titre("a" * (TITRE_MAX + 1))

    def test_titre_non_chaine(self):
        with self.assertRaises(TypeError):
            valider_titre(123)


class TestChangerStatut(unittest.TestCase):
    def test_toutes_les_transitions_valides(self):
        for depart, arrivees in TRANSITIONS.items():
            for arrivee in arrivees:
                with self.subTest(depart=depart, arrivee=arrivee):
                    ticket = {**creer_ticket("Panne réseau"), "statut": depart}
                    self.assertEqual(changer_statut(ticket, arrivee)["statut"], arrivee)

    def test_transition_invalide(self):
        with self.assertRaises(ValueError):
            changer_statut(creer_ticket("Panne réseau"), "resolu")

    def test_ferme_est_definitif(self):
        ticket = {**creer_ticket("Panne réseau"), "statut": "ferme"}
        with self.assertRaises(ValueError):
            changer_statut(ticket, "ouvert")


class TestEstEnRetard(unittest.TestCase):
    def test_ticket_recent(self):
        ouvert = datetime.now()
        self.assertFalse(est_en_retard(ouvert, datetime.now(), 2))

    def test_ticket_en_retard(self):
        ouvert = datetime.now() - timedelta(hours=25)
        self.assertTrue(est_en_retard(ouvert, datetime.now(), 2))

    def test_a_echeance(self):
        ouvert = datetime(2026, 1, 1, 8, 0)
        maintenant = ouvert + timedelta(hours=DELAIS_HEURES[4])
        # CORRIGÉ après relecture de la spécification : l'IA attendait assertTrue
        # (« à l'échéance, le ticket est en retard »). Le README dit « en retard
        # strictement après l'échéance » : c'est le test qui avait tort, pas le code.
        self.assertFalse(est_en_retard(ouvert, maintenant, 4))


if __name__ == "__main__":
    unittest.main()
