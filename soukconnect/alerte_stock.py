"""Alerte de stock bas : un abonné du bus d'événements (US-32, pattern Observer)."""

from dataclasses import dataclass

from soukconnect.commande import Commande
from soukconnect.produit import ProduitEnStock

SEUIL_PAR_DEFAUT = 5


@dataclass(frozen=True)
class Alerte:
    """Un produit d'une coopérative est passé sous le seuil de stock."""

    cooperative: str
    sku: str
    stock_restant: int


class AlerteStock:
    """S'abonne à « commande_payee » et note les produits à relancer.

    La commande ne connaît pas cette classe : elle publie un événement, l'alerte
    y réagit. On peut ajouter d'autres abonnés (e-mail, tableau de bord) sans
    toucher au code de la commande (principe ouvert/fermé).
    """

    def __init__(self, seuil: int = SEUIL_PAR_DEFAUT) -> None:
        self._seuil = seuil
        self.alertes: list[Alerte] = []

    def sur_commande_payee(self, commande: Commande) -> None:
        for ligne in commande.lignes:
            produit = ligne.produit
            # Seuls les produits stockés ont un stock ; il faut une coopérative à prévenir.
            if not isinstance(produit, ProduitEnStock) or produit.cooperative is None:
                continue
            if produit.stock < self._seuil:
                self.alertes.append(Alerte(produit.cooperative.nom, produit.sku, produit.stock))
