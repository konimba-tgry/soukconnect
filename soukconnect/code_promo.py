from dataclasses import dataclass
from datetime import date
from decimal import Decimal
import re
from soukconnect.outils import arrondir

MOTIF_CODE_PROMO = re.compile(r"^[A-Z0-9]{4,20}$")  # ex. BIENVENUE, RAMADAN15


@dataclass(frozen=True)
class CodePromo:
    """Un code promo qui donne droit à une remise sur le prix d'une commande."""

    code: str
    pourcentage: int

    def remise(self, montant: Decimal, aujourd_hui: date) -> Decimal:
        """Calcule la remise en dirhams pour un montant donné."""
        if self.est_valide(aujourd_hui):
            return arrondir(montant * Decimal(self.pourcentage) / Decimal(100))
        return Decimal("0.00")

    def est_valide(self, aujourd_hui: date) -> bool:
        """Vérifie si le code promo est encore valide à la date donnée."""
        # Pour l'instant, tous les codes sont valides
        return True

    def __post_init__(self):
        # Normaliser le code promo en majuscules et sans espaces
        object.__setattr__(self, "code", self.code.strip().upper())
        if not MOTIF_CODE_PROMO.match(self.code):
            raise ValueError(f"Code promo invalide : {self.code}")
        if not (1 <= self.pourcentage <= 50):
            raise ValueError(f"Pourcentage invalide : {self.pourcentage}")
