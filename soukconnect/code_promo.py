import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import CodePromoInvalide
from soukconnect.outils import arrondir

MOTIF_CODE_PROMO = re.compile(r"^[A-Z0-9]{4,20}$")  # ex. BIENVENUE, RAMADAN15


@dataclass(frozen=True)
class CodePromo:
    """Un code promo qui donne droit à une remise sur le prix d'une commande."""

    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal | None = None

    def remise(self, montant: Decimal, aujourd_hui: date) -> Decimal:
        """Calcule la remise en dirhams pour un montant donné."""

        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide(f"Code promo {self.code} expiré le {self.expire_le}")

        if self.montant_minimum is not None and montant < self.montant_minimum:
            raise CodePromoInvalide(
                f"Code promo {self.code} réservé aux commandes de minimum {self.montant_minimum} DH"
            )
        return arrondir(montant * Decimal(self.pourcentage) / Decimal(100))

    def __post_init__(self):
        # Normaliser le code promo en majuscules et sans espaces
        object.__setattr__(self, "code", self.code.strip().upper())
        if not MOTIF_CODE_PROMO.match(self.code):
            raise ValueError(f"Code promo invalide : {self.code}")
        if not (1 <= self.pourcentage <= 50):
            raise ValueError(f"Pourcentage invalide : {self.pourcentage}")


class RemiseCodePromo:
    """Une politique de remise qui applique un code promo."""

    def __init__(self, code_promo: CodePromo, aujourd_hui: date):
        self.code_promo = code_promo
        self.aujourd_hui = aujourd_hui

    def appliquer(self, montant: Decimal) -> Decimal:
        """Calcule la remise en dirhams pour un montant donné."""
        return montant - self.code_promo.remise(montant, self.aujourd_hui)
