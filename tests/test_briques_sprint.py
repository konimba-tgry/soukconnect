"""Briques partagées du sprint TP7 : bus d'événements (Observer) et fonctions de texte."""

from soukconnect.evenements import Evenements
from soukconnect.outils import mots_normalises, sans_accents


def test_tous_les_abonnes_recoivent_l_evenement_dans_l_ordre():
    bus, recus = Evenements(), []
    bus.abonner("commande_payee", lambda c: recus.append(("stock", c)))
    bus.abonner("commande_payee", lambda c: recus.append(("e-mail", c)))
    bus.publier("commande_payee", "SC-1001")
    assert recus == [("stock", "SC-1001"), ("e-mail", "SC-1001")]


def test_publier_un_evenement_sans_abonne_ne_fait_rien():
    Evenements().publier("evenement_sans_abonne", "rien")  # aucune erreur


def test_sans_accents():
    assert sans_accents("Théière émaillée") == "Theiere emaillee"


def test_mots_normalises():
    assert mots_normalises("L'Huile d'Argan, 250 ml") == ["l", "huile", "d", "argan", "250", "ml"]
