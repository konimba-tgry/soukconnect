"""Recherche par mots-clés : un index inversé (US-33)."""

from collections import defaultdict

from soukconnect.outils import mots_normalises
from soukconnect.produit import Produit

# Mots trop fréquents pour aider à trouver un produit : on ne les indexe pas.
MOTS_VIDES = frozenset(
    {"a", "au", "aux", "d", "de", "des", "du", "en", "et", "l", "la", "le", "les"}
)


def mots_utiles(texte: str) -> set[str]:
    """Les mots d'un texte, normalisés, sans les mots vides."""
    return {mot for mot in mots_normalises(texte) if mot not in MOTS_VIDES}


class IndexTexte:
    """Index inversé : chaque mot pointe vers l'ensemble des SKU qui le contiennent.

    Comme l'index à la fin d'un livre : « argan → pages 12, 40 » au lieu de relire
    tout le livre. Une recherche coûte donc un accès au dictionnaire par mot,
    pas un parcours de tout le catalogue.
    """

    def __init__(self) -> None:
        self._par_mot: defaultdict[str, set[str]] = defaultdict(set)
        self._produits: dict[str, Produit] = {}

    def indexer(self, produit: Produit) -> None:
        self._produits[produit.sku] = produit
        for mot in mots_utiles(produit.nom):
            self._par_mot[mot].add(produit.sku)

    def rechercher(self, requete: str) -> list[Produit]:
        """Produits qui contiennent TOUS les mots de la requête, triés par nom."""
        mots = mots_utiles(requete)
        if not mots:
            return []
        # .get() plutôt que [] : ne pas créer d'entrée vide pour un mot inconnu.
        ensembles = [self._par_mot.get(mot, set()) for mot in mots]
        skus = set.intersection(*ensembles)
        return sorted((self._produits[sku] for sku in skus), key=lambda p: p.nom)
